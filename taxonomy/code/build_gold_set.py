"""Stratified gold-set sample for C1–C8 annotation (seed 20261219).
usage: build_gold_set.py POOLA_PRELABEL POOLB_DIR EVENT_8K_TEXT OUT_CSV"""
import sys, re, os
import pandas as pd
PA, PB, EVT, OUT = sys.argv[1:5]
SEED = 20261219
A = pd.read_csv(PA, dtype=str)
Bv = pd.read_csv(f"{PB}/poolB_value_changes_prelabel.csv", dtype=str)
Bm = pd.read_csv(f"{PB}/poolB_concept_migrations.csv", dtype=str)
Bp = pd.read_csv(f"{PB}/poolB_period_shifts.csv", dtype=str)
E = pd.read_csv(EVT, dtype=str)
KW = {"irregularity": r"fraud|irregularit|misconduct|intentional|investigation", "warrant": r"\bwarrant",
      "temp_equity": r"temporary equity|subject to possible redemption", "revenue": r"\brevenue", "lease": r"\blease",
      "inventory": r"\binventor", "income_tax": r"income tax", "misclassification": r"misclassif|reclassif",
      "immaterial": r"\bimmaterial", "discontinued": r"discontinued operation"}
E["evt_text"] = E.item402_text.fillna("")
E["evt_keywords"] = E.evt_text.map(lambda s: "|".join(k for k, p in KW.items() if re.search(p, s, re.I)))
E["evt_excerpt"] = E.evt_text.str.slice(0, 700)
E = E.rename(columns={"url": "event_8k_url"})[["event_accn", "event_8k_url", "evt_keywords", "evt_excerpt"]]

def stratum_A(r):
    rule = r.auto_rule
    if rule.startswith("R0"): return "A00_no_change"
    if "P3" in rule: return "A07_spac_P3"
    if "P1" in rule and r.auto_primary in ("C5", "C7"): return "A05_C5_P1_review" if r.auto_primary == "C5" else "A06_C7_P1_review"
    if rule.startswith("R1"):
        if r.auto_primary == "C6": return "A01_C6_member_high" if r.auto_confidence == "HIGH" else "A02_C6_member_medium"
        return {"C5": "A03_C5_member", "C7": "A04_C7_member", "C4": "A08_C4_member"}.get(r.auto_primary, "A99")
    if rule.startswith("R2:share"): return "A09_C3_split"
    if rule.startswith("R2"): return "A10_C3_scale_sign"
    return {"R3": "A11_C6_R3_amend", "R4": "A12_C6_R4_naming", "R5": "A13_C6_R5_next_review", "R6": "A15_C7_R6_PPA", "R9": "A14_C8_R9"}[rule[:2]]
A["stratum"] = A.apply(stratum_A, axis=1)
QA = {"A00_no_change": 15, "A01_C6_member_high": 30, "A02_C6_member_medium": 25, "A03_C5_member": 25, "A04_C7_member": 20,
      "A05_C5_P1_review": 30, "A06_C7_P1_review": 25, "A07_spac_P3": 20, "A08_C4_member": 30, "A09_C3_split": 25,
      "A10_C3_scale_sign": 20, "A11_C6_R3_amend": 35, "A12_C6_R4_naming": 20, "A13_C6_R5_next_review": 35, "A14_C8_R9": 20, "A15_C7_R6_PPA": 15}
B_STRAT = {"B1": "B01_C3_rounding", "B2": "B02_C3_split", "B3": "B03_C3_scale_sign", "B4": "B04_C6_amend", "B5": "B05_C6_next_review",
           "B6": "B06_C4_discontinued_8K", "B7": "B10_C7_PPA", "B9": "B09_C8_unexplained"}
Bv = Bv[Bv.auto_rule != "covered_by_poolA"].copy(); Bv["stratum"] = Bv.auto_rule.str[:2].map(B_STRAT)
QB = {"B01_C3_rounding": 12, "B02_C3_split": 15, "B03_C3_scale_sign": 15, "B04_C6_amend": 20, "B05_C6_next_review": 20,
      "B06_C4_discontinued_8K": 15, "B10_C7_PPA": 10, "B09_C8_unexplained": 35}

def sample(df, quota, cap_company=2, global_seen=None):
    out = []
    for s, q in quota.items():
        g = df[df.stratum == s].sample(frac=1, random_state=SEED)
        g = g.groupby("cik").head(cap_company)                         # company cap inside a stratum
        if global_seen is not None: g = g[~g.cik.map(lambda c: global_seen.get(c, 0) >= 6)]
        take = g.head(q)
        for c in take.cik: 
            if global_seen is not None: global_seen[c] = global_seen.get(c, 0) + 1
        out.append(take.assign(stratum_pop=int((df.stratum == s).sum()), stratum_n=len(take)))
    return pd.concat(out, ignore_index=True)
seen = {}
sa = sample(A, QA, global_seen=seen); sb = sample(Bv, QB, global_seen=seen)
# C2 / C1 candidates: drop trivially equal-value-different-statement pairs only by sampling diversity
Bm["stratum"] = "B07_C2_concept_migration"; Bp["stratum"] = "B08_C1_period_shift"
sm = sample(Bm, {"B07_C2_concept_migration": 25}, cap_company=2); sp = sample(Bp, {"B08_C1_period_shift": 20}, cap_company=2)

