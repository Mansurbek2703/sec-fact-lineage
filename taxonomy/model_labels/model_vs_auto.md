# Model labels vs ANTV-R0 auto labels (priority-1, n=335)

Model labels are silver labels, not human annotation.

Overall primary-class agreement: **219/335 = 65.4%**

## Model primary distribution

| class | n | % |
|---|---|---|
| C0 | 20 | 6.0 |
| C1 | 10 | 3.0 |
| C2 | 15 | 4.5 |
| C3 | 60 | 17.9 |
| C4 | 17 | 5.1 |
| C5 | 12 | 3.6 |
| C6 | 157 | 46.9 |
| C7 | 22 | 6.6 |
| C8 | 12 | 3.6 |
| X | 10 | 3.0 |

C6 subtypes: C6a 137, C6b 16, C6_unclear 4
Irregularity=yes: 13
C7 subtypes: C7b 15, C7a 7

## Agreement by pool

| pool | n | agree % |
|---|---|---|
| A_RestatementAxis | 223 | 63.7 |
| B_companyfacts_diff | 112 | 68.8 |

## Agreement by auto rule

| auto_rule | n | agree % | most common model label |
|---|---|---|---|
| R1:member[C6:STD] | 24 | 87.5 | C6 |
| B9:no_discriminating_evidence(C5/C4/C6b/C3 candidates) | 21 | 19.0 | C4 |
| R3:generic_member+4.02_amendment+period_covered | 21 | 85.7 | C6 |
| R5:generic_member+next_report_after_4.02+period_covered | 21 | 95.2 | C6 |
| B7:same_value_concept_swap | 15 | 100.0 | C2 |
| R1:member[C5:STD]|P1:non_error_member_in_period_covered_by_4.02|P5:totals_changed_under_reclassification | 15 | 13.3 | C6 |
| R9:no_discriminating_evidence | 13 | 15.4 | C6 |
| B4:amendment_after_4.02+period_covered | 12 | 75.0 | C6 |
| B5:next_report_after_4.02+period_covered | 12 | 16.7 | C3 |
| B8:period_bounds_shift_1to7d | 12 | 83.3 | C1 |
| R4:generic+restated_naming+next_report_after_4.02 | 12 | 100.0 | C6 |
| B2:share_ratio_signature | 9 | 100.0 | C3 |
| B3:scale_or_sign_signature | 9 | 100.0 | C3 |
| B6:discontinued_concept_or_8K_recast | 9 | 77.8 | C4 |
| R0:no_value_change | 9 | 100.0 | C0 |
| R1:member[C7:STD]|P4:C7_members_often_misused | 9 | 44.4 | C7 |
| R1:member[C5:STD] | 8 | 62.5 | C5 |
| R2:scale_or_sign_signature+inside_4.02_amendment | 8 | 62.5 | C3 |
| R6:purchase_price_allocation_update(measurement_period) | 8 | 100.0 | C7 |
| B1:rounding_precision_change | 7 | 100.0 | C3 |
| R1:member[C5:STD]|P1:non_error_member_in_period_covered_by_4.02|P3:SPAC_equity_classification_is_error_correction | 7 | 100.0 | C6 |
| R1:member[C7:STD]|P1:non_error_member_in_period_covered_by_4.02 | 7 | 0.0 | C6 |
| B7:purchase_price_allocation_update(measurement_period) | 6 | 83.3 | C7 |
| R1:member[C4:CUSTOM_KW]|P1:non_error_member_in_period_covered_by_4.02 | 6 | 16.7 | C0 |
| R2:share_ratio_signature+inside_4.02_amendment | 6 | 83.3 | C3 |
| R1:member[C5:STD]|P5:totals_changed_under_reclassification | 5 | 0.0 | C3 |
| R1:member[C7:STD]|P1:non_error_member_in_period_covered_by_4.02|P3:SPAC_equity_classification_is_error_correction | 5 | 100.0 | C6 |
| R1:member[C7:STD_AXIS]|P1:non_error_member_in_period_covered_by_4.02 | 5 | 0.0 | C6 |
| R1:member[C6:STD_AXIS] | 4 | 100.0 | C6 |
| R2:scale_or_sign_signature | 4 | 75.0 | C3 |
| R2:share_ratio_signature | 4 | 75.0 | C3 |
| R1:member[C4:CUSTOM_KW] | 2 | 0.0 | C6 |
| R1:member[C4:CUSTOM_KW]+C5|P1:non_error_member_in_period_covered_by_4.02 | 2 | 0.0 | C6 |
| R1:member[C5:CUSTOM_KW] | 2 | 0.0 | C6 |
| R1:member[C5:STD_AXIS]|P1:non_error_member_in_period_covered_by_4.02|P5:totals_changed_under_reclassification | 2 | 0.0 | C0 |
| R1:member[C7:CUSTOM_KW]|P4:C7_members_often_misused | 2 | 50.0 | C8 |
| R1:member[C4:STD]|P1:non_error_member_in_period_covered_by_4.02 | 1 | 0.0 | C0 |
| R1:member[C5:STD]|P1:non_error_member_in_period_covered_by_4.02 | 1 | 0.0 | C6 |
| R1:member[C6:CUSTOM_KW] | 1 | 100.0 | C6 |
| R1:member[C6:EVENT_4.02_AMENDMENT]+C5 | 1 | 100.0 | C6 |
| R1:member[C6:EVENT_4.02_AMENDMENT]+C7 | 1 | 100.0 | C6 |
| R1:member[C6:STD]+C4 | 1 | 100.0 | C6 |
| R1:member[C6:STD]+C7 | 1 | 100.0 | C6 |
| R1:member[C6:STD_AXIS]+C7 | 1 | 0.0 | C0 |
| R1:member[C7:CUSTOM_KW]|P1:non_error_member_in_period_covered_by_4.02 | 1 | 0.0 | C6 |
| R1:member[C7:STD]+C5|P1:non_error_member_in_period_covered_by_4.02 | 1 | 0.0 | C6 |
| R1:member[C7:STD_AXIS]+C5|P1:non_error_member_in_period_covered_by_4.02 | 1 | 100.0 | C7 |
| R1:member[C7:STD_AXIS]|P4:C7_members_often_misused | 1 | 100.0 | C7 |

## Agreement by auto confidence

| auto_confidence | n | agree % |
|---|---|---|
| HIGH | 27 | 96.3 |
| MEDIUM | 111 | 83.8 |
| REVIEW | 197 | 50.8 |

## Agreement by model confidence

| model confidence | n | agree % |
|---|---|---|
| high | 201 | 79.1 |
| low | 38 | 47.4 |
| medium | 96 | 43.8 |

## Confusion matrix (rows = auto, columns = model)

| auto \ model | C0 | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 | X |
|---|---|---|---|---|---|---|---|---|---|---|
| C0 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C1 | 0 | 10 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| C2 | 0 | 0 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C3 | 0 | 0 | 0 | 41 | 0 | 0 | 6 | 0 | 0 | 0 |
| C4 | 3 | 0 | 0 | 0 | 8 | 1 | 7 | 0 | 0 | 1 |
| C5 | 2 | 0 | 0 | 3 | 0 | 7 | 19 | 2 | 0 | 0 |
| C6 | 5 | 0 | 0 | 7 | 3 | 0 | 103 | 0 | 4 | 2 |
| C7 | 0 | 0 | 0 | 3 | 1 | 1 | 12 | 20 | 2 | 2 |
| C8 | 1 | 0 | 0 | 5 | 5 | 3 | 10 | 0 | 6 | 4 |
