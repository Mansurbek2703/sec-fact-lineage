"""ANTV-R0: rule-based pre-labeller for the C1–C8 fact-change taxonomy (v1.0).
This is a transparent BASELINE / weak labeller, not the ANTV method itself.
Input : restatement_facts_dedup.csv, event_filing_links.csv  (Pool A: RestatementAxis facts)
Output: one row per fact with auto_primary, auto_secondary, auto_subtype, confidence, rule, signals.
usage : python3 antv_r0_prelabel.py DATA_DIR OUT_CSV"""
import sys, re
from decimal import Decimal, InvalidOperation
import pandas as pd

PRECEDENCE = ["C6", "C7", "C4", "C3", "C5", "C2", "C1"]   # primary-label convention (economic substance first)

# --- 1. explicit member/axis evidence ------------------------------------------------------------
# standard taxonomy elements (exact local names) -> class, strength
STD = {
    "RevisionOfPriorPeriodErrorCorrectionAdjustmentMember": ("C6", "STD"),
    "RevisionOfPriorPeriodReclassificationAdjustmentMember": ("C5", "STD"),
    "RevisionOfPriorPeriodAccountingStandardsUpdateAdjustmentMember": ("C7", "STD"),
    "RevisionOfPriorPeriodChangeInAccountingPrincipleAdjustmentMember": ("C7", "STD"),
    "CumulativeEffectPeriodOfAdoptionAdjustmentMember": ("C7", "STD"),
    "ChangeInReportingEntityAdjustmentMember": ("C4", "STD"),
    "ErrorCorrectionsAndPriorPeriodAdjustmentsRestatementByRestatementPeriodAndAmountAxis": ("C6", "STD_AXIS"),
    "QuantifyingMisstatementInCurrentYearFinancialStatementsByNatureOfErrorAxis": ("C6", "STD_AXIS"),
    "AdjustmentsForNewAccountingPronouncementsAxis": ("C7", "STD_AXIS"),
    "CumulativeEffectPeriodOfAdoptionAxis": ("C7", "STD_AXIS"),
    "ReclassificationTypeAxis": ("C5", "STD_AXIS"),
    "SegmentDiscontinuedOperationsMember": ("C4", "STD"),
}
GENERIC_STD = {"RestatementAdjustmentMember", "RevisionOfPriorPeriodAdjustmentMember", "ScenarioAdjustmentMember"}
# custom-name keywords (lower-cased local name with standard prefixes stripped); order matters inside a name
KW = [
    ("C6", r"error|misstat|correction|investigat|warrant|temporaryequity|redeemable|redemption|irregular|fraud"),
    ("C7", r"accountingstandardsupdate|asu20\d\d|adoption|adopted|topic\d{3}|asc\d{3}|newaccountingpronounc|changeinaccountingprinciple|changeinpolicy|accountingpolicy|cumulativeeffect|measurementperiod|provisional"),
    ("C4", r"discontinu|reportingentity|commoncontrol|recast|predecessor|pooling|deconsolid|segmentchange"),
    ("C3", r"stocksplit|reversesplit|sharesplit|recapitaliz|exchangeratio|scale"),
    ("C5", r"reclass|presentation|presented|conform"),
]
STD_PREFIX = re.compile(r"^revisionofpriorperiod|^restatementadjustment|^scenario")

def locals_of(row):
    out = []
    for col in ("adj_members", "other_members", "restated_source", "prior_member"):
        v = row.get(col)
        if isinstance(v, str) and v:
            out += [x.split(":")[-1] for x in v.replace("member:", "").split("|")]
    v = row.get("other_dims")
    if isinstance(v, str) and v:
        for kv in v.split(";"):
            k, _, m = kv.partition("=")
            out += [k.split(":")[-1], m.split(":")[-1]]
    return out

def member_evidence(row):
    ev = {}  # class -> strongest source
    for loc in locals_of(row):
        if loc in STD:
            c, s = STD[loc]; ev.setdefault(c, s); continue
        if loc in GENERIC_STD or loc == "ScenarioPreviouslyReportedMember": continue
        l = loc.lower()
        # a C6 keyword dominates inside one member name (e.g. ErrorInAdoptionOfASU, WarrantReclassification)
        for c, pat in KW:
            if re.search(pat, STD_PREFIX.sub("", l)):
                ev.setdefault(c, "CUSTOM_KW"); break
    return ev

