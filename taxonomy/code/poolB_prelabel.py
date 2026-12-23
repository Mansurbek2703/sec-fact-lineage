"""ANTV-R0 rules for Pool B (companyfacts diffs, no RestatementAxis). usage: poolB_prelabel.py POOLB_DIR"""
import sys, re, ast
from decimal import Decimal
import pandas as pd
B = sys.argv[1]
v = pd.read_csv(f"{B}/poolB_value_changes.csv", dtype=str)
def D(x): return Decimal(x)
def rounding(a, b):
    for k in (3, 6):
        q = Decimal(10) ** k
        for x, y in ((a, b), (b, a)):
            if y % q == 0 and y != 0 and abs(x - y) <= q / 2 and x % q != 0: return True
    return False
def clean_k(r):
    f = float(r); 
    if f <= 0: return None
    k = f if f >= 1 else 1 / f
    return round(k) if 2 <= round(k) <= 1000 and abs(k - round(k)) / k < 1e-3 else None
v["p"] = v.prior_value.map(D); v["n"] = v.new_value.map(D)
v["ratio"] = [None if p == 0 else n / p for p, n in zip(v.p, v.n)]
is_share = v.unit.str.lower().eq("shares")
v["k"] = [clean_k(r) if (s and r is not None) else None for r, s in zip(v.ratio, is_share)]
ks = v.dropna(subset=["k"]).groupby(["new_accn", "k"]).size()
split = {a for (a, k), c in ks.items() if c >= 2}
POW10 = {Decimal(10) ** k for k in (1, 2, 3, 6, 9)} | {Decimal(1) / Decimal(10) ** k for k in (1, 2, 3, 6, 9)}
rows = []
for r in v.itertuples():
    link = ast.literal_eval(r.link) if isinstance(r.link, str) else None
    pend = r.period.split("--")[-1]
    covered = bool(link and pend <= link[1]); amend = bool(link and link[2] == "AMENDMENT")
    sig = []
    if r.ratio is not None and r.ratio in POW10: sig.append("SCALE_10^k")
    if r.ratio is not None and r.ratio == -1: sig.append("SIGN_FLIP")
    if rounding(r.p, r.n): sig.append("ROUNDING")
    if pd.notna(r.k) and r.new_accn in split: sig.append("SHARE_RATIO_SPLIT")
    if r.reverts == "True": sig.append("REVERTS")
    if r.axis_covered == "True": prim, conf, rule = "AXIS", "-", "covered_by_poolA"
    elif "ROUNDING" in sig: prim, conf, rule = "C3", "MEDIUM", "B1:rounding_precision_change"
    elif "SHARE_RATIO_SPLIT" in sig: prim, conf, rule = "C3", "MEDIUM", "B2:share_ratio_signature"
    elif "SCALE_10^k" in sig or "SIGN_FLIP" in sig: prim, conf, rule = "C3", "REVIEW", "B3:scale_or_sign_signature"
    elif amend and covered: prim, conf, rule = "C6", "MEDIUM", "B4:amendment_after_4.02+period_covered"
    elif covered: prim, conf, rule = "C6", "REVIEW", "B5:next_report_after_4.02+period_covered"
    elif re.search(r"^us-gaap:BusinessCombination(RecognizedIdentifiable|ProvisionalInformation)|Goodwill(Acquired|PurchaseAccountingAdjustments)", r.concept) and not covered:
        prim, conf, rule = "C7", "REVIEW", "B7:purchase_price_allocation_update(measurement_period)"
    elif re.search(r"discontinu", r.concept, re.I) or r.new_form in ("8-K", "8-K/A"): prim, conf, rule = "C4", "REVIEW", "B6:discontinued_concept_or_8K_recast"
    else: prim, conf, rule = "C8", "REVIEW", "B9:no_discriminating_evidence(C5/C4/C6b/C3 candidates)"
    rows.append({"signatures": "|".join(sig), "event_accn": link[0] if link else None, "event_date": link[1] if link else None,
                 "link_type": link[2] if link else None, "period_covered": covered, "auto_primary": prim, "auto_confidence": conf, "auto_rule": rule})
v = pd.concat([v.drop(columns=["p", "n", "k"]).reset_index(drop=True), pd.DataFrame(rows)], axis=1)
v.to_csv(f"{B}/poolB_value_changes_prelabel.csv", index=False)
print(pd.crosstab(v.auto_rule, v.auto_confidence, margins=True).to_string())
