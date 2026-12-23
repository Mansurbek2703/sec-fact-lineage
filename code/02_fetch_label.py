"""Step 2: link each Item 4.02 event to candidate periodic filings (amendments and the
next original reports), download their XBRL instance, extract RestatementAxis triples.
usage: 02_fetch_label.py DATA_DIR OUT_PREFIX [--sample N] [--ciks a,b]"""
import sys, os, json, re, argparse, datetime as dt, concurrent.futures as cf, traceback
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import fetch, fetch_json
from xbrl_restatement import parse_instance, extract_triples

ap = argparse.ArgumentParser(); ap.add_argument("data"); ap.add_argument("out")
ap.add_argument("--sample", type=int, default=0); ap.add_argument("--ciks", default="")
ap.add_argument("--window", type=int, default=400); ap.add_argument("--n_orig", type=int, default=3)
ap.add_argument("--workers", type=int, default=6)
a = ap.parse_args()
ev = pd.read_csv(f"{a.data}/events_item402_2020_2025.csv", dtype=str)
per = pd.read_csv(f"{a.data}/periodic_filings.csv", dtype=str)
ev = ev[ev.form == "8-K"].copy()  # 8-K/A treated as follow-ups of the same event
if a.ciks: ev = ev[ev.cik.isin([c.zfill(10) for c in a.ciks.split(",")])]
if a.sample: ev = ev.sample(a.sample, random_state=42)
ev["event_id"] = ev.cik + "_" + ev.accessionNumber
per["fd"] = pd.to_datetime(per.filingDate)
links = []
for _, e in ev.iterrows():
    d0 = pd.Timestamp(e.filingDate)
    p = per[(per.cik == e.cik) & (per.fd >= d0 - pd.Timedelta(days=3)) & (per.fd <= d0 + pd.Timedelta(days=a.window))].sort_values("fd")
    amend = p[p.form.str.endswith("/A")]
    orig = p[~p.form.str.endswith("/A")].head(a.n_orig)
    for kind, sub in (("AMENDMENT", amend), ("NEXT_ORIGINAL", orig)):
        for _, f in sub.iterrows():
            links.append({"event_id": e.event_id, "cik": e.cik, "event_date": e.filingDate, "event_accn": e.accessionNumber,
                          "link_type": kind, "accn": f.accessionNumber, "form": f.form, "filingDate": f.filingDate,
                          "reportDate": f.reportDate, "isXBRL": f.isXBRL, "days_after_event": (f.fd - d0).days})
links = pd.DataFrame(links)
print("events", len(ev), "candidate links", len(links), "unique filings", links.accn.nunique() if len(links) else 0, flush=True)

LINKBASE = re.compile(r"_(cal|def|lab|pre|ref)\.xml$", re.I)
def find_instance(cik, accn):
    nd = accn.replace("-", ""); base = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{nd}"
    idx = fetch_json(f"{base}/index.json", f"idx/{nd}.json")
    if not idx: return None, None
    names = [i["name"] for i in idx["directory"]["item"]]
    cand = [n for n in names if n.lower().endswith("_htm.xml")]
    if not cand:
        cand = [n for n in names if n.lower().endswith(".xml") and not LINKBASE.search(n)
                and n not in ("FilingSummary.xml",) and not n.lower().startswith(("financial_report", "metalink"))]
    if not cand: return None, base
    cand.sort(key=lambda n: (0 if "_htm" in n else 1, len(n)))
    return cand[0], base

def process(row):
    cik, accn = row["cik"], row["accn"]; nd = accn.replace("-", "")
    try:
        name, base = find_instance(cik, accn)
        if not name: return {"accn": accn, "status": "NO_INSTANCE"}, []
        b = fetch(f"{base}/{name}", f"inst/{nd}.xml")
        facts = parse_instance(b)
        tr = extract_triples(facts)
        for t in tr: t["accn"] = accn
        return {"accn": accn, "status": "OK", "instance": name, "n_facts": len(facts), "n_restatement_groups": len(tr)}, tr
    except Exception as ex:
        return {"accn": accn, "status": "ERROR:" + type(ex).__name__ + ":" + str(ex)[:150]}, []

uniq = links.drop_duplicates("accn").to_dict("records")
fs, trip = [], []
with cf.ThreadPoolExecutor(a.workers) as pool:
    for i, (s, t) in enumerate(pool.map(process, uniq)):
        fs.append(s); trip += t
        if i % 100 == 0: print(f"{i}/{len(uniq)} triples={len(trip)}", flush=True)
fs = pd.DataFrame(fs); trip = pd.DataFrame(trip)
links = links.merge(fs, on="accn", how="left")
links.to_csv(f"{a.out}_links.csv", index=False)
trip.to_csv(f"{a.out}_triples.csv", index=False)
print("done; filings", len(fs), fs.status.str[:12].value_counts().to_dict(), "triples", len(trip))
