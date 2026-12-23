"""Parse an XBRL instance and extract RestatementAxis triples:
previously reported + adjustment(s) = restated (as-amended) value."""
import re, io, collections
from decimal import Decimal, InvalidOperation
from lxml import etree

XBRLI = "http://www.xbrl.org/2003/instance"
XBRLDI = "http://xbrl.org/2006/xbrldi"

def ns_prefix(ns):
    if ns is None: return ""
    if "fasb.org/us-gaap" in ns: return "us-gaap"
    if "fasb.org/srt" in ns: return "srt"
    if "xbrl.sec.gov/dei" in ns: return "dei"
    if "ifrs" in ns: return "ifrs-full"
    return "custom"

def qname_text(el, text):
    text = (text or "").strip()
    if ":" in text:
        p, l = text.split(":", 1); ns = el.nsmap.get(p)
        pre = ns_prefix(ns) if ns else p
        return f"{pre if pre!='custom' else 'custom'}:{l}"
    return text

PRIOR_STD = {"ScenarioPreviouslyReportedMember"}
ADJ_STD = {
    "RestatementAdjustmentMember": "GENERIC_ADJUSTMENT",
    "RevisionOfPriorPeriodErrorCorrectionAdjustmentMember": "ERROR_CORRECTION",
    "RevisionOfPriorPeriodReclassificationAdjustmentMember": "RECLASSIFICATION",
    "RevisionOfPriorPeriodAccountingStandardsUpdateAdjustmentMember": "ASU_ADOPTION",
    "RevisionOfPriorPeriodChangeInAccountingPrincipleAdjustmentMember": "ACCOUNTING_PRINCIPLE_CHANGE",
    "RevisionOfPriorPeriodAdjustmentMember": "GENERIC_ADJUSTMENT",
    "ScenarioAdjustmentMember": "GENERIC_ADJUSTMENT",
}
def classify_member(m):
    """Return (role, subtype) for a RestatementAxis member qname."""
    local = m.split(":")[-1]; std = not m.startswith("custom:")
    if local in PRIOR_STD: return "PRIOR", "STANDARD"
    if local in ADJ_STD: return "ADJUSTMENT", ADJ_STD[local]
    l = local.lower()
    if re.search(r"previously|asreported|originallyreported|asoriginally|priortorestatement|originalfiling|asfiled|asprevious", l):
        return "PRIOR", "CUSTOM" if not std else "STANDARD"
    if re.search(r"adjust|correction|restatementeffect|effectofrestatement|impact|errorcorrection|reclass", l):
        sub = "RECLASSIFICATION" if "reclass" in l else "ERROR_CORRECTION" if ("error" in l or "correction" in l) else "GENERIC_ADJUSTMENT"
        return "ADJUSTMENT", sub
    if re.search(r"restated|revised|asadjusted|adjustedbalance", l):
        return "RESTATED", "CUSTOM"
    return "OTHER", "CUSTOM" if not std else "STANDARD"

def parse_instance(xml_bytes):
    parser = etree.XMLParser(huge_tree=True, recover=True, resolve_entities=False, no_network=True)
    root = etree.parse(io.BytesIO(xml_bytes), parser).getroot()
    ctx, units = {}, {}
    for c in root.iter(f"{{{XBRLI}}}context"):
        p = c.find(f"{{{XBRLI}}}period")
        inst = p.find(f"{{{XBRLI}}}instant"); st = p.find(f"{{{XBRLI}}}startDate"); en = p.find(f"{{{XBRLI}}}endDate")
        period = inst.text.strip() if inst is not None else (f"{st.text.strip()}--{en.text.strip()}" if st is not None and en is not None else "forever")
        dims = {}
        for m in c.iter(f"{{{XBRLDI}}}explicitMember"):
            dims[qname_text(m, m.get("dimension"))] = qname_text(m, m.text)
        for m in c.iter(f"{{{XBRLDI}}}typedMember"):
            dims[qname_text(m, m.get("dimension"))] = "typed:" + "".join(m.itertext()).strip()
        ctx[c.get("id")] = (period, dims)
    for u in root.iter(f"{{{XBRLI}}}unit"):
        ms = [qname_text(x, x.text) for x in u.iter(f"{{{XBRLI}}}measure")]
        units[u.get("id")] = "/".join(ms)
    facts = []
    for el in root:
        if not isinstance(el.tag, str) or el.get("contextRef") is None or el.get("unitRef") is None: continue
        q = etree.QName(el.tag); concept = f"{ns_prefix(q.namespace)}:{q.localname}"
        if concept.startswith("custom:"): concept = f"custom:{q.localname}"
        txt = (el.text or "").strip()
        if el.get("{http://www.w3.org/2001/XMLSchema-instance}nil") == "true" or not txt: continue
        try: val = Decimal(txt)
        except InvalidOperation: continue
        period, dims = ctx.get(el.get("contextRef"), (None, {}))
        facts.append({"concept": concept, "value": val, "decimals": el.get("decimals"), "unit": units.get(el.get("unitRef"), el.get("unitRef")),
                      "period": period, "dims": dims})
    return facts

