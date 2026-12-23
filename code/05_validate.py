"""Step 5: independent validation on a random sample of lineage edges:
re-open the ORIGINAL filing's own XBRL instance (not companyfacts) and check that
the 'previously reported' value is there for the same concept/period/unit with no dimensions.
usage: 05_validate.py OUT_DIR N"""
import sys, os, re
from decimal import Decimal
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import fetch, fetch_json
from xbrl_restatement import parse_instance
OUT, N = sys.argv[1], int(sys.argv[2])
e = pd.read_csv(f"{OUT}/lineage_edges.csv", dtype=str)
# one edge per company first (diversity), then fill randomly
s = e.sample(frac=1, random_state=7).drop_duplicates("cik").head(N)
LINK = re.compile(r"_(cal|def|lab|pre|ref)\.xml$", re.I)
rows = []
for r in s.itertuples(index=False):
    nd = r.orig_accn.replace("-", ""); base = f"https://www.sec.gov/Archives/edgar/data/{int(r.cik)}/{nd}"
    idx = fetch_json(f"{base}/index.json", f"idx/{nd}.json"); res = "NO_INDEX"
    if idx:
        names = [i["name"] for i in idx["directory"]["item"]]
        c = [n for n in names if n.lower().endswith("_htm.xml")] or [n for n in names if n.lower().endswith(".xml") and not LINK.search(n) and n != "FilingSummary.xml"]
        if not c: res = "NO_INSTANCE"
        else:
            facts = parse_instance(fetch(f"{base}/{sorted(c, key=len)[0]}", f"inst/{nd}.xml"))
            unit = lambda u: "/".join(p.split(":")[-1] for p in str(u).split("/"))
            hit = [f for f in facts if f["concept"] == r.concept and f["period"] == r.period and unit(f["unit"]) == r.unit_cf and not f["dims"]]
            res = "CONFIRMED" if any(f["value"] == Decimal(r.prior_value) for f in hit) else ("VALUE_DIFFERS" if hit else "NOT_FOUND")
    rows.append({**r._asdict(), "validation": res})
v = pd.DataFrame(rows); v.to_csv(f"{OUT}/validation_sample.csv", index=False)
print(v.validation.value_counts().to_dict())
