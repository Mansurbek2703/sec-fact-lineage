"""Step 3: build the restated-fact dataset and lineage edges.
For each RestatementAxis record (prior value, adjustment, restated value) find, in the
SEC companyfacts API, the ORIGINAL filing that first reported the prior value
(same concept/period/unit, filed before the restating filing) -> lineage edge
original_fact(accn_orig) --[superseded_by, adjustment, subtype]--> restated_fact(accn_restating).
usage: 03_lineage.py WORK_PREFIX OUT_DIR DATA_DIR"""
import sys, os, json
from decimal import Decimal
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import fetch_json
W, OUT, DATA = sys.argv[1:4]
links = pd.read_csv(f"{W}_links.csv", dtype=str)
tr = pd.read_csv(f"{W}_triples.csv", dtype=str)
comp = pd.read_csv(f"{DATA}/companies.csv", dtype=str)
fil = links.drop_duplicates("accn")[["accn", "cik", "form", "filingDate", "reportDate"]]
tr = tr.merge(fil, on="accn", how="left")

def unit_local(u): return "/".join(p.split(":")[-1] for p in str(u).split("/"))
def D(x):
    try: return Decimal(x)
    except Exception: return None
tr["unit_cf"] = tr.unit.map(unit_local)
# quality tier
def tier(r):
    if r.check in ("MATCH_EXACT", "MATCH_ROUNDING"): return "A_reconciled"
    if r.check == "NO_ADJUSTMENT_FACT": return "B_prior_and_restated"
    if r.check == "MISMATCH": return "C_mismatch"
    return "D_incomplete"
tr["tier"] = tr.apply(tier, axis=1)

cf_cache = {}
def cfacts(cik):
    if cik not in cf_cache:
        cf_cache[cik] = fetch_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json", f"cf/{cik}.json") or {}
    return cf_cache[cik]

res = []
cand = tr[tr.tier.isin(["A_reconciled", "B_prior_and_restated"])]
for i, r in enumerate(cand.itertuples(index=False)):
    out = {"orig_accn": None, "orig_form": None, "orig_filed": None, "n_earlier_reports_of_prior": 0,
           "restated_in_cf": None, "lineage_status": "NOT_CHECKED"}
    if isinstance(r.other_dims, str) and r.other_dims:
        out["lineage_status"] = "DIMENSIONAL_NOT_IN_COMPANYFACTS"
    else:
        tax, name = r.concept.split(":", 1)
        tax = {"custom": None}.get(tax, tax)
        series = (cfacts(r.cik).get("facts", {}).get(tax or "", {}).get(name, {}).get("units", {}).get(r.unit_cf)) if tax else None
        if not series:
            out["lineage_status"] = "CONCEPT_NOT_IN_COMPANYFACTS" if tax else "CUSTOM_CONCEPT"
        else:
            if "--" in r.period: s, e = r.period.split("--")
            else: s, e = None, r.period
            same = [f for f in series if f.get("end") == e and f.get("start") == s]
            pv, rv = D(r.prior_value), D(r.restated_value)
            earlier = [f for f in same if f["filed"] < r.filingDate and D(str(f["val"])) == pv]
            out["restated_in_cf"] = any(f["accn"] == r.accn and D(str(f["val"])) == rv for f in same)
            if earlier:
                first = sorted(earlier, key=lambda f: f["filed"])[0]
                out.update(orig_accn=first["accn"], orig_form=first["form"], orig_filed=first["filed"],
                           n_earlier_reports_of_prior=len(earlier), lineage_status="LINKED")
            else:
                other_vals = [f for f in same if f["filed"] < r.filingDate]
                out["lineage_status"] = "EARLIER_VALUE_DIFFERS" if other_vals else "NO_EARLIER_REPORT"
    res.append(out)
    if i % 5000 == 0: print(i, len(cand), len(cf_cache), flush=True)
cand = pd.concat([cand.reset_index(drop=True), pd.DataFrame(res)], axis=1)
rest = tr[~tr.tier.isin(["A_reconciled", "B_prior_and_restated"])].assign(lineage_status="NOT_APPLICABLE")
allr = pd.concat([cand, rest], ignore_index=True)
# canonical (deduplicated) restated fact: same company/concept/period/unit/dims/prior/restated value
allr["fact_key"] = allr[["cik", "concept", "period", "unit_cf", "other_dims", "prior_value", "restated_value"]].fillna("").agg("|".join, axis=1)
allr["first_restating_filed"] = allr.groupby("fact_key").filingDate.transform("min")
allr = allr.merge(comp[["cik", "name", "sic"]], on="cik", how="left")
allr.to_csv(f"{OUT}/restatement_records_all.csv", index=False)
canon = allr.sort_values(["filingDate"]).drop_duplicates("fact_key")
canon.to_csv(f"{OUT}/restatement_facts_dedup.csv", index=False)
edges = canon[canon.lineage_status == "LINKED"][["cik", "name", "concept", "period", "unit_cf", "orig_accn", "orig_form", "orig_filed", "prior_value",
        "accn", "form", "filingDate", "restated_value", "adj_value", "implied_adj", "adj_subtypes", "tier"]].rename(columns={
        "accn": "restating_accn", "form": "restating_form", "filingDate": "restating_filed"})
edges.to_csv(f"{OUT}/lineage_edges.csv", index=False)
print("records", len(allr), "dedup", len(canon), "edges", len(edges))
print(canon.tier.value_counts().to_dict()); print(canon.lineage_status.value_counts().to_dict())