U = "https://www.sec.gov/Archives/edgar/data/{}/{}/"
def url(cik, accn): return U.format(int(cik), str(accn).replace("-", "")) if isinstance(accn, str) else ""
rows = []
for r in sa.itertuples():
    rows.append(dict(pool="A_RestatementAxis", stratum=r.stratum, stratum_pop=r.stratum_pop, cik=r.cik, company=r.name, sic=r.sic,
        concept=r.concept, period=r.period, unit=r.unit_cf, other_dims=r.other_dims,
        old_accn=r.orig_accn, old_form=r.orig_form, old_filed=r.orig_filed, old_value=r.prior_value,
        new_accn=r.accn, new_form=r.form, new_filed=r.filingDate, new_value=r.restated_value, adj_value=r.adj_value,
        xbrl_members=f"prior={r.prior_member}; adj={r.adj_members}; restated={r.restated_source}; other={r.other_members}",
        tier=r.tier, event_accn=r.event_accn, event_date=r.event_date, link_type=r.link_type, period_covered=r.period_covered,
        signatures=r.signatures, auto_primary=r.auto_primary, auto_secondary=r.auto_secondary, auto_subtype=r.auto_subtype,
        auto_confidence=r.auto_confidence, auto_rule=r.auto_rule))
for r in sb.itertuples():
    rows.append(dict(pool="B_companyfacts_diff", stratum=r.stratum, stratum_pop=r.stratum_pop, cik=r.cik, concept=r.concept, period=r.period,
        unit=r.unit, old_accn=r.orig_accn, old_form=r.orig_form, old_filed=r.orig_filed, old_value=r.prior_value,
        new_accn=r.new_accn, new_form=r.new_form, new_filed=r.new_filed, new_value=r.new_value,
        event_accn=r.event_accn, event_date=r.event_date, link_type=r.link_type, period_covered=r.period_covered,
        signatures=r.signatures, auto_primary=r.auto_primary, auto_confidence=r.auto_confidence, auto_rule=r.auto_rule))
for r in sm.itertuples():
    rows.append(dict(pool="B_companyfacts_diff", stratum=r.stratum, stratum_pop=r.stratum_pop, cik=r.cik, concept=f"{r.old_concept} -> {r.new_concept}",
        period=r.period, unit=r.unit, old_accn=r.orig_accn, old_form=r.orig_form, old_filed=r.orig_filed, old_value=r.value,
        new_accn=r.new_accn, new_form=r.new_form, new_filed=r.new_filed, new_value=r.value, signatures="SAME_VALUE_NEW_CONCEPT",
        auto_primary="C2", auto_confidence="REVIEW", auto_rule="B7:same_value_concept_swap"))
for r in sp.itertuples():
    rows.append(dict(pool="B_companyfacts_diff", stratum=r.stratum, stratum_pop=r.stratum_pop, cik=r.cik, concept=r.concept,
        period=f"{r.old_period} -> {r.new_period}", unit=r.unit, old_accn=r.orig_accn, old_form=r.orig_form, old_filed=r.orig_filed,
        old_value=r.prior_value, new_accn=r.new_accn, new_form=r.new_form, new_filed=r.new_filed, new_value=r.new_value,
        signatures=f"PERIOD_SHIFT_{r.shift_days}d", auto_primary="C1", auto_confidence="REVIEW", auto_rule="B8:period_bounds_shift_1to7d"))
G = pd.DataFrame(rows)
comp = pd.read_csv(os.environ.get("COMPANIES_CSV", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../data/companies.csv")), dtype=str)[["cik", "name", "sic"]]
G = G.merge(comp, on="cik", how="left"); G["company"] = G.company.fillna(G.name); G["sic"] = G.sic_x.fillna(G.sic_y) if "sic_x" in G else G.sic
G = G.drop(columns=[c for c in ("name", "sic_x", "sic_y") if c in G])
G = G.merge(E, on="event_accn", how="left")
G["old_filing_url"] = [url(c, a) for c, a in zip(G.cik, G.old_accn)]
G["new_filing_url"] = [url(c, a) for c, a in zip(G.cik, G.new_accn)]
G["sampling_weight"] = G.stratum_pop.astype(float) / G.groupby("stratum").stratum.transform("size")
G = G.sample(frac=1, random_state=SEED).reset_index(drop=True)                # blind order: annotator must not infer stratum
# priority 1 = core set (~60%), stratified; priority 2 = extension
G["priority"] = 2
for s, g in G.groupby("stratum"):
    G.loc[g.index[: max(5, int(round(len(g) * 0.6)))], "priority"] = 1
# double-annotation subset for agreement (kappa): 20% of core, stratified
G["double_annotate"] = False
for s, g in G[G.priority == 1].groupby("stratum"):
    G.loc[g.index[: max(1, int(round(len(g) * 0.2)))], "double_annotate"] = True
G.insert(0, "gold_id", [f"G{i+1:04d}" for i in range(len(G))])
for c in ["gold_primary", "gold_secondary", "gold_c6_subtype", "gold_irregularity", "gold_evidence_type", "gold_evidence_quote",
          "gold_evidence_location", "gold_confidence", "annotator", "annotated_on", "notes"]:
    G[c] = ""
G.to_csv(OUT, index=False)
print(len(G)); print(G.groupby(["pool", "stratum"]).agg(n=("gold_id", "size"), pop=("stratum_pop", "first"), core=("priority", lambda x: (x == 1).sum())).to_string())
print("double:", G.double_annotate.sum(), "core:", (G.priority == 1).sum(), "companies:", G.cik.nunique())