# --- 2. arithmetic signatures --------------------------------------------------------------------
def D(x):
    try: return Decimal(str(x))
    except (InvalidOperation, TypeError): return None
POW10 = {Decimal(10) ** k for k in (1, 2, 3, 6, 9)} | {Decimal(1) / Decimal(10) ** k for k in (1, 2, 3, 6, 9)}
def ratio(p, r):
    if p in (None,) or r is None or p == 0: return None
    try: return r / p
    except Exception: return None
SPAC_NAME = re.compile(r"acquisition corp|acquisition co\b|merger corp|blank check|capital acquisition|spac", re.I)
SPAC_EQ = re.compile(r"AdditionalPaidInCapital|RetainedEarnings|StockholdersEquity|TemporaryEquity|SubjectToPossibleRedemption|Redeemable|PerShare|WeightedAverage|SharesOutstanding|SharesIssued", re.I)
PPA = re.compile(r"^us-gaap:BusinessCombination(RecognizedIdentifiable|ProvisionalInformation|ConsiderationTransferred)|^us-gaap:BusinessAcquisitionCostOfAcquiredEntity|Goodwill(Acquired|PurchaseAccountingAdjustments)", re.I)
TOTALS = re.compile(r"^us-gaap:(NetIncomeLoss|ProfitLoss|NetIncomeLossAvailableToCommonStockholdersBasic|RetainedEarningsAccumulatedDeficit|StockholdersEquity|StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest|EarningsPerShare(Basic|Diluted|BasicAndDiluted)|ComprehensiveIncomeNetOfTax|CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect|CashAndCashEquivalentsPeriodIncreaseDecrease)$")
SHARE_RE = re.compile(r"shares|pershare|earningspershare|stockissued|weightedaverage.*shares", re.I)

# --- 3. main -------------------------------------------------------------------------------------
def period_end(p):
    return str(p).split("--")[-1]

