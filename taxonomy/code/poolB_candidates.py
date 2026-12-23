"""Pool B: value changes, concept migrations and period re-definitions found by diffing SEC companyfacts
(as-filed facts across all filings) for a random sample of Item-4.02 companies. Captures changes that do NOT use
RestatementAxis, which Pool A cannot see. usage: poolB_candidates.py DATA_DIR POOLA_CSV OUT_DIR N_COMPANIES"""
import sys, os, re, random, collections, datetime as dt
from decimal import Decimal
import pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "code"))
from common import fetch_json
DATA, POOLA, OUT, N = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
ev = pd.read_csv(f"{DATA}/events_item402_2020_2025.csv", dtype=str); ev = ev[ev.form == "8-K"]
ev["year"] = ev.filingDate.str[:4]
links = pd.read_csv(f"{DATA}/event_filing_links.csv", dtype=str)
# stratified company sample: equal share per event year (seed 42)
rng = random.Random(42); per_year = max(1, N // 6); ciks = []
for y, g in sorted(ev.groupby("year")):
    c = sorted(set(g.cik) - set(ciks)); rng.shuffle(c); ciks += c[:per_year]
A = pd.read_csv(POOLA, dtype=str, usecols=["cik", "concept", "period", "prior_value", "restated_value"])
akey = set(zip(A.cik, A.concept, A.period, A.prior_value.fillna(""), A.restated_value.fillna("")))
akey_np = {(c, k, p) for c, k, p, _, _ in akey}
SHARE = re.compile(r"shares|pershare", re.I)
POW10 = {10 ** k for k in (1, 2, 3, 6, 9)}
def D(x): return Decimal(str(x))
def dd(s): return dt.date.fromisoformat(s)

changes, migr, pershift = [], [], []
for i, cik in enumerate(ciks):
    cf = fetch_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json", f"cf/{cik}.json") or {}
    evc = ev[ev.cik == cik]; lc = links[links.cik == cik]
    amend_ev = {r.accn: (r.event_accn, r.event_date, r.link_type) for r in lc.sort_values("link_type").itertuples()}
    ev_dates = sorted(evc.filingDate)
    obs = []
    for tax, concepts in cf.get("facts", {}).items():
        if tax == "dei": continue
        for name, body in concepts.items():
            for unit, arr in body.get("units", {}).items():
                for f in arr:
                    if not f.get("filed") or f["filed"] < "2018-01-01": continue
                    obs.append((f"{tax}:{name}", unit, f.get("start"), f["end"], D(f["val"]), f["accn"], f["form"], f["filed"]))
    df = pd.DataFrame(obs, columns=["concept", "unit", "start", "end", "val", "accn", "form", "filed"])
    if df.empty: continue
    df["period"] = df.apply(lambda r: f"{r.start}--{r.end}" if isinstance(r.start, str) else r.end, axis=1)
    # 1) value changes of the same (concept, unit, period)
    for (c, u, p), g in df.groupby(["concept", "unit", "period"]):
        if g.val.nunique() < 2: continue
        g = g.sort_values(["filed", "accn"])
        seq = []
        for r in g.itertuples():
            if not seq or seq[-1][0] != r.val: seq.append((r.val, r.accn, r.form, r.filed))
        for (v0, a0, f0, d0), (v1, a1, f1, d1) in zip(seq, seq[1:]):
            if d1 < "2020-01-01": continue
            later = g[g.filed > d1]
            changes.append({"cik": cik, "concept": c, "unit": u, "period": p, "orig_accn": a0, "orig_form": f0, "orig_filed": d0,
                            "prior_value": str(v0), "new_accn": a1, "new_form": f1, "new_filed": d1, "new_value": str(v1),
                            "persists": bool((later.val == v1).any() or later.empty),
                            "reverts": bool((later.val == v0).any()),
                            "axis_covered": (cik, c, p, str(v0), str(v1)) in akey or (cik, c, p) in akey_np,
                            "link": amend_ev.get(a1)})
    # 2) concept migration (C2 candidates): same unit/period/value, concept X only in old filing, Y only in new filing
    big = df[(df.unit == "USD") & (df.val.abs() >= 10000)]
    acc_concepts = big.groupby(["accn", "period"]).concept.agg(set).to_dict()
    for (u, p, v), g in big.groupby(["unit", "period", "val"]):
        cs = g.concept.unique()
        if len(cs) < 2: continue
        first = g.sort_values("filed").drop_duplicates("concept")
        for x in first.itertuples():
            for y in first.itertuples():
                if y.filed <= x.filed or x.concept == y.concept or y.filed < "2020-01-01": continue
                if x.concept in acc_concepts.get((y.accn, p), set()): continue      # X still reported in new filing
                if y.concept in acc_concepts.get((x.accn, p), set()): continue      # Y already in old filing
                migr.append({"cik": cik, "old_concept": x.concept, "new_concept": y.concept, "unit": u, "period": p, "value": str(v),
                             "orig_accn": x.accn, "orig_form": x.form, "orig_filed": x.filed, "new_accn": y.accn, "new_form": y.form, "new_filed": y.filed})
    # 3) period re-definition (C1 candidates): same concept, durations whose end AND start differ by 1..7 days
    dur = df[df.start.notna()].drop_duplicates(["concept", "unit", "start", "end", "accn"])
    for (c, u), g in dur.groupby(["concept", "unit"]):
        ps = g.drop_duplicates(["start", "end"])
        if len(ps) < 2 or len(ps) > 400: continue
        rows = list(ps.itertuples())
        for a in rows:
            for b in rows:
                if b.filed <= a.filed or b.filed < "2020-01-01": continue
                ds, de = abs((dd(b.start) - dd(a.start)).days), abs((dd(b.end) - dd(a.end)).days)
                if 1 <= max(ds, de) <= 7 and (ds or de):
                    if ((g.accn == b.accn) & (g.start == a.start) & (g.end == a.end)).any(): continue  # old period still reported
                    pershift.append({"cik": cik, "concept": c, "unit": u, "old_period": f"{a.start}--{a.end}", "new_period": f"{b.start}--{b.end}",
                                     "prior_value": str(a.val), "new_value": str(b.val), "orig_accn": a.accn, "orig_form": a.form, "orig_filed": a.filed,
                                     "new_accn": b.accn, "new_form": b.form, "new_filed": b.filed, "shift_days": max(ds, de)})
    if i % 10 == 0: print(i, len(ciks), len(changes), len(migr), len(pershift), flush=True)
os.makedirs(OUT, exist_ok=True)
pd.DataFrame(changes).to_csv(f"{OUT}/poolB_value_changes.csv", index=False)
pd.DataFrame(migr).to_csv(f"{OUT}/poolB_concept_migrations.csv", index=False)
pd.DataFrame(pershift).to_csv(f"{OUT}/poolB_period_shifts.csv", index=False)
pd.Series(ciks, name="cik").to_csv(f"{OUT}/poolB_company_sample.csv", index=False)
print("done", len(ciks), len(changes), len(migr), len(pershift))
