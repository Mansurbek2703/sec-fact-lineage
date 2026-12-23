"""Adjudication sheet for rows where human A and B disagree (model labels not shown)."""
import os, pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda w: pd.read_excel(os.path.join(BASE, "human", "done", f"human_annotate_65_annotator{w}_DONE.xlsx"),
                             sheet_name="annotate", dtype=str).fillna("").set_index("gold_id")
A, B = rd("A"), rd("B")
ids = [g for g in sorted(A.index) if A.at[g, "gold_primary"].strip() != B.at[g, "gold_primary"].strip()]
INFO = ["company", "concept", "period", "unit", "other_dims", "old_value", "new_value", "adj_value",
        "old_form", "old_filed", "new_form", "new_filed", "xbrl_members", "evt_excerpt",
        "old_filing_url", "new_filing_url", "event_8k_url"]
LAB = ["gold_primary", "gold_secondary", "gold_c6_subtype", "c7_subtype", "gold_irregularity",
       "gold_evidence_quote", "gold_evidence_location", "gold_confidence", "notes"]
FINAL = ["final_primary", "final_secondary", "final_c6_subtype", "final_c7_subtype", "final_irregularity",
         "final_evidence_type", "final_evidence_quote", "final_evidence_location", "final_confidence",
         "resolution", "reason", "adjudicated_by", "adjudicated_on"]
cols = ["gold_id"] + INFO + [f"A_{c}" for c in LAB] + [f"B_{c}" for c in LAB] + FINAL
wb = Workbook(); ws = wb.active; ws.title = "adjudicate"; ws.append(cols)
fills = {"A_": "DDEBF7", "B_": "E2EFDA", "final_": "FFF2CC", "resolution": "FFF2CC", "reason": "FFF2CC",
         "adjudicated_": "FFF2CC"}
for j, c in enumerate(cols, 1):
    cell = ws.cell(1, j); cell.font = Font(bold=True)
    for p, f in fills.items():
        if c.startswith(p): cell.fill = PatternFill("solid", fgColor=f)
for g in ids:
    ws.append([g] + [A.at[g, c] for c in INFO] + [A.at[g, c] for c in LAB] + [B.at[g, c] for c in LAB] + [""] * len(FINAL))
for j, c in enumerate(cols, 1):
    L = ws.cell(1, j).column_letter
    ws.column_dimensions[L].width = 45 if ("quote" in c or "notes" in c or c in ("evt_excerpt", "reason")) else 16
    for i in range(2, ws.max_row + 1):
        ws.cell(i, j).alignment = Alignment(wrap_text=True, vertical="top")
        v = ws.cell(i, j).value
        if c.endswith("_url") and v and str(v).startswith("http"):
            ws.cell(i, j).hyperlink = v; ws.cell(i, j).style = "Hyperlink"
ws.freeze_panes = "B2"; n = ws.max_row
def dv(col, opts):
    L = ws.cell(1, cols.index(col) + 1).column_letter
    d = DataValidation(type="list", formula1='"' + ",".join(opts) + '"', allow_blank=True)
    ws.add_data_validation(d); d.add(f"{L}2:{L}{n}")
dv("final_primary", ["C0","C1","C2","C3","C4","C5","C6","C7","C8","X"])
dv("final_c6_subtype", ["C6a","C6b","C6_unclear","NA"]); dv("final_c7_subtype", ["C7a","C7b","NA"])
dv("final_irregularity", ["yes","no","unknown","NA"]); dv("final_evidence_type", ["E1","E2","E3","E4","E5","E6"])
dv("final_confidence", ["high","medium","low"])
dv("resolution", ["A_kept","B_kept","new_label","unresolved_C8","guideline_gap"])
wb.save(os.path.join(BASE, "human", "adjudication_AB.xlsx")); print(ids)
