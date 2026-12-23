"""Merge model (Claude) labels for priority-1 gold rows into the gold set.

These are MODEL labels (silver), not human annotation. Every filled row carries
label_source=MODEL and annotator="Claude Opus 5.5 (model)". The blank human
sheet gold/gold_set_v1_annotate.xlsx is left untouched.
"""
import collections, os, sys
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(BASE, "model_labels", "model_labels_raw_v1.py")
GOLD = os.path.join(BASE, "gold", "gold_set_v1_full.csv")
OUT_CSV = os.path.join(BASE, "gold", "gold_set_v1_model_labels.csv")
OUT_XLSX = os.path.join(BASE, "gold", "gold_set_v1_annotate_MODEL.xlsx")
OUT_CMP = os.path.join(BASE, "model_labels", "model_vs_auto.md")
ANNOTATOR = "Claude Opus 5.5 (model)"
DATE = "2026-12-21"

ns = {}
exec(open(RAW).read(), ns)
rows = [l.split("|", 8) for l in ns["L"].strip().split("\n") if l.strip()]
lab = {}
for gid, prim, sec, sub, irr, ev, conf, loc, quote in rows:
    assert gid not in lab, gid
    c7 = sub if sub in ("C7a", "C7b") else ""
    lab[gid] = dict(
        gold_primary=prim,
        gold_secondary="" if sec == "NA" else sec,
        gold_c6_subtype=sub if prim == "C6" else "NA",
        gold_irregularity=irr if prim == "C6" else "NA",
        gold_evidence_type=ev, gold_confidence=conf,
        gold_evidence_location=loc, gold_evidence_quote=quote.strip(),
        model_c7_subtype=c7 if prim == "C7" else "",
    )

G = pd.read_csv(GOLD, dtype=str, keep_default_na=False)
G["label_source"] = ""
G["model_c7_subtype"] = ""
p1 = G["priority"] == "1"
assert set(G.loc[p1, "gold_id"]) == set(lab), "label set != priority-1 set"
for i in G.index[p1]:
    for k, v in lab[G.at[i, "gold_id"]].items():
        G.at[i, k] = v
    G.at[i, "annotator"] = ANNOTATOR
    G.at[i, "annotated_on"] = DATE
    G.at[i, "label_source"] = "MODEL"
    G.at[i, "notes"] = "MODEL label (silver); requires human verification before use as gold."
G.to_csv(OUT_CSV, index=False)

# ---- Excel: same layout as the human sheet + label_source, model labels filled
SHOW = ["gold_id", "label_source", "priority", "double_annotate", "company", "cik", "concept", "period", "unit",
        "other_dims", "old_value", "new_value", "adj_value", "old_form", "old_filed", "new_form", "new_filed",
        "xbrl_members", "signatures", "event_date", "link_type", "evt_keywords", "evt_excerpt", "old_filing_url",
        "new_filing_url", "event_8k_url", "gold_primary", "gold_secondary", "gold_c6_subtype", "model_c7_subtype",
        "gold_irregularity", "gold_evidence_type", "gold_evidence_quote", "gold_evidence_location",
        "gold_confidence", "annotator", "annotated_on", "notes"]
S = G.sort_values(["priority", "gold_id"])[SHOW]
wb = Workbook(); ws = wb.active; ws.title = "annotate_MODEL"
ws.append(SHOW)
gold_fill = PatternFill("solid", fgColor="FFF2CC"); model_fill = PatternFill("solid", fgColor="FCE4D6")
for j, c in enumerate(SHOW, 1):
    cell = ws.cell(1, j); cell.font = Font(bold=True)
    if c.startswith("gold_") or c in ("annotator", "annotated_on", "notes", "model_c7_subtype"):
        cell.fill = gold_fill
    if c == "label_source":
        cell.fill = model_fill
for r in S.itertuples(index=False):
    ws.append(list(r))
for j, c in enumerate(SHOW, 1):
    ws.column_dimensions[ws.cell(1, j).column_letter].width = {"evt_excerpt": 40, "gold_evidence_quote": 60,
                                                                 "company": 28, "notes": 40}.get(c, 14)
for i in range(2, ws.max_row + 1):
    if ws.cell(i, 2).value == "MODEL":
        ws.cell(i, 2).fill = model_fill
ws.freeze_panes = "B2"
n = ws.max_row
def dv(col, opts):
    j = SHOW.index(col) + 1; L = ws.cell(1, j).column_letter
    d = DataValidation(type="list", formula1='"' + ",".join(opts) + '"', allow_blank=True)
    ws.add_data_validation(d); d.add(f"{L}2:{L}{n}")
