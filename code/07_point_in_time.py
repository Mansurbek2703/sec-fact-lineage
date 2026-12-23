"""Step 7: point-in-time experiment on the Pool B companies.
Reference state K(t): the most recently filed value with filing date <= t (transaction-time semantics).
Policies that ignore transaction time are scored against K(t) on a query grid of calendar quarter-ends."""
import sys, os, json, collections
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import fetch_json
SAMPLE, OUT = sys.argv[1:3]
ciks = pd.read_csv(SAMPLE, dtype=str).cik.str.zfill(10)
HEAD = ["NetIncomeLoss", "OperatingIncomeLoss", "Assets", "Liabilities", "StockholdersEquity", "RetainedEarningsAccumulatedDeficit",
        "NetCashProvidedByUsedInOperatingActivities", "EarningsPerShareBasic", "EarningsPerShareDiluted", "IncomeTaxExpenseBenefit", "GrossProfit", "Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax"]
grid = [d.strftime("%Y-%m-%d") for d in pd.date_range("2020-03-31", "2025-12-31", freq="QE")]
rows = []
for cik in ciks:
    cf = fetch_json(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json", f"cf/{cik}.json") or {}
    for name, body in cf.get("facts", {}).get("us-gaap", {}).items():
        for unit, arr in body.get("units", {}).items():
            ser = collections.defaultdict(list)
            for f in arr:
                if f.get("filed", "") >= "2018-01-01" and f["filed"] <= "2025-12-31": ser[(f.get("start"), f["end"])].append((f["filed"], f["accn"], f["val"]))
            for (s, e), v in ser.items():
                if e < "2019-01-01": continue
                v.sort(); first, last = v[0][2], v[-1][2]
                vals = {x[2] for x in v}
                q = nl = nf = nl1 = 0; signl = 0
                for t in grid:
                    known = [x for x in v if x[0] <= t]
                    if not known: continue
                    k = known[-1][2]; q += 1
                    if last != k:
                        nl += 1; nl1 += (k == 0 or abs(last - k) / abs(k) > .01); signl += (k * last < 0)
                    nf += first != k
                if q: rows.append((cik, name, unit, s, e, len(v), len(vals), q, nl, nl1, signl, nf, name in HEAD))
d = pd.DataFrame(rows, columns="cik concept unit start end n_reports n_values q latest_wrong latest_wrong_1pct latest_sign first_wrong headline".split())
d.to_csv(OUT, index=False)
rng = np.random.default_rng(1)
def boot(g, a, b="q", B=2000):
    m = g.groupby("cik")[[a, b]].sum().to_numpy(float); n = len(m)
    x = [(lambda s: s[0] / s[1])(m[rng.integers(0, n, n)].sum(0)) for _ in range(B)]
    return f"{m[:,0].sum()/m[:,1].sum():.4f} [{np.percentile(x,2.5):.4f},{np.percentile(x,97.5):.4f}]"
d["one"] = 1; d["multi"] = (d.n_reports > 1) * 1; d["revised"] = (d.n_values > 1) * 1
for n, g in (("all", d), ("reported>1", d[d.multi == 1]), ("headline", d[d.headline]), ("headline>1", d[d.headline & (d.multi == 1)])):
    print(n, "facts", len(g), "queries", g.q.sum(), "cos", g.cik.nunique(), "revised", boot(g, "revised", "one"))
    for c in ("latest_wrong", "latest_wrong_1pct", "latest_sign", "first_wrong"): print("   ", c, g[c].sum(), boot(g, c))
