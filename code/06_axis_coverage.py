"""Step 6: tagging coverage. For every filing in which Pool B detects a changed value, open the filing's own
XBRL instance and test whether the changed fact carries a RestatementAxis context IN THAT FILING.
usage: 06_axis_coverage.py POOLB_PRELABEL_CSV OUT_CSV"""
import sys, os, re, concurrent.futures as cf
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import fetch, fetch_json
from xbrl_restatement import parse_instance, is_restatement_axis, classify_member
LINK = re.compile(r"_(cal|def|lab|pre|ref)\.xml$", re.I)
v = pd.read_csv(sys.argv[1], dtype=str)
todo = v.groupby("new_accn").cik.first().to_dict()
need = v.groupby("new_accn").apply(lambda g: set(zip(g.concept, g.period)), include_groups=False).to_dict()
def work(it):
    a, cik = it; nd = a.replace("-", ""); base = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{nd}"
    try:
        idx = fetch_json(f"{base}/index.json", f"idx/{nd}.json")
        if not idx: return a, "NO_INDEX", {}
        n = [i["name"] for i in idx["directory"]["item"]]
        c = [x for x in n if x.lower().endswith("_htm.xml")] or [x for x in n if x.lower().endswith(".xml") and not LINK.search(x)
             and x != "FilingSummary.xml" and not x.lower().startswith(("financial_report", "metalink"))]
        if not c: return a, "NO_INSTANCE", {}
        b = fetch(f"{base}/{sorted(c, key=len)[0]}")
        out = {}
        for f in parse_instance(b):
            k = (f["concept"], f["period"])
            if k not in need[a]: continue
            ax = [d for d in f["dims"] if is_restatement_axis(d)]
            if ax and len(f["dims"]) == 1: out[k] = "AXIS_NONDIM"
            elif ax: out.setdefault(k, "AXIS_DIM")
        return a, "OK", out
    except Exception as e: return a, "ERROR:" + type(e).__name__, {}
st, hit = {}, {}
with cf.ThreadPoolExecutor(3) as p:
    for i, (a, s, o) in enumerate(p.map(work, todo.items())):
        st[a] = s; hit[a] = o
        if i % 200 == 0: print(i, len(todo), flush=True)
v["instance_status"] = v.new_accn.map(st)
v["axis_in_filing"] = [hit[a].get((c, p), "NONE") for a, c, p in zip(v.new_accn, v.concept, v.period)]
v.to_csv(sys.argv[2], index=False)
print(pd.Series(st).value_counts(), v.axis_in_filing.value_counts())
