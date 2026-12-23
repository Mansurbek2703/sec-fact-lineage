"""Blind annotation workbook: hides auto labels and strata (anchoring bias); adds dropdowns.
usage: export_annotation_sheet.py GOLD_FULL_CSV OUT_XLSX"""
import sys
import pandas as pd
from openpyxl import Workbook
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
G = pd.read_csv(sys.argv[1], dtype=str)
SHOW = ["gold_id", "priority", "double_annotate", "company", "cik", "concept", "period", "unit", "other_dims",
        "old_value", "new_value", "adj_value", "old_form", "old_filed", "new_form", "new_filed", "xbrl_members", "signatures",
        "event_date", "link_type", "evt_keywords", "evt_excerpt", "old_filing_url", "new_filing_url", "event_8k_url",
        "gold_primary", "gold_secondary", "gold_c6_subtype", "gold_irregularity", "gold_evidence_type", "gold_evidence_quote",
        "gold_evidence_location", "gold_confidence", "annotator", "annotated_on", "notes"]
G = G.sort_values(["priority", "gold_id"])
wb = Workbook(); ws = wb.active; ws.title = "annotate"
ws.append(SHOW)
for r in G[SHOW].fillna("").itertuples(index=False): ws.append(list(r))
gold_fill = PatternFill("solid", fgColor="FFF2CC")
for i, c in enumerate(SHOW, 1):
    cell = ws.cell(1, i); cell.font = Font(bold=True)
    if c.startswith("gold_") or c in ("annotator", "annotated_on", "notes"): cell.fill = gold_fill
    ws.column_dimensions[get_column_letter(i)].width = {"concept": 45, "xbrl_members": 50, "evt_excerpt": 60, "notes": 40,
        "gold_evidence_quote": 50, "company": 28}.get(c, 14)
ws.freeze_panes = "D2"
n = len(G) + 1
def dv(col, opts):
    v = DataValidation(type="list", formula1='"' + ",".join(opts) + '"', allow_blank=True); ws.add_data_validation(v)
    L = get_column_letter(SHOW.index(col) + 1); v.add(f"{L}2:{L}{n}")
dv("gold_primary", ["C0", "C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "X"])
dv("gold_c6_subtype", ["C6a", "C6b", "C6_unclear", "NA"])
dv("gold_irregularity", ["yes", "no", "unknown", "NA"])
dv("gold_evidence_type", ["E1", "E2", "E3", "E4", "E5", "E6"])
dv("gold_confidence", ["high", "medium", "low"])
ref = wb.create_sheet("codes")
for row in [("code", "meaning"), ("C0", "no change (control)"), ("C1", "period re-specification"), ("C2", "concept/taxonomy change"),
            ("C3", "unit/scale/share-basis/representation"), ("C4", "scope/reporting entity/discontinued ops/segment"),
            ("C5", "reclassification/presentation (totals unchanged)"), ("C6", "error correction: C6a Big R (4.02), C6b little r (revision)"),
            ("C7", "accounting principle (C7a) or estimate/provisional (C7b) change"), ("C8", "unresolved: write what you checked"),
            ("X", "invalid pair: not the same fact"), ("", ""), ("E1", "standard XBRL member/axis"), ("E2", "custom member/axis name"),
            ("E3", "filing text (note, explanatory note, As Restated/Revised)"), ("E4", "8-K Item 4.02 text"),
            ("E5", "arithmetic/structural signature"), ("E6", "direct HTML statement comparison"),
            ("", "gold_secondary: other classes separated by |, e.g. C5|C2"), ("", "Full rules: taxonomy/annotation_guidelines_v1.md")]:
    ref.append(row)
ref.column_dimensions["B"].width = 70
wb.save(sys.argv[2]); print("rows", len(G))