def prelabel(DATA):
    d = pd.read_csv(f"{DATA}/restatement_facts_dedup.csv", dtype=str)
    l = pd.read_csv(f"{DATA}/event_filing_links.csv", dtype=str)
    # best event link per filing: prefer AMENDMENT, then the latest event before the filing
    l["rank"] = (l.link_type != "AMENDMENT").astype(int)
    l = l.sort_values(["accn", "rank", "event_date"], ascending=[True, True, False])
    best = l.drop_duplicates("accn")[["accn", "event_accn", "event_date", "link_type", "days_after_event", "unit_cf" if "unit_cf" in l else "accn"]]
    best = best.loc[:, ~best.columns.duplicated()]
    d = d.merge(best, on="accn", how="left")
    d["period_end"] = d.period.map(period_end)
    d["period_covered"] = d.period_end <= d.event_date
    d["prior_d"] = d.prior_value.map(D); d["rest_d"] = d.restated_value.map(D); d["adj_d"] = d.adj_value.map(D)
    d["ratio"] = [ratio(p, r) for p, r in zip(d.prior_d, d.rest_d)]
    d["is_share"] = d.concept.str.contains(SHARE_RE) | d.unit.fillna("").str.contains("shares", case=False)
    # split signature: >=2 share-COUNT facts in the same filing whose ratio (or its inverse) is the same clean integer k in 2..1000;
    # EPS facts in that filing then qualify if their ratio is ~1/k (within 5%)
    def clean_k(r):
        try: f = float(r)
        except (TypeError, ValueError): return None
        if not f > 0: return None
        k = f if f >= 1 else 1 / f
        return round(k) if 2 <= round(k) <= 1000 and abs(k - round(k)) / k < 1e-3 else None
    d["is_eps"] = d.concept.str.contains(r"Per\w*Share", case=False, regex=True)
    cnt = d[d.is_share & ~d.is_eps].assign(k=lambda x: x.ratio.map(clean_k)).dropna(subset=["k"]).groupby(["accn", "k"]).size()
    split_k = {}
    for (a, k), v in cnt.items():
        if v >= 2: split_k.setdefault(a, set()).add(k)
    rows = []
    for r in d.to_dict("records"):
        ev = member_evidence(r)
        amend0 = r.get("link_type") == "AMENDMENT"; covered0 = bool(r.get("period_covered"))
        if amend0 and covered0: ev.setdefault("C6", "EVENT_4.02_AMENDMENT")   # Item 4.02 = non-reliance because of an error
        p, rv, a = r["prior_d"], r["rest_d"], r["adj_d"]
        if p is not None and rv is not None: changed = p != rv
        elif a is not None: changed = a != 0
        else: changed = None
        sig = []
        rt = r["ratio"]
        if rt is not None and changed:
            if rt in POW10: sig.append("SCALE_10^k")
            if rt == -1: sig.append("SIGN_FLIP")
            ks = split_k.get(r["accn"], set())
            if r["is_share"] and not r["is_eps"] and clean_k(rt) in ks: sig.append("SHARE_RATIO_SPLIT")
            if r["is_eps"] and float(rt) > 0 and abs(p) >= Decimal("0.10") and any(abs(float(rt) * k - 1) < 0.05 or abs(float(rt) / k - 1) < 0.05 for k in ks): sig.append("SHARE_RATIO_SPLIT")
        amend, covered = amend0, covered0
        spac = str(r.get("sic")) == "6770" or bool(SPAC_NAME.search(str(r.get("name"))))
        names = " ".join(x for x in locals_of(r) if x not in GENERIC_STD and x not in STD and x != "ScenarioPreviouslyReportedMember").lower()
        sub, rule = "", ""
        if changed is False:
            prim, sec, conf, rule = "C0", [], "HIGH", "R0:no_value_change"
        else:
            classes = set(ev)
            if "SHARE_RATIO_SPLIT" in sig or "SCALE_10^k" in sig or "SIGN_FLIP" in sig: sigc = {"C3"}
            else: sigc = set()
            event_only = set(ev.values()) == {"EVENT_4.02_AMENDMENT"}
            if sigc and event_only:
                prim, sec = "C3", ["C6"]
                conf = "MEDIUM" if "SHARE_RATIO_SPLIT" in sig else "REVIEW"
                rule = "R2:" + ("share_ratio_signature" if "SHARE_RATIO_SPLIT" in sig else "scale_or_sign_signature") + "+inside_4.02_amendment"
            elif classes:
                prim = next(c for c in PRECEDENCE if c in classes)
                sec = [c for c in PRECEDENCE if c in classes and c != prim]
                strong = ev[prim].startswith("STD")
                conf = "HIGH" if (strong and len(classes) == 1 and prim != "C7" and r["tier"] in ("A_reconciled", "B_prior_and_restated")
                                  and not (prim in ("C4", "C5") and covered)) else "MEDIUM"
                rule = f"R1:member[{prim}:{ev[prim]}]" + (f"+{','.join(sec)}" if sec else "")
                if prim == "C6" and event_only and not sec: rule = "R3:generic_member+4.02_amendment+period_covered"
                # known pitfalls -> force review
                if prim in ("C4", "C5", "C7") and covered:
                    conf, rule = "REVIEW", rule + "|P1:non_error_member_in_period_covered_by_4.02"
                if prim == "C7" and conf != "REVIEW":
                    conf, rule = "REVIEW", rule + "|P4:C7_members_often_misused"
                if prim in ("C5", "C7") and spac:
                    sec = [prim] + [c for c in sec if c != prim]; prim, conf = "C6", "MEDIUM"
                    rule += "|P3:SPAC_equity_classification_is_error_correction"
                if prim == "C5" and re.search(r"warrant|temporaryequity|redeem", names):
                    prim, sec, conf, rule = "C6", ["C5"], "MEDIUM", rule + "|P2:error_correcting_reclassification"
            elif sigc and "SHARE_RATIO_SPLIT" in sig:
                prim, sec, conf, rule = "C3", [], "MEDIUM", "R2:share_ratio_signature"
            elif sigc:
                prim, sec, conf, rule = "C3", [], "REVIEW", "R2:scale_or_sign_signature"
            elif amend and covered:
                prim, sec, conf, rule = "C6", [], "MEDIUM", "R3:generic_member+4.02_amendment+period_covered"
            elif covered and r.get("link_type") == "NEXT_ORIGINAL" and re.search(r"restat", names):
                prim, sec, conf, rule = "C6", [], "MEDIUM", "R4:generic+restated_naming+next_report_after_4.02"
            elif PPA.search(r["concept"]) and not covered:
                prim, sec, conf, rule = "C7", [], "REVIEW", "R6:purchase_price_allocation_update(measurement_period)"
            elif covered and r.get("link_type") == "NEXT_ORIGINAL":
                prim, sec, conf, rule = "C6", [], "REVIEW", "R5:generic_member+next_report_after_4.02+period_covered"
            else:
                prim, sec, conf, rule = "C8", [], "REVIEW", "R9:no_discriminating_evidence"
            if r["tier"] in ("C_mismatch", "D_incomplete") and conf == "HIGH": conf = "MEDIUM"
            if prim == "C6":
                if amend and covered: sub = "C6a_BigR"
                elif re.search(r"revis(ed|ion)(?!ofpriorperiod)|immaterial", names.replace("revisionofpriorperiod", "")) and not amend: sub = "C6b_littler"
                elif re.search(r"restat", names): sub = "C6a_BigR?"
                else: sub = "C6_unspecified"
            if prim == "C7": sub = "C7b_estimate_or_provisional" if ("R6" in rule or re.search("measurementperiod|provisional", names)) else "C7a_principle"
        rows.append({"fact_key": r["fact_key"], "event_accn": r.get("event_accn"), "event_date": r.get("event_date"),
                     "link_type": r.get("link_type"), "days_after_event": r.get("days_after_event"),
                     "period_covered": covered, "changed": changed, "ratio": None if rt is None else float(rt),
                     "signatures": "|".join(sig), "member_evidence": "|".join(f"{k}:{v}" for k, v in ev.items()),
                     "auto_primary": prim, "auto_secondary": "|".join(sec), "auto_subtype": sub,
                     "auto_confidence": conf, "auto_rule": rule})
    lab = pd.DataFrame(rows)
    # P5 (filing-level consistency test): a pure reclassification cannot change net income, equity, EPS or comprehensive
    # income. If any C5-labelled fact of a filing is such a total and changed, every C5 fact of that filing goes to review.
    lab = lab.merge(d[["fact_key", "accn", "concept"]], on="fact_key", how="left")
    bad = set(lab[(lab.auto_primary == "C5") & (lab.changed == True) & lab.concept.str.match(TOTALS)].accn)
    m = (lab.auto_primary == "C5") & lab.accn.isin(bad)
    lab.loc[m, "auto_confidence"] = "REVIEW"
    lab.loc[m, "auto_rule"] = lab.loc[m, "auto_rule"] + "|P5:totals_changed_under_reclassification"
    lab.loc[m, "auto_secondary"] = lab.loc[m, "auto_secondary"].map(lambda x: "|".join(sorted(set(filter(None, x.split("|"))) | {"C6"})))
    return d, lab.drop(columns=["accn", "concept"])

if __name__ == "__main__":
    DATA, OUT = sys.argv[1:3]
    d, lab = prelabel(DATA)
    keep = ["fact_key", "cik", "name", "sic", "concept", "period", "unit_cf", "other_dims", "prior_member", "prior_value",
            "adj_members", "adj_subtypes", "adj_value", "restated_source", "restated_value", "other_members", "tier", "check",
            "accn", "form", "filingDate", "orig_accn", "orig_form", "orig_filed", "lineage_status"]
    out = d[keep].merge(lab, on="fact_key", how="left")
    out.to_csv(OUT, index=False)
    print(out.auto_primary.value_counts().to_string()); print(out.auto_confidence.value_counts().to_string())