def is_restatement_axis(d): return d.split(":")[-1] == "RestatementAxis"

def tol(decs):
    t = Decimal(0)
    for d in decs:
        if d in (None, "INF"): continue
        try: t += Decimal(10) ** (-int(d)) / 2
        except Exception: pass
    return t

def extract_triples(facts):
    """Group facts by (concept, period, unit, non-restatement dims). Returns list of groups that use RestatementAxis."""
    groups = collections.defaultdict(lambda: {"PRIOR": {}, "ADJUSTMENT": {}, "RESTATED": {}, "OTHER": {}, "DEFAULT": None})
    axis_used = set()
    for f in facts:
        raxis = [d for d in f["dims"] if is_restatement_axis(d)]
        other = tuple(sorted((k, v) for k, v in f["dims"].items() if not is_restatement_axis(k)))
        key = (f["concept"], f["period"], f["unit"], other)
        g = groups[key]
        if raxis:
            axis_used.add(key)
            m = f["dims"][raxis[0]]; role, sub = classify_member(m)
            g[role][m] = (f["value"], f["decimals"], sub)
        else:
            g["DEFAULT"] = (f["value"], f["decimals"])
    out = []
    for key in axis_used:
        g = groups[key]; concept, period, unit, other = key
        prior = list(g["PRIOR"].items()); adjs = list(g["ADJUSTMENT"].items())
        rest = list(g["RESTATED"].items())
        restated = rest[0][1][:2] if rest else g["DEFAULT"]
        rec = {"concept": concept, "period": period, "unit": unit,
               "other_dims": ";".join(f"{k}={v}" for k, v in other),
               "prior_member": prior[0][0] if prior else None, "prior_value": prior[0][1][0] if prior else None,
               "adj_members": "|".join(m for m, _ in adjs), "adj_subtypes": "|".join(sorted({v[2] for _, v in adjs})),
               "adj_value": sum((v[0] for _, v in adjs), Decimal(0)) if adjs else None,
               "restated_source": ("member:" + rest[0][0]) if rest else ("default" if g["DEFAULT"] else None),
               "restated_value": restated[0] if restated else None,
               "other_members": "|".join(g["OTHER"].keys()), "n_prior": len(prior), "n_adj": len(adjs)}
        decs = [prior[0][1][1]] if prior else []
        decs += [v[1] for _, v in adjs] + ([restated[1]] if restated else [])
        t = tol(decs)
        if prior and restated:
            if adjs:
                diff = prior[0][1][0] + rec["adj_value"] - restated[0]
                rec["check"] = "MATCH_EXACT" if diff == 0 else ("MATCH_ROUNDING" if abs(diff) <= t else "MISMATCH")
                rec["diff"] = diff
            else:
                rec["check"] = "NO_ADJUSTMENT_FACT"; rec["diff"] = restated[0] - prior[0][1][0]
            # implied adjustment when not tagged
            rec["implied_adj"] = restated[0] - prior[0][1][0]
        else:
            rec["check"] = "INCOMPLETE"; rec["diff"] = None; rec["implied_adj"] = None
        rec["changed"] = (rec["implied_adj"] not in (None,) and rec["implied_adj"] != 0)
        out.append(rec)
    return out
