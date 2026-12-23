"""Step 1: from EDGAR bulk submissions.zip, list every 8-K / 8-K/A with Item 4.02
filed 2020-01-01..2025-12-31, plus all periodic filings of those companies."""
import zipfile, json, sys, csv, collections
ZIP, OUT = sys.argv[1], sys.argv[2]
PERIODIC = {"10-K","10-K/A","10-Q","10-Q/A","10-KT","10-KT/A","20-F","20-F/A","40-F","40-F/A"}
z = zipfile.ZipFile(ZIP)
names = z.namelist()
main = [n for n in names if "-submissions-" not in n]
extra = collections.defaultdict(list)
for n in names:
    if "-submissions-" in n: extra[n.split("-submissions-")[0]].append(n)
COLS = ["accessionNumber","filingDate","reportDate","form","items","primaryDocument","isXBRL","isInlineXBRL"]
def rows(block):
    k = block.get("accessionNumber", [])
    for i in range(len(k)):
        yield {c: (block.get(c) or [None]*len(k))[i] for c in COLS}
ev_rows, per_rows, comp_rows = [], [], []
for j, n in enumerate(main):
    try: d = json.loads(z.read(n))
    except ValueError: continue
    blocks = [d.get("filings", {}).get("recent", {})]
    for x in extra.get(n.replace(".json",""), []):
        try: blocks.append(json.loads(z.read(x)))
        except ValueError: pass
    allf = [r for b in blocks for r in rows(b)]
    evs = [r for r in allf if r["form"] in ("8-K","8-K/A") and "4.02" in (r["items"] or "").split(",")
           and "2020-01-01" <= r["filingDate"] <= "2025-12-31"]
    if not evs: continue
    cik = str(d.get("cik")).zfill(10)
    comp_rows.append({"cik": cik, "name": d.get("name"), "sic": d.get("sic"), "sicDescription": d.get("sicDescription"),
                      "tickers": "|".join(d.get("tickers") or []), "exchanges": "|".join([e or "" for e in d.get("exchanges") or []]),
                      "category": d.get("category"), "stateOfIncorporation": d.get("stateOfIncorporation")})
    for r in evs: ev_rows.append({"cik": cik, **r})
    for r in allf:
        if r["form"] in PERIODIC: per_rows.append({"cik": cik, **r})
    if j % 100000 == 0: print(j, len(main), len(ev_rows), flush=True)
def dump(rows_, fn):
    with open(f"{OUT}/{fn}", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_[0].keys())); w.writeheader(); w.writerows(rows_)
dump(ev_rows, "events_item402_2020_2025.csv"); dump(per_rows, "periodic_filings.csv"); dump(comp_rows, "companies.csv")
print("events", len(ev_rows), "companies", len(comp_rows), "periodic", len(per_rows))
