# Agreement on the 65 double-annotated rows

A and B are human annotators (blind). Model = Claude Opus 5.5 silver labels. Auto = ANTV-R0 rules.

## Primary class (C0–C8, X)

| pair | raw agreement | Cohen's κ | 95% CI (bootstrap) |
|---|---|---|---|
| A–B | 92.3% (60/65) | 0.895 | [0.80, 0.98] |
| A–Model | 93.8% (61/65) | 0.918 | [0.82, 0.98] |
| B–Model | 92.3% (60/65) | 0.897 | [0.79, 0.98] |
| A–Auto | 66.2% (43/65) | 0.569 | [0.41, 0.71] |
| B–Auto | 61.5% (40/65) | 0.511 | [0.35, 0.65] |
| Model–Auto | 63.1% (41/65) | 0.538 | [0.38, 0.67] |

Fleiss' κ (A, B, Model): 0.903

Where A and B agree (60 rows), the model matches them in 58 (96.7%).
Auto rules match the A=B consensus in 40 of 60 (66.7%).

## Within rows both humans call C6

- C6 subtype (C6a/C6b): agreement 29/29, κ = 1.000
- Irregularity: agreement 28/29, κ = 0.736

## Per class (A vs B)

| class | A | B | Model | both A and B |
|---|---|---|---|---|
| C0 | 5 | 6 | 7 | 5 |
| C1 | 2 | 2 | 2 | 2 |
| C2 | 3 | 3 | 3 | 3 |
| C3 | 8 | 8 | 8 | 8 |
| C4 | 5 | 6 | 5 | 5 |
| C5 | 3 | 2 | 2 | 2 |
| C6 | 31 | 31 | 28 | 29 |
| C7 | 5 | 5 | 5 | 5 |
| C8 | 3 | 2 | 5 | 1 |
| X | 0 | 0 | 0 | 0 |

## Confusion matrix (rows = A, columns = B)

| A \ B | C0 | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 |
|---|---|---|---|---|---|---|---|---|---|
| C0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C1 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C2 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| C3 | 0 | 0 | 0 | 8 | 0 | 0 | 0 | 0 | 0 |
| C4 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 0 |
| C5 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 1 |
| C6 | 1 | 0 | 0 | 0 | 1 | 0 | 29 | 0 | 0 |
| C7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 | 0 |
| C8 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 1 |

A: confidence {'high': 57, 'medium': 5, 'low': 3}, minutes total 411, mean 6.3

B: confidence {'high': 53, 'medium': 10, 'low': 2}, minutes total 474, mean 7.3

## Disagreements (7 rows; full text in human/disagreements_65.csv)

| gold_id | company | A | B | Model | Auto | type |
|---|---|---|---|---|---|---|
| G0001 | RYTHM, Inc. | C5 (high) | C8 (low) | C8 | C6 | A≠B |
| G0002 | System1, Inc. | C8 (low) | C6 (high) | C8 | C7 | A≠B |
| G0033 | Freedom Holding Corp. | C6 (high) | C4 (high) | C6 | C6 | A≠B |
| G0054 | BayCom Corp | C6 (high) | C0 (medium) | C0 | C6 | A≠B |
| G0115 | PLAYSTUDIOS, Inc. | C8 (low) | C6 (medium) | C8 | C8 | A≠B |
| G0003 | flooidCX Corp. | C6 (high) | C6 (high) | C8 | C6 | humans agree, model differs |
| G0058 | Artemis Strategic Investment C | C6 (high) | C6 (high) | C0 | C5 | humans agree, model differs |
