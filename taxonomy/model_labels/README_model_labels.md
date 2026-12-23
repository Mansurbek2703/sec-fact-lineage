# Model (silver) labels for the priority-1 gold rows — v1, 2026-12-21

**These are model labels, not human annotation.** All 335 priority-1 rows were labelled by
Claude Opus 5.5 from the filing text, 8-K Item 4.02 text and HTML "as previously reported /
adjustment / as restated" tables. Every row carries `label_source=MODEL` and
`annotator="Claude Opus 5.5 (model)"`. The paper must not describe them as human or expert gold.

## Files
- `gold/gold_set_v1_model_labels.csv`: the full gold set (557 rows) with the 335 priority-1 rows filled.
- `gold/gold_set_v1_annotate_MODEL.xlsx`: the annotation sheet with model labels and a READ_ME tab.
- `gold/gold_set_v1_annotate.xlsx`: **unchanged**, blank, for blind human annotation.
- `model_labels/model_labels_raw_v1.py`: the raw label lines (one per row, with quote and location).
- `model_labels/model_vs_auto.md`: comparison with the ANTV-R0 auto labels and confusion matrix.
- `code/build_model_labels.py`: rebuilds all of the above from the raw file.

## Results (unweighted, priority-1 only, n=335)
- Primary class: C6 157 (46.9%), C3 60 (17.9%), C7 22 (6.6%), C0 20 (6.0%), C4 17 (5.1%),
  C2 15 (4.5%), C5 12 (3.6%), C8 12 (3.6%), C1 10 (3.0%), X 10 (3.0%).
- C6: C6a 137, C6b 16, unclear 4; irregularity = yes for 13 rows. C7: C7b 15, C7a 7.
- Model confidence: high 201, medium 96, low 38.
- Agreement with ANTV-R0 auto labels: 219/335 = 65.4%.
  By auto confidence: HIGH 96.3% (n=27), MEDIUM 83.8% (n=111), REVIEW 50.8% (n=197).

## What the disagreements say about the rules
1. Non-error XBRL members (Reclassification, ChangeInAccountingPrinciple, AccountingStandardsUpdate)
   are often used for real error corrections. Auto C5 rows went to C6 in 19/33 cases, auto C7 to C6 in 12/41.
   Rule P1 (send to REVIEW) is right; the review usually resolves to C6.
2. The reverse case also happens: RestatementAdjustment members tagged on measurement-period
   adjustments (C7b), and "AsRestated" members on unchanged values (C0).
3. Many sign flips and x1000 jumps inside restatements are XBRL tagging (C3), not part of the error.
4. Reverse recapitalizations after SPAC mergers produce share-basis changes (C3) and changes of
   reporting entity (C4); rule B9 (19% agreement) and B5 (17%) need these cases added.
5. Auto C8 (unresolved, n=34) was resolved by the model in 28 cases; only 6 stay C8.

## Required before the paper uses these labels
- A human labels the 65 `double_annotate` rows blind in `gold_set_v1_annotate.xlsx`
  (better: all low and medium confidence rows, 134).
- Report human-vs-model Cohen's kappa; fix disagreements; describe the remaining model labels
  as "LLM-assisted silver labels, human-verified on a subset".
- Priority-2 rows (222) are still unlabelled.