dv("gold_primary", ["C0", "C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "X"])
dv("gold_c6_subtype", ["C6a", "C6b", "C6_unclear", "NA"])
dv("model_c7_subtype", ["C7a", "C7b", ""])
dv("gold_irregularity", ["yes", "no", "unknown", "NA"])
dv("gold_evidence_type", ["E1", "E2", "E3", "E4", "E5", "E6"])
dv("gold_confidence", ["high", "medium", "low"])
rd = wb.create_sheet("READ_ME")
for line in [
    "MODEL LABELS — NOT HUMAN ANNOTATION",
    f"The 335 priority-1 rows were labelled by {ANNOTATOR} on {DATE} from filing text, 8-K text and HTML tables.",
    "label_source=MODEL marks every such row. Priority-2 rows are left blank.",
    "Do not report these as human/expert gold labels. Use as silver labels or as a pre-fill that a human verifies.",
    "Minimum before use in the paper: a human labels the double_annotate rows blind (use gold_set_v1_annotate.xlsx),",
    "then report human-vs-model agreement (Cohen's kappa) and correct disagreements.",
    "model_c7_subtype: C7a principle/ASU change, C7b estimate/measurement-period change.",
    "Full rules: taxonomy/annotation_guidelines_v1.md",
]:
    rd.append([line])
rd.column_dimensions["A"].width = 120; rd["A1"].font = Font(bold=True, color="C00000")
wb.save(OUT_XLSX)

# ---- comparison with ANTV-R0 auto labels
P = G[p1].copy()
P["auto"] = P["auto_primary"].replace("", "none")
P["agree"] = P["auto"] == P["gold_primary"]
classes = ["C0", "C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "X"]
autos = sorted(P["auto"].unique())
cm = pd.crosstab(P["auto"], P["gold_primary"]).reindex(index=autos, columns=classes, fill_value=0)
out = ["# Model labels vs ANTV-R0 auto labels (priority-1, n=%d)" % len(P), "",
       "Model labels are silver labels, not human annotation.", "",
       "Overall primary-class agreement: **%d/%d = %.1f%%**" % (P.agree.sum(), len(P), 100 * P.agree.mean()), "",
       "## Model primary distribution", "", "| class | n | % |", "|---|---|---|"]
vc = P["gold_primary"].value_counts()
for c in classes:
    out.append(f"| {c} | {vc.get(c,0)} | {100*vc.get(c,0)/len(P):.1f} |")
sub = P[P.gold_primary == "C6"]["gold_c6_subtype"].value_counts()
out += ["", "C6 subtypes: " + ", ".join(f"{k} {v}" for k, v in sub.items()),
        "Irregularity=yes: %d" % (P.gold_irregularity == "yes").sum(),
        "C7 subtypes: " + ", ".join(f"{k} {v}" for k, v in P[P.gold_primary == "C7"]["model_c7_subtype"].value_counts().items()),
        "", "## Agreement by pool", "", "| pool | n | agree % |", "|---|---|---|"]
for k, g in P.groupby("pool"):
    out.append(f"| {k} | {len(g)} | {100*g.agree.mean():.1f} |")
out += ["", "## Agreement by auto rule", "", "| auto_rule | n | agree % | most common model label |", "|---|---|---|---|"]
for k, g in sorted(P.groupby("auto_rule"), key=lambda x: -len(x[1])):
    out.append(f"| {k or '(none)'} | {len(g)} | {100*g.agree.mean():.1f} | {g.gold_primary.value_counts().idxmax()} |")
out += ["", "## Agreement by auto confidence", "", "| auto_confidence | n | agree % |", "|---|---|---|"]
for k, g in P.groupby("auto_confidence"):
    out.append(f"| {k or '(none)'} | {len(g)} | {100*g.agree.mean():.1f} |")
out += ["", "## Agreement by model confidence", "", "| model confidence | n | agree % |", "|---|---|---|"]
for k, g in P.groupby("gold_confidence"):
    out.append(f"| {k} | {len(g)} | {100*g.agree.mean():.1f} |")
out += ["", "## Confusion matrix (rows = auto, columns = model)", "",
        "| auto \\ model | " + " | ".join(classes) + " |", "|---" * (len(classes) + 1) + "|"]
for a in autos:
    out.append(f"| {a} | " + " | ".join(str(cm.at[a, c]) for c in classes) + " |")
open(OUT_CMP, "w").write("\n".join(out) + "\n")
print("\n".join(out))
