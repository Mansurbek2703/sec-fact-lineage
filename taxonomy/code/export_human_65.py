"""Blind Excel sheets for human annotators: the 65 double_annotate rows only.
No auto labels, strata or model labels are included."""
import os, pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = pd.read_csv(os.path.join(BASE, "gold", "gold_set_v1_full.csv"), dtype=str, keep_default_na=False)
D = G[G.double_annotate == "True"].sort_values("gold_id")
INFO = ["gold_id", "company", "cik", "concept", "period", "unit", "other_dims", "old_value", "new_value",
        "adj_value", "old_form", "old_filed", "new_form", "new_filed", "xbrl_members", "signatures",
        "event_date", "link_type", "evt_keywords", "evt_excerpt", "old_filing_url", "new_filing_url", "event_8k_url"]
FILL = ["gold_primary", "gold_secondary", "gold_c6_subtype", "c7_subtype", "gold_irregularity",
        "gold_evidence_type", "gold_evidence_quote", "gold_evidence_location", "gold_confidence",
        "minutes_spent", "annotator", "annotated_on", "notes"]
for who in ("A", "B"):
    wb = Workbook(); ws = wb.active; ws.title = "annotate"
    cols = INFO + FILL; ws.append(cols)
    yellow = PatternFill("solid", fgColor="FFF2CC")
    for j, c in enumerate(cols, 1):
        cell = ws.cell(1, j); cell.font = Font(bold=True)
        if c in FILL: cell.fill = yellow
    for r in D[INFO].itertuples(index=False):
        ws.append(list(r) + [""] * len(FILL))
    for j, c in enumerate(cols, 1):
        L = ws.cell(1, j).column_letter
        ws.column_dimensions[L].width = {"evt_excerpt": 45, "gold_evidence_quote": 50, "company": 26,
                                         "concept": 32, "notes": 35, "xbrl_members": 30}.get(c, 14)
        if c in ("old_filing_url", "new_filing_url", "event_8k_url"):
            for i in range(2, ws.max_row + 1):
                v = ws.cell(i, j).value
                if v and str(v).startswith("http"):
                    ws.cell(i, j).hyperlink = v; ws.cell(i, j).style = "Hyperlink"
    ws.freeze_panes = "B2"; ws.auto_filter.ref = ws.dimensions
    n = ws.max_row
    def dv(col, opts):
        L = ws.cell(1, cols.index(col) + 1).column_letter
        d = DataValidation(type="list", formula1='"' + ",".join(opts) + '"', allow_blank=True)
        ws.add_data_validation(d); d.add(f"{L}2:{L}{n}")
    dv("gold_primary", ["C0", "C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "X"])
    dv("gold_c6_subtype", ["C6a", "C6b", "C6_unclear", "NA"])
    dv("c7_subtype", ["C7a", "C7b", "NA"])
    dv("gold_irregularity", ["yes", "no", "unknown", "NA"])
    dv("gold_evidence_type", ["E1", "E2", "E3", "E4", "E5", "E6"])
    dv("gold_confidence", ["high", "medium", "low"])
    c = wb.create_sheet("codes"); c.append(["code", "meaning"])
    for k, v in [("C0", "no real change"), ("C1", "period re-specification"), ("C2", "concept change"),
                 ("C3", "unit/scale/share-basis/sign/rounding/tagging"), ("C4", "scope/entity/discontinued ops"),
                 ("C5", "reclassification, totals unchanged"), ("C6", "error correction"),
                 ("C6a", "Big R: 4.02, amended filing, restated"), ("C6b", "little r: revision, immaterial error"),
                 ("C7", "accounting change"), ("C7a", "new principle/ASU"), ("C7b", "estimate, measurement period"),
                 ("C8", "unresolved"), ("X", "invalid pair"), ("E1", "standard XBRL member"),
                 ("E2", "custom member"), ("E3", "filing text"), ("E4", "8-K text"), ("E5", "arithmetic"),
                 ("E6", "HTML table")]:
        c.append([k, v])
    c.column_dimensions["B"].width = 45
    wb.save(os.path.join(BASE, "human", f"human_annotate_65_annotator{who}.xlsx"))
print(len(D))
