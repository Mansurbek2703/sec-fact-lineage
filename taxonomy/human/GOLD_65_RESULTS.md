# Human-adjudicated gold (65 rows) and label accuracy

Gold = A and B consensus where they agree (60 rows), joint adjudication where they differ (5 rows).

| labeller | accuracy vs gold | Cohen's κ vs gold | macro-F1 |
|---|---|---|---|
| Human A | 95.4% (62/65) | 0.936 | 0.929 |
| Human B | 96.9% (63/65) | 0.957 | 0.929 |
| Claude model | 92.3% (60/65) | 0.897 | 0.888 |
| ANTV-R0 auto | 63.1% (41/65) | 0.528 | 0.623 |

## Gold class distribution

| class | n |
|---|---|
| C6 | 32 |
| C3 | 8 |
| C0 | 6 |
| C7 | 5 |
| C4 | 5 |
| C5 | 3 |
| C2 | 3 |
| C1 | 2 |
| C8 | 1 |

## Auto accuracy by auto confidence

| auto_confidence | n | correct |
|---|---|---|
| HIGH | 6 | 6 (100%) |
| MEDIUM | 21 | 16 (76%) |
| REVIEW | 38 | 19 (50%) |

## Model errors (5)

| gold_id | gold | model |
|---|---|---|
| G0001 | C5 | C8 |
| G0002 | C6 | C8 |
| G0003 | C6 | C8 |
| G0058 | C6 | C0 |
| G0115 | C6 | C8 |

## Auto vs gold (rows = auto, columns = gold)

| auto \ gold | C0 | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 |
|---|---|---|---|---|---|---|---|---|---|
| C0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C1 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C2 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| C3 | 0 | 0 | 0 | 8 | 0 | 0 | 1 | 0 | 0 |
| C4 | 1 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 0 |
| C5 | 0 | 0 | 0 | 0 | 0 | 1 | 5 | 1 | 0 |
| C6 | 3 | 0 | 0 | 0 | 1 | 1 | 18 | 0 | 0 |
| C7 | 0 | 0 | 0 | 0 | 0 | 0 | 4 | 4 | 0 |
| C8 | 0 | 0 | 0 | 0 | 2 | 1 | 3 | 0 | 1 |
