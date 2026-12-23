# SEC Item 4.02 restatement dataset (2020–2025): statistics

- Item 4.02 filings (8-K + 8-K/A): **1971**; unique 8-K events: **1855**; companies: **1374**
- Linked periodic filings (amendments + next 3 originals within 400 days): **7140** (2371 amendments)
- Instance download status: {'OK': 6981, 'NO_INSTANCE': 144, 'ERROR': 15}
- Events with ≥1 filing using RestatementAxis: **1624** (87.5%); with ≥1 arithmetically reconciled triple: **1480** (79.8%)

## Events by year

|   year |   events |   spac |   with_axis |   with_reconciled |
|-------:|---------:|-------:|------------:|------------------:|
|   2020 |      108 |      0 |          67 |                60 |
|   2021 |      840 |    371 |         790 |               714 |
|   2022 |      288 |     89 |         256 |               236 |
|   2023 |      240 |     19 |         200 |               180 |
|   2024 |      240 |     15 |         202 |               192 |
|   2025 |      139 |      7 |         109 |                98 |

## Restatement records

- All records (fact groups using RestatementAxis, incl. repeats across filings): **238289**
- Deduplicated restated facts: **210045**
| tier                 |   deduplicated facts |
|:---------------------|---------------------:|
| A_reconciled         |               111457 |
| B_prior_and_restated |                45687 |
| D_incomplete         |                45038 |
| C_mismatch           |                 7863 |

- Of tier A+B facts, value actually changed (restated ≠ previously reported): **88246** (56.2%)
- Arithmetic check (prior + adjustment = restated) where all three are tagged: 93.4% match (111457/119320); exact 110475, within rounding 982

## Adjustment subtype (tier A)

| adj_subtypes                                         |   count |
|:-----------------------------------------------------|--------:|
| GENERIC_ADJUSTMENT                                   |   74894 |
| ERROR_CORRECTION                                     |   25818 |
| RECLASSIFICATION                                     |    7038 |
| ERROR_CORRECTION|RECLASSIFICATION                    |    1006 |
| ACCOUNTING_PRINCIPLE_CHANGE                          |     982 |
| ERROR_CORRECTION|GENERIC_ADJUSTMENT                  |     856 |
| GENERIC_ADJUSTMENT|RECLASSIFICATION                  |     448 |
| ASU_ADOPTION                                         |     329 |
| ERROR_CORRECTION|GENERIC_ADJUSTMENT|RECLASSIFICATION |      36 |
| ASU_ADOPTION|ERROR_CORRECTION                        |      19 |

## Lineage to original filing (companyfacts)

| lineage_status                  |   count |
|:--------------------------------|--------:|
| LINKED                          |   94817 |
| DIMENSIONAL_NOT_IN_COMPANYFACTS |   26808 |
| NO_EARLIER_REPORT               |   15423 |
| CUSTOM_CONCEPT                  |   13177 |
| EARLIER_VALUE_DIFFERS           |    5518 |
| CONCEPT_NOT_IN_COMPANYFACTS     |    1401 |

- Linkage rate on non-dimensional standard-taxonomy facts: **81.9%** (94817/115758)
- Lineage edges: **94817**, companies: 1051; restated value also present in companyfacts under restating accession: 92.7%

- Original → restated lag (days): median 326, p90 725

## Top concepts (lineage edges)

| concept                                                                                             |   count |
|:----------------------------------------------------------------------------------------------------|--------:|
| us-gaap:NetIncomeLoss                                                                               |    3302 |
| us-gaap:RetainedEarningsAccumulatedDeficit                                                          |    2846 |
| us-gaap:StockholdersEquity                                                                          |    2845 |
| us-gaap:OperatingIncomeLoss                                                                         |    2099 |
| us-gaap:Liabilities                                                                                 |    1997 |
| us-gaap:EarningsPerShareBasic                                                                       |    1943 |
| us-gaap:EarningsPerShareDiluted                                                                     |    1837 |
| us-gaap:IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest |    1791 |
| us-gaap:Assets                                                                                      |    1739 |
| us-gaap:LiabilitiesAndStockholdersEquity                                                            |    1662 |
| us-gaap:NetCashProvidedByUsedInOperatingActivities                                                  |    1547 |
| us-gaap:IncomeTaxExpenseBenefit                                                                     |    1474 |
| us-gaap:LiabilitiesCurrent                                                                          |    1335 |
| us-gaap:AdditionalPaidInCapital                                                                     |    1320 |
| us-gaap:ComprehensiveIncomeNetOfTax                                                                 |    1175 |