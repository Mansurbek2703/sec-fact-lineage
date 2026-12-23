# gold_id|primary|secondary|c6sub|irreg|evtype|confidence|location|quote/notes
L = """
G0249|C6|C4|C6a|no|E3|medium|10-K 2019 Note 2 Restatement|Restated because JVs previously consolidated should be presented under equity method; consolidation-scope error.
G0022|C3|C6|NA|NA|E3|high|10-K/A equity statement|"Retrospective Effects of 2:1 Stock Split Declared on December 20, 2021"
G0259|C4|C6|C6a|no|E3|medium|10-K 2024 MD&A cash flows|Old value is pre-merger registrant (Scott's Liquid Gold); new 2023 value is accounting acquirer Horizon Kinetics "As Restated" after reverse merger.
G0112|C2|NA|NA|NA|E6|high|10-Q Q2 FY22 debt note|Carrying value $172,180 same amount, tagged LongTermDebt instead of DebtInstrumentCarryingAmount.
G0162|C2|NA|NA|NA|E5|medium|10-K FY21 equity statement|Same value -354 re-tagged with a different element; no restatement language.
G0305|C2|NA|NA|NA|E6|high|10-Q Q3 FY20 cash flow non-cash|"Transfer of inventory to property and equipment $253 $393" same amount, new element.
G0123|C3|NA|NA|NA|E6|medium|10-Q Q1 FY21 cash flow|Prepaid expenses shown as 86,567 in both; only XBRL sign of IncreaseDecreaseInPrepaidExpense flipped.
G0236|C6|NA|C6a|no|E3|high|10-Q/A Q2 2023 Restatement|Inter-company transactions between CCB and CCHL error; "should no longer be relied upon"; Total Assets 4,399,563 -> 4,391,206.
G0127|C7|NA|C7a|NA|E6|high|10-Q Q2 2023 LDTI transition table|"Previously Reported / Adoption of New Accounting Standard / As Adjusted": Benefits 4,250 (226) 4,024.
G0091|C6|NA|C6a|no|E3|high|10-K/A 2021 Note 3|"error in our accounting related to our application of ASC 805 for the acquisition of IRX".
G0070|C3|NA|NA|NA|E6|high|10-Q Q2 2023 income statement|Weighted shares 2,940 (thousands) vs 58,805 = 1:20 reverse split retroactively applied.
G0247|C3|NA|NA|NA|E3|high|10-Q Q3 2026 Note 1|"effected a reverse stock split of its common stock at a ratio of 1-for-25"; EPS -2.23 -> -56.21.
G0133|C6|C5|C6b|no|E3|high|10-K 2020 Revision to Prior Period|"identified an error in the presentation of certain cash flow activity... Prior period amounts have been revised".
G0185|C6|NA|C6a|no|E3|high|10-K 2023 Note 2 Restatement|Restatement table: (LOSS) 10,091,242 -> 9,406,696 incl. litigation financing adjustment.
G0097|C6|NA|C6a|no|E3|high|10-Q/A Q1 2022 Note 1A|"RESTATEMENT OF PREVIOUSLY ISSUED FINANCIAL STATEMENTS".
"""
L += """
G0067|C8|C6|NA|NA|E5|low|10-K 2023 cover/EPS|Diluted weighted shares 5,332,660 -> 5,331,973 (-687); no revision or split language found for FY2022.
G0179|C6|C7|C6a|yes|E3|medium|10-K 2020 Note 2 Restatement|ASC 606 cumulative-effect amount at 2018-01-01 restated "to correct misstatements associated with project forecasts"; SEC/audit committee investigation (HLM irregularity).
G0006|C6|NA|C6a|unknown|E6|high|10-K 2022 restatement table|"As Previously Reported 0.57, (0.28), As Restated 0.29" before discontinued-ops recast; fact is the restated (pre-recast) value.
G0299|C6|NA|C6a|unknown|E6|high|10-K 2022 restatement table|"Construction $474,935 $1,893 $476,828" (As Restated, before recast).
G0101|C6|NA|C6a|no|E3|high|10-Q/A Q3 2021|Restated for accounting of MPower asset acquisition; EPS 0.01 -> (0.01) is a restated value, not a sign-tag error.
G0068|C6|NA|C6_unclear|no|E3|low|10-Q Q2 FY24|Adjustment-only fact (-600,000) in ScenarioForecast context; errors in R&D accrual estimates of third-party work; period after the 8-K, role unclear.
G0215|C0|NA|NA|NA|E6|high|10-K/A 2022 cash flow|Purchases of marketable securities (1,338) unchanged; adjustment 0.
G0243|C6|NA|C6a|no|E6|high|10-Q/A Q2 2023 Note 2|"Advances to suppliers, current portion 1,895 2,750 a 4,645".
G0180|C7|NA|C7b|NA|E6|high|10-Q Q2 FY26 ZT Systems PPA|"As Originally Reported / Measurement Period Adjustments / As Adjusted: Deferred income tax assets 206 (45) 161" (C7b).
G0149|C7|NA|C7b|NA|E3|medium|10-Q Q3 FY26 PPA|Further measurement-period adjustment of ZT Systems purchase price allocation 161 -> 163 (C7b).
G0057|C6|NA|C6a|yes|E3|medium|10-K/A FY22 Note 2|Restatement of 2022/2021/2020 for long-term fixed price contract errors in a division; audit committee investigation (HLM irregularity).
G0203|C6|NA|C6a|yes|E6|high|10-K/A FY22 quarterly restatement|"Net income $47,037 $(16,959) $(2,210) $27,868".
G0374|C6|NA|C6a|yes|E6|high|10-K/A FY22 balance sheet restatement|"Stockholders' equity 1,881,217 (28,453) — 1,852,764"; member InvestigationAdjustments.
G0188|C0|C5|NA|NA|E6|medium|10-K 2023 balance sheet|Series C preferred 13,200 unchanged in value; restatement moved it to mezzanine equity (location change only).
G0027|C6|C4|C6a|no|E3|high|10-K 2021 Explanatory Note|"improper consolidation of two Fund investments"; Property operating 12,890 (254) 12,636.
G0082|C6|C4|C6a|no|E6|high|10-K 2021 restatement table|"Distributions in excess of accumulated earnings (167,046) (275) (167,321)".
G0194|C6|C4|C6a|no|E3|medium|10-K 2021 equity statement As Restated|NCI distributions 10,527 -> 10,127 from Fund deconsolidation error correction.
"""
L += """
G0008|C0|NA|NA|NA|E1|medium|10-Q Q2 FY23|Adjustment-only fact with value 0 (no change to this fact).
G0092|C0|NA|NA|NA|E1|medium|10-Q Q2 FY23|Adjustment-only fact with value 0 (no change to this fact).
G0033|C6|NA|C6_unclear|no|E4|low|10-Q Q3 FY23; 8-K 2023-02-10|Adjustment -365,000 to impairment provision of insurance acquisitions within Freedom's 4.02 restatement; specific cause not located.
G0093|C7|NA|C7a|NA|E6|medium|10-Q Q1 FY24 allowance roll-forward|"Adjustment to allowance for adoption of ASU 2016-13" (C7a); not related to the 4.02 error.
G0279|C3|C6|NA|NA|E5|high|10-K 2024 restatement table (thousands)|Restated amount tagged -142 instead of -142,000: XBRL scale error in a restatement table.
G0134|C0|C4|NA|NA|E1|medium|10-K FY23|Discontinued-operations adjustment of 0 for this fact.
G0160|C6|NA|C6a|no|E6|high|10-K FY23 quarterly restatement|"Gross profit 12,866 (791) 12,075" before discontinued-ops recast.
G0219|C4|C6|NA|NA|E1|medium|10-K FY23|Fact is the discontinued-operations adjustment (12,000) to construction-in-progress.
G0105|C6|NA|C6a|unknown|E3|medium|10-K FY22 Explanatory Note|"restate certain of its previously issued financial statements for misstatements identified"; lease liability 63.2M -> 59.9M.
G0170|C6|NA|C6a|unknown|E3|medium|10-K FY22 restatement note|Error-correction adjustment (-1.2M) to 2020 operating cash flow.
G0209|C6|NA|C6a|unknown|E3|medium|10-K FY22 restatement note|Error-correction adjustment (+0.3M) to Q3 2021 SG&A.
G0055|C6|NA|C6a|yes|E4|medium|10-K/A FY23; 8-K 2025-02-25|Restatement following special committee investigation; adjustment -29,285 to net income to common.
G0352|C6|NA|C6a|no|E3|high|10-Q/A Q3 2023 Note 3|"RESTATEMENT OF PREVIOUSLY ISSUED CONSOLIDATED FINANCIAL STATEMENTS... Errors were discovered".
G0257|C3|NA|NA|NA|E6|medium|10-Q/A Q2 FY24 restatement table|HTML shows "Cash and cash equivalents $53,471 $ — $53,471"; XBRL value 53,500,000 is a tagging error.
G0213|C4|NA|NA|NA|E6|high|10-Q Q2 FY21 income statement|"NET INCOME FROM DISCONTINUED OPERATIONS (Note 21) ... 5,655"; prior-period recast for a later disposal.
G0438|C3|NA|NA|NA|E6|high|10-K FY21 EPS note (thousands)|Diluted shares 55,981 (thousands) tagged 55,981 earlier vs 55,981,000 later: scale fix.
G0271|C6|C5|C6b|no|E3|medium|10-Q Q3 FY26 Note 1|"Revision of Previously Issued Financial Statements"; prior amounts marked (A) revised to correct errors; SG&A 97,213 -> 91,685.
G0072|C6|C5|C6_unclear|no|E6|medium|10-K 2022 Note 2 restatement table|"Accumulated deficit (804,912) — (2,189) (807,101)"; equity changes, so not a pure reclassification; MGM interest valuation error.
"""
L += """
G0242|C5|C6|NA|NA|E6|low|10-K 2022 restatement table|"Other current liabilities 25,022 — (1,847) 23,175" while Accounts payable +2,128 in same column: mostly a reclassification, column also contains other corrections.
G0026|C7|NA|C7b|NA|E3|high|10-K 2024 Dril-Quip PPA|"We have adjusted our deferred tax asset as a result of measurement period adjustments" (C7b); RestatementAdjustment member is misused.
G0385|C7|NA|C7b|NA|E3|high|10-K 2024 Dril-Quip PPA|"Deferred tax asset, net 124,634 (6,847) 117,787" under Measurement Period Adjustments (C7b).
G0025|C6|C5|C6a|no|E6|medium|10-K 2024 restatement table|"Accumulated deficit (248,491) 5,528 (a)(b) (242,963)"; equity changes, so not a pure reclassification despite reclass member.
G0336|C6|NA|C6a|yes|E3|medium|10-K FY25 restatement|Restatement includes corrections from the Investigation (digital cost of sales) and ASC 842 errors; value change 1,545 -> 1,541.
G0125|C6|NA|C6a|unknown|E6|high|10-K/A 2022 restatement table|"Retained earnings $169,292 $(6,333) $162,959".
G0074|C6|C5|C6a|no|E6|medium|10-K FY24 Note 15|"Total liabilities 30,286,000 400,000 30,686,000"; reclass member but total liabilities change within the inventory restatement.
G0230|C0|NA|NA|NA|E6|high|10-K FY24 balance sheet|Line of credit 9,912,000 unchanged.
G0254|C6|C5|C6a|no|E3|medium|10-K FY24 Note 15|Inventory write-down 24,000 -> 110,000 within inventory-related restatement (reclass member used).
G0297|C6|NA|C6a|no|E6|high|10-K 2023 restatement table|"Net loss attributable to common shareholders $(3,095) $(796) (d) $(3,891)".
G0353|C6|NA|C6a|no|E6|high|10-K 2023 quarterly restatement|Basic EPS 0.01 restated to (0.01); a restated value, not a sign-tag error.
G0071|C6|NA|C6a|yes|E6|high|10-K 2021 restatement; 8-K "accounting irregularities"|"Write down of inventory 3,618 654 a 4,272".
G0131|C6|NA|C6a|yes|E4|medium|10-K 2021 restatement|Adjustment -1.7M to 2019 discontinued-operations income within the irregularities restatement.
G0096|C6|NA|C6a|unknown|E6|high|10-K 2019 restatement table|"Additional paid-in capital $17,437,013 $76,940 $17,513,953"; revenue recognition positions.
G0362|C4|NA|NA|NA|E6|medium|10-Q Q1 2026 income statement|Prior-year discontinued-operations EPS recast (0.01) -> (0.02) after further operations classified as discontinued.
G0087|C4|NA|NA|NA|E6|medium|10-Q Q2 2026 income statement|Loss from continuing operations 2025 recast to (302,690) after discontinued-operations classification.
G0039|C5|C6|NA|NA|E6|low|10-K 2024 restated cash flow|Stock issuance costs (758) no longer shown separately in restated 2020 cash flow; likely combined with credit facility line.
G0110|C7|NA|C7b|NA|E6|high|10-K 2019 goodwill roll-forward|"Changes due to measurement period adjustments related to prior year acquisitions" (C7b); 95,444 -> 95,649.
"""
L += """
G0252|C7|NA|C7b|NA|E6|medium|10-K 2019 goodwill roll-forward|"Total increases due to measurement period adjustments: 31,960" (C7b); prior filing showed 32,165.
G0086|C2|NA|NA|NA|E6|high|10-Q Q3 2026 comprehensive loss|"Translation adjustment ... 3,271" same amount, tagged with parent-portion element.
G0177|C6|NA|C6a|unknown|E3|medium|10-K/A 2022 tax note|Restated 10-K/A; "Change in valuation allowance ... 15,260" vs 15,296 originally.
G0050|C2|NA|NA|NA|E6|high|10-Q Q3 2023 balance sheet|"Accrued payroll ... 31,249" same amount, new element EmployeeRelatedLiabilitiesCurrent.
G0367|C3|NA|NA|NA|E6|low|10-Q Q1 2024 cash flow|HTML shows 2023 financing cash flow 258,940, XBRL value 0: tagging error in the new filing.
G0137|C3|NA|NA|NA|E6|medium|10-Q Q2 2024 income statement|"Foreign exchange loss (gain) ... 3,603" is a loss; sign of the gain/loss element corrected.
G0151|X|NA|NA|NA|E5|medium|10-Q Q1 2024 SBC assumptions|Different grant-date context windows (01-23 vs 01-26) with different assumptions: different facts, not a change.
G0210|C3|NA|NA|NA|E6|high|10-K 2025 income statement|Diluted shares 4,461,732 vs 89,236,237 = 1:20 reverse split retroactively applied.
G0307|C3|NA|NA|NA|E5|high|10-K 2025|Shares converted 460,000 -> 23,000 = 1:20 reverse split.
G0261|C6|NA|C6a|no|E6|high|10-K 2022 Note 23 restatement|"Basic and diluted net income (loss) per share ... $(2.64) $0.03 $(2.61)".
G0304|C8|NA|NA|NA|E6|low|10-Q Q2 2025 equity statement|Share-based payment for H1 2024 shown 187,000 vs 2,574,236 originally; no explanation found (possibly line split).
G0269|C8|C5|NA|NA|E3|low|10-Q Q3 2025|Operating lease expense 9M 2024 397,262 -> 199,187; only generic "reclassified to conform" language found.
G0263|C2|NA|NA|NA|E6|high|10-Q Q3 2022 cash flow|"Borrowings on securitization facility, net ... 398,000" same amount, new element.
G0078|C3|NA|NA|NA|E6|high|10-Q Q2 FY21 equity statement (thousands)|Stock-based compensation 1,015 (thousands) vs 1,014,972: precision change.
G0019|C3|C6|NA|NA|E6|medium|10-Q/A Q1 FY24 income statement|"Total operating expenses (66,747)": magnitude unchanged, element sign corrected in amendment.
G0229|C6|NA|C6a|no|E6|high|10-Q/A Q3 2021 Note 1|KKC revenue recognition errors; "Net loss (11,880) (5,630) (17,510)".
G0107|C6|NA|C6a|no|E3|high|10-K 2023 Explanatory Note|Lease accounting errors (embedded leases at CMOs); adjustment +36,605 to 2022 operating loss.
G0158|C0|NA|NA|NA|E1|medium|10-K 2023|Error-correction adjustment of 0 for this fact.
"""
L += """
G0272|C5|NA|NA|NA|E6|medium|10-K 2025 income statement|"Provision for credit losses, total ... 18,330" for 2023 unchanged; the element is now used for the loan-only component (8,465): disaggregated presentation.
G0048|C3|NA|NA|NA|E6|medium|10-Q Q2 FY20 cash flow|"(Increase) decrease in prepaid expenses ... 4,750": magnitude unchanged, element sign corrected.
G0004|C2|NA|NA|NA|E6|high|10-Q Q2 FY23 equity note|"net proceeds of $27,462" same amount, element ProceedsFromIssuanceOrSaleOfEquity.
G0119|C6|NA|C6a|no|E6|high|10-Q/A Q3 2024 Note 5|Viking equity-interest valuation error; "Comprehensive loss attributable to Camber $(34,268,368) $(18,549) $(34,286,917)".
G0324|C6|NA|C6a|no|E6|high|10-Q Q1 FY23 restatement table|Timing of CEO/COO stock-based compensation error; "Retained earnings $884,851 $(17,357) $867,494".
G0207|C3|NA|NA|NA|E5|high|10-K 2022 capital table|Ratio tagged 8 (percent) earlier, 0.08 (decimal) later: representation/scale change.
G0007|C6|NA|C6a|no|E3|high|10-K 2023 restatement|Error correction member; loss from MRHL should have been allocated to noncontrolling interest.
G0118|C6|NA|C6a|no|E6|high|10-K 2021 quarterly restatement|Share-based compensation error for former employees; operating income adjustment (15,296,791).
G0184|C6|NA|C6a|no|E6|high|10-Q Q2 FY25 restatement table|"Additional paid-in capital $41,171,311 $390,275 $41,561,586"; re-audit after prior auditor suspension.
G0037|C6|NA|C6a|no|E3|medium|10-Q Q2 FY25 restatement|Preferred shares issued under patent agreement restated 10,000,000 -> 5,000,000; asset "did not meet the criteria for capitalization". Not a split.
G0157|C0|NA|NA|NA|E1|medium|10-K/A 2024|Error-correction adjustment of 0 for this fact.
G0195|C6|NA|C6a|yes|E3|medium|10-Q Q3 2025 Note A|Previously reported Q2 2025 management fee 19.0M restated after the Lugano Investigation (forensic accounting, collusion); restated value not tagged.
G0228|C6|NA|C6a|yes|E3|medium|10-Q Q3 2025 Note A|Same as G0195 (duplicate context of the same fact).
G0329|C3|C6|NA|NA|E6|medium|10-K/A 2020 equity statement|"Conversion of preferred stock to common stock (550)": magnitude unchanged, element sign changed in the restated report.
G0020|C2|NA|NA|NA|E6|high|10-Q/A balance sheet|"Prepaid expense and other current assets ... 3,747,648" same amount, broader element.
G0167|C6|NA|C6a|no|E6|high|10-K/A 2023 parent-only restatement|Card product misclassification (since mid-2007); "Investment in bank subsidiary $11,685 $(406) $11,279".
G0030|C8|NA|NA|NA|E1|low|10-Q Q2 2023|No old or new value is tagged for this fact; nothing to compare.
G0141|C1|NA|NA|NA|E6|high|10-K 2020 note|Same payment $1,664,083 "during July 2019"; context start date changed 07-02 -> 07-05.
"""
L += """
G0044|C4|NA|NA|NA|E6|medium|10-K 2023 income statement|2022 "Total other (expense) income ... 1,843,657" after businesses moved to discontinued operations (old 3,835,484).
G0095|C6|NA|C6_unclear|no|E3|low|10-Q/A Q2 2024|Discontinued-ops EPS 0.03 -> 0.04 in an amended 10-Q; amendment reason for this line not located.
G0103|C4|NA|NA|NA|E6|low|10-Q Q3 2025 income statement|New value 4,682,821 equals 9M 2024 net income from discontinued operations after recast; element use changed.
G0053|C6|NA|C6a|no|E6|high|10-K/A 2022 comparison table|Original 10-K was not the auditor-approved version; "Cost of revenue 2,085,171 2,082,968".
G0173|X|NA|NA|NA|E6|medium|10-Q Q2 FY20 tax note|Value 1,024,000 belongs to June 30, 2019 but is tagged with a 2018-06-30 context: different facts, context-date error.
G0120|C3|NA|NA|NA|E6|medium|10-Q Q1 FY21 intangibles note|"Less: Accumulated amortization (163,611)": magnitude unchanged, element sign changed.
G0117|C6|NA|C6a|no|E6|high|10-K 2022 quarterly restatement|"Net loss (17,791) 232 (17,559)".
G0035|C6|NA|C6a|no|E6|high|10-K 2023 Note 2|Revenue recognition errors; "Gross profit $4,607 $(1,781) $2,826". Reclassification member is misused.
G0040|C6|NA|C6a|no|E6|high|10-K 2023 Note 4|"Total current liabilities $17,614 $(88) $17,526" (deferred revenue error).
G0081|C3|NA|NA|NA|E6|medium|10-Q Q3 FY21 cash flow|"Prepaid expenses ... (21,101)": magnitude unchanged, element sign changed.
G0064|C3|NA|NA|NA|E6|medium|10-K 2019 quarterly data|"Provision for income taxes $(3,104)": magnitude unchanged, sign of IncomeTaxExpenseBenefit flipped (and later reverted).
G0150|C1|NA|NA|NA|E6|high|10-K 2019 quarterly data|Weighted shares 26,278,352 unchanged; context start date 04-01 -> 04-02.
G0292|C3|C1|NA|NA|E6|medium|10-K 2019 quarterly data|"Provision for income taxes $(9,289)": sign flip plus context start date shift 04-01 -> 04-02.
G0031|C4|NA|NA|NA|E3|low|10-K 2024|"Certain prior-year amounts have also been reclassified ... as a result of held for sale and discontinued operations"; rate -0.4% -> -0.3%.
G0051|C4|NA|NA|NA|E3|medium|10-Q Q3 2025|"reclassified to conform ... as a result of discontinued operations"; allowance 7,122 -> 3,462.
G0121|C6|NA|C6a|no|E6|high|10-K 2024 regulatory capital|"December 31, 2023 (restated) ... $735,539"; loan origination program errors.
G0370|C6|NA|C6a|no|E6|high|10-K 2024 restatement table|"Taxable $177,247 $7,694 $184,941".
G0360|C3|C6|NA|NA|E6|high|10-K/A 2024|"As Previously Reported / Impact of 2024 Reverse Stock Splits / As Revised: Common Stock - Shares 592,791,712 (588,839,768) 3,951,944".
"""
L += """
G0290|C3|C6|NA|NA|E6|high|10-Q/A|Warrants 718,000 -> 71,800 = 1:10 reverse split retroactive.
G0104|C3|NA|NA|NA|E5|medium|10-K|19,310,800 -> 19,310,000 rounding to thousands.
G0402|C3|NA|NA|NA|E5|high|10-K|Rounding/scale representation change.
G0099|C2|NA|NA|NA|E5|high|XBRL|Same value moved to different concept.
G0223|C2|NA|NA|NA|E5|high|XBRL|Concept change, value unchanged.
G0255|C2|NA|NA|NA|E5|high|XBRL|Concept change, value unchanged.
G0240|C6|C4|C6a|no|E3|high|10-K/A|Reverse acquisition accounting restated; EPS -0.012 -> -0.049.
G0015|C3|C6|NA|NA|E6|low|10-K restatement|Sign flip -150 -> 150 within inventory capitalization restatement ("not caused by misconduct"); HTML "Other operating activity (150)" suggests sign tag.
G0250|C6|NA|C6a|no|E5|high|10-K/A warrant restatement|Diluted shares 3,638,383 + 5,818,645 = 9,457,028.
G0181|C6|C7|C6a|no|E3|high|10-K/A|AccountingPolicyAdjustments member but text describes error correction.
G0114|C6|NA|C6a|no|E6|high|10-K/A|Impairment of digital assets 17,647 -> 23,317 restated.
G0165|C7|C6|C7a|NA|E3|high|10-K/A|ASU 2023-08 adoption removed 11,885 impairment.
G0012|C1|NA|NA|NA|E5|high|XBRL|Same value 2,262,774; context start date shifted.
G0291|C3|NA|NA|NA|E3|high|10-K|1-for-20 reverse split retroactive.
G0145|C3|NA|NA|NA|E5|high|10-K|Split/share-basis representation change.
G0333|C2|NA|NA|NA|E5|high|XBRL|Concept change, value unchanged.
G0021|C7|NA|C7b|NA|E3|medium|10-K|Measurement-period consideration 82,927 -> 82,877.
G0032|C4|C6|NA|NA|E6|medium|10-Q|Discontinued ops liabilities 1,174,000 -> 580,000.
"""
L += """
G0038|C3|C6|NA|NA|E3|high|10-Q/A|"retroactively adjusted to give effect to a 1-for-28 reverse stock split"; 473,639,756/28 = 16,915,706.
G0126|C6|C5|C6a|no|E4|low|10-K 2022|8-K 4.02 cites accounting policy changes and material errors; only adjustment 3,459,282 tagged with Reclassification member.
G0274|C6|NA|C6a|no|E6|high|10-K 2025 restatement table|"Total current liabilities 33,060 334 33,394"; Sheaf project errors.
G0085|C3|NA|NA|NA|E5|medium|10-Q|Old fact tagged net loss (2,860,193); new 2,674,639 = 2,860,193-185,554 continuing ops, positive sign: XBRL tagging/sign fix.
G0221|X|NA|NA|NA|E3|medium|10-Q|"increment to the debt discount was $904,637 ... added to the previously mentioned $2,363,986": two different facts paired.
G0009|C6|NA|C6a|no|E6|high|10-K/A restatement note|"Operating expenses 234,482 18,410 252,622 Net Loss (200,272) ... (218,412)".
G0046|C7|C6|C7b|NA|E5|medium|10-Q MJBiz|Goodwill by acquisition with adj 6.0M; measurement-period adjustment, member misused (Reclassification).
G0124|C7|C6|C7b|NA|E5|medium|10-K MJBiz|Same as G0046 in later filing.
G0016|C5|NA|NA|NA|E5|low|10-K 2025 cash flow|Prepaid change 4.2 -> 4.8 with no event; likely cash-flow line reclassification.
G0163|C7|NA|C7b|NA|E3|high|10-Q purchase price allocation|"as previously reported ... Non-Cash Measurement Period Adjustment".
G0267|C7|NA|C7b|NA|E3|high|10-Q purchase price allocation|MJBiz net assets acquired previously reported 142.2M; measurement period table.
G0169|C6|NA|C6a|no|E6|high|10-Q 2024 restated|"Net Loss Per Common Share ... Diluted (0.14) (0.46)".
G0189|C8|NA|NA|NA|E6|medium|10-Q 2022|Cash paid for interest 389 -> 743 for H1 2021 with no disclosed restatement or reclass.
G0313|C6|NA|C6a|no|E6|high|10-Q 2024 Note 13|"Net Loss (1,016,379) (2,326,955) ... (3,343,334)"; restatement after auditor Rule 102(e) order.
G0003|C8|NA|NA|NA|E3|low|10-Q/A|Discontinued ops fact 0 dropped in 10-Q/A (filed because interim review incomplete); new value missing.
G0182|C6|NA|C6a|no|E3|high|10-Q 2024 Note 2|"identified certain accounting errors"; Reclassification member misused.
G0191|C6|NA|C6a|no|E6|high|10-K 2019 restatement|"Total current liabilities 401,313 50,853 452,166".
G0166|C2|NA|NA|NA|E5|high|10-K 2019|Same value 902 moved from AFS realized gain to OtherIncome.
"""
L += """
G0129|C8|NA|NA|NA|E5|low|10-K 2023|Foreign deposits 806 -> 809 with no disclosed cause; possible FX/translation or rounding.
G0111|C5|NA|NA|NA|E3|low|10-Q 2022|"accounts have been reclassified to conform with the current year presentation"; repayments 9.0M -> 3.0M likely gross/net cash-flow presentation.
G0411|C3|NA|NA|NA|E5|high|10-Q 2025|5,092,550 -> 5,093 thousands: scale/rounding.
G0262|C6|C5|C6a|no|E4|medium|10-K 2019|8-K 4.02 misstatements; restated statements of operations "to a net presentation"; adj -17,017,000.
G0140|C4|C5|NA|NA|E3|medium|10-Q 2022|Reverse recapitalization with Piezo: comparatives now accounting acquirer's; professional fees 197,270 -> 247,423.
G0295|C6|NA|C6a|no|E6|high|10-K 2019 restatement|"Loss before income taxes (194,832) (36,793) (231,625) (20,228) (251,853)"; Managed Services Agreements.
G0128|C6|NA|C6a|no|E3|high|10-K/A 2018|IRS examination "uncovered an error in calculating the Net Operating Loss Carryforward"; EPS 0.13 -> 0.15.
G0065|C6|C5|C6a|no|E6|high|10-Q/A 2024|"Research & development expense 1,726,359 1,729,834"; correction of errors after Borgers bar.
G0302|C6|C5|C6a|no|E6|medium|10-Q/A 2024|Current maturities of long-term debt 510,189 removed within restatement (reclass to notes payable).
G0102|C3|NA|NA|NA|E5|high|10-K 2019|29,241,973 -> 29,242 thousands: rounding.
G0106|C6|NA|C6a|no|E6|high|10-K/A 2022|"As Previously Reported Reallocation Adjustment As Adjusted ... APIC $252,035 $23,786 $275,821"; NCI reallocation error.
G0061|C0|NA|NA|NA|E6|medium|10-K 2020|"Trade receivables, net $41,328 $ - $41,328": no change; Predecessor as-adjusted member misread as adjustment.
G0113|C7|NA|C7a|NA|E1|medium|10-Q Q2 2021|ASC 2020-06 impact member with WithoutAdoptionOfTopic; EPS -1.30 -> -1.91 reflects ASU 2020-06 adoption effect.
G0206|C4|NA|NA|NA|E3|medium|10-Q 2026|"reclassified ... in accordance with ASC 205-20-45-3"; prior-period operating loss -11.66M -> -0.62M (discontinued ops/accounting acquirer).
G0234|C6|NA|C6a|no|E6|high|10-Q/A 2024|"(5,888,371) 4,891,775 (996,596)"; re-audit after Borgers identified errors.
G0379|C0|C4|NA|NA|E1|medium|10-K/A 2019|Disposal group liabilities 0 -> 0; adjustment 26.83M is discontinued-ops recast on other members, not this fact.
G0094|C6|NA|C6a|yes|E6|high|10-Q 2020 Note 2|"discovered certain accounting irregularities at its Mexican subsidiaries"; FX effect (608) (18) (626).
G0300|C6|NA|C6a|yes|E6|high|10-Q 2020 Note 2|"Inventory 4,375 210 4,585"; Mexican subsidiary unauthorized activities.
"""
L += """
G0227|C6|NA|C6a|no|E6|high|10-K 2024 Note 8|"Basic and diluted $(0.88) $(0.02) $(0.90)"; prepaid R&D timing errors.
G0098|C6|NA|C6b|no|E6|high|10-Q 2021|"Loss from operations (63,663) (2,704) (66,367)"; errors "immaterial ... amending previously filed reports ... not required"; Reclassification member misused.
G0276|C6|NA|C6a|no|E4|high|10-K/A 2020|SPAC warrants "as components of equity instead of as derivative liabilities"; change in fair value 2,772,322.
G0041|C3|NA|NA|NA|E6|high|10-Q 2021|Income tax expense -3,836 -> 3,836: sign tagging only; HTML "Income tax expense (3,836)".
G0005|C3|C4|NA|NA|E6|high|10-Q 2021|"Retroactive application of recapitalization 36,441,827"; exchange ratio 5.994933.
G0079|C4|NA|NA|NA|E6|high|8-K/A 2023|Reverse merger: 8-K/A presents operating company; current assets 19,622 (shell) -> 809,583.
G0403|C6|NA|C6a|no|E3|medium|8-K/A 2023-06|"management determined two main errors occurred in the reported fiscal year 2022"; NOL 1,334,083 -> 5,097,041.
G0172|C6|NA|C6b|no|E3|high|10-Q 2024|"immaterial error ... reflecting the impacted revenues gross instead of net"; 12,987 -> 12,641.
G0054|C0|NA|NA|NA|E6|low|10-Q/A 2023|Acquired DTA 1,192 still in text; fact not re-tagged in amendment (restatement concerned preferred equity securities).
G0130|C6|NA|C6a|no|E6|high|10-K/A 2022|"Change in unrealized loss on available-for-sale securities (23,848) 4,573 (19,275)".
G0326|C3|NA|NA|NA|E5|high|10-Q 2025|110,041 thousands -> 110.0 millions: scale/rounding.
G0047|C6|C5|C6b|no|E3|low|10-K 2025|Lease cost 25.96M -> 30.7M; filing cites immaterial error corrections and reclassifications; cause not isolated.
G0146|C1|NA|NA|NA|E5|high|XBRL|Same value 11,828; period start shifted 1 day.
G0136|C6|NA|C6a|no|E6|high|10-K/A 2020|SPAC warrant restatement: "(111) (18,008) (18,119)".
G0159|C6|NA|C6a|no|E4|medium|10-K 2021|8-K 4.02 on 2021 quarters; retained earnings adjustment -4,638,000 tagged with ASU member (misused).
G0303|C6|NA|C6a|no|E4|medium|10-K 2021|Same restatement; PP&E adjustment -2,900,000 with ASU member (misused).
G0327|C6|NA|C6b|no|E6|medium|10-K 2021 as revised|"Accrued expenses 2,961 649 - 3,610"; 2020 annual revised as immaterial.
G0325|C6|NA|C6a|no|E6|high|10-Q/A 2023|"Comprehensive loss (10,498) 1,501 (8,997)".
"""
L += """
G0373|C0|NA|NA|NA|E1|high|10-K/A 2020|Interest income 3 -> 3 unchanged within SPAC warrant restatement.
G0253|C6|NA|C6a|no|E6|high|10-K/A 2020|"Weighted average shares ... non-redeemable 9,411,058 1,631,880 11,042,938"; SPAC warrant restatement; Reclassification member misused.
G0152|C6|C5|C6a|no|E4|medium|10-Q/A 2022|8-K: "related party transactions were not properly disclosed"; related-party AR 1,234,863 split out.
G0156|C3|C6|NA|NA|E6|medium|10-K/A 2022|PP&E purchase -25,067 -> 25,067 with adjustment 0: sign tagging only.
G0233|C6|NA|C6a|no|E6|high|10-K/A 2020|"(19,074) (11,300) (30,374)"; SPAC warrant restatement.
G0246|C6|NA|C6b|no|E6|high|10-K 2023|"Total liabilities 77,055 - (13) 77,042": restatement column 0, revision column -13 (other immaterial errors).
G0258|C6|NA|C6a|no|E6|medium|10-K 2023 restated interim|"Accounts payable and accrued expenses ... 1,124 49 1,173"; Non-Reliance Periods.
G0231|C6|NA|C6a|no|E6|high|10-K/A 2020|"Class A Common Stock Subject to Possible Redemption 542,379,040 154,119,491 696,498,531".
G0237|C7|NA|C7b|NA|E3|high|10-Q 2021|"All other changes represent measurement period adjustments"; net assets acquired 150,442 -> 141,546.
G0369|C7|NA|C7b|NA|E3|high|10-Q 2021|Measurement period: long term liabilities (4,248) 508 (3,740).
G0208|C1|NA|NA|NA|E5|high|XBRL|Same value 137,843; period start shifted 1 day.
G0308|C0|NA|NA|NA|E1|low|10-Q 2021|Reclassification member with adjustment 0; no prior value.
G0013|C7|NA|C7a|NA|E1|medium|10-Q 2021|ROU asset adjustment 4.0M on AdjustmentsForNewAccountingPronouncements axis (lease standard adoption).
G0214|C7|NA|C7a|NA|E1|medium|10-Q 2021|Lease liability adjustment 4.0M on new-pronouncement axis.
G0406|C6|NA|C6a|no|E3|high|10-Q/A 2024|"discovered rounding errors and accounting treatment errors"; DTL 4,142,759 added; ChangeInAccountingPrinciple member misused.
G0138|C6|NA|C6a|no|E4|high|10-Q/A 2022|SPAC temp equity restatement: shares outstanding 4,849,928 -> 4,369,000 (excluding redeemable).
G0028|C6|NA|C6a|no|E6|high|10-Q 2021|"improperly presented its Class A ordinary shares subject to possible redemption"; 12,516,730 removed.
G0241|X|NA|NA|NA|E5|medium|10-Q 2021|Par value 0.0001 vs adjustment 0.0002: not a comparable change.
"""
L += """
G0135|C3|C6|NA|NA|E6|high|10-Q/A 2023|"2,596,649 — (2,466,817) 129,832": 1-for-20 reverse split inside warrant restatement.
G0338|C3|C6|NA|NA|E6|high|10-Q/A 2023|Shares issued for acquisition 8,704 -> 435 (1-for-20 reverse split).
G0238|C3|NA|NA|NA|E5|high|10-Q 2022|Options outstanding 3,133,109 -> 3,133,109,000: XBRL scale error (x1000).
G0001|C8|NA|NA|NA|E6|low|10-Q 2023|Inventory gross Dec 2022: 10-K 53,818 vs 10-Q 54,155 filed same day; no explanation.
G0148|C4|NA|NA|NA|E3|high|8-K 2025 recast|Extraction business presented as discontinued operations; other expense recast (403) -> (1,766).
G0108|C6|NA|C6a|no|E6|high|10-K 2021|"Net income (loss) (40,883) (23,957) (64,840)"; 8-K 4.02 on 2021 quarters.
G0323|C6|NA|C6a|no|E6|high|10-K 2021|"Income (loss) from operations (9,635) (23,957) (33,592)".
G0147|C4|NA|NA|NA|E3|high|10-Q 2021|Old filing was SPAC; new comparatives are Skillz (accounting acquirer) after reverse recapitalization.
G0029|C3|NA|NA|NA|E5|high|10-Q 2022|Equity other -64 -> 64: sign tagging only.
G0321|C6|NA|C6a|no|E4|medium|10-K 2022|8-K 4.02; comprehensive income restatement adjustment -1,204,000 (only adjustment tagged).
G0386|C6|NA|C6a|no|E4|medium|10-K 2022|Same restatement; diluted EPS adjustment -0.01.
G0320|C6|C5|C6b|no|E6|high|10-Q 2025|"Gain from disposal of assets (6,660) 15 (6,645)"; 2024 interim errors "did not result in a material misstatement".
G0034|C3|NA|NA|NA|E6|high|10-Q 2022|"Retroactive application of reverse recapitalization ... $(13.15) ... $8.26"; exchange ratio 2.59.
G0293|C6|NA|C6a|yes|E4|medium|10-K 2024|Restatement after Audit Committee investigation of sales practices; R&D adjustment 70,000.
G0002|C8|NA|NA|NA|E1|low|10-Q 2022|Class C shares 0 -> missing; adjustment 44,154,000 tagged with CumulativeEffect member; unclear.
G0346|C5|C6|NA|NA|E6|medium|10-K 2025|OCI 204 removed; "Other expense, net ... (204)": amount reclassified within restatement.
G0193|C6|NA|C6a|no|E4|low|10-Q 2021|Only as-restated value (13,689); 8-K on 2019/2020 restatement; prior value not tagged.
G0077|C3|NA|NA|NA|E6|high|10-Q 2021|"Retroactive application of reverse recapitalization ... (71,774)": 73,483 -> 1,709.
"""
L += """
G0273|C3|C6|NA|NA|E6|high|10-Q 2022|Old 5,223,032,000 is a x1000 scale error of 5,223,032; then "Retroactive application of reverse recapitalization (5,101,596)".
G0139|C6|NA|C6a|no|E4|high|10-K/A 2020|SPAC warrants "reflected as a component of equity as opposed to liabilities"; change in FV (695,500).
G0109|C5|C6|NA|NA|E1|low|10-Q 2023|Chargeback reserve adjustment -831,725 on Reclassification member; no prior/new values.
G0192|C5|C6|NA|NA|E1|low|10-Q 2023|Impairment adjustment 22,378 on Reclassification member; no prior/new values.
G0066|C1|NA|NA|NA|E5|high|XBRL|Same value 15,000; period end shifted 1 day.
G0178|C6|NA|C6a|no|E4|medium|10-Q 2021|SPAC warrant/temp equity restatement; APIC adjustment -6.0M only.
G0084|C6|NA|C6a|no|E6|high|10-Q 2021|"Basic and diluted earnings per share - Class B common stock $(0.45) $0.36 $(0.09)"; ASC 480-10-S99-3A.
G0226|C6|NA|C6a|no|E4|medium|10-K/A 2023|Revenue recognition restatement; cost of revenue adjustment 10,357,000.
G0311|X|NA|NA|NA|E6|medium|10-K 2022|Value 89,716 is "Net Income (Loss) Quarter ended March 31, 2021" tagged to FY2022 context.
G0049|C5|NA|NA|NA|E1|low|10-Q 2021|SBC adjustment -1,237,000 on Reclassification member; no values; no evidence of error.
G0024|C6|NA|C6a|no|E6|high|10-Q 2021|"Class A common stock $189 $(189) $ —"; temp equity error.
G0198|C6|NA|C6a|no|E6|high|10-K 2023|"Basic and diluted net loss per common share $(6.83) $0.05 $(6.78)".
G0183|C6|NA|C6a|no|E6|high|10-Q/A 2022|"Operating cash flows from operating leases $19,279 (As Restated)"; lease errors.
G0200|C6|NA|C6a|no|E6|high|10-K 2021|"Total long-term liabilities 522,798 (1,896) 520,902"; ASC 606 error.
G0100|C0|NA|NA|NA|E1|low|10-K/A 2020|Adjustment 0 on Class A common stock; ChangeInAccountingPrinciple member misused (temp equity restatement).
G0216|X|NA|NA|NA|E5|medium|10-K/A 2020|Redemption price per share 0.0001 is par value mis-tag; not a real change.
G0301|C1|NA|NA|NA|E5|high|XBRL|Same value 3,696; period end shifted 1 day.
G0211|C0|NA|NA|NA|E6|high|10-K/A 2020|12,618,600 shares unchanged; custom Adjustment member misused.
"""
L += """
G0023|C5|C7|NA|NA|E6|high|10-Q 2021|"Computed under previous method $23,343 $42,983 Change in presentation (3,244) 3,244 As adjusted $20,099 $46,227": line-to-line presentation change.
G0088|C6|NA|C6a|no|E4|high|10-K/A 2020|ASC 480-10-S99-3A restatement; Class A common stock 87 -> 18.
G0318|C6|NA|C6a|no|E6|high|10-Q 2021|"Sale of 25,000,000 Units ... $225,151,423 $(225,151,423) $ —".
G0080|C6|NA|C6a|no|E4|medium|10-Q 2021|SPAC temp equity restatement; weighted shares adjustment 46,000,000 only.
G0060|C3|C4|NA|NA|E6|medium|10-Q 2022|"Retroactive application of business combination": common stock 4 -> 10 (exchange ratio 0.6656).
G0142|C3|C4|NA|NA|E6|medium|10-Q 2022|"Retroactive application of business combination ... 218,784": APIC 4,800 -> 223,584 (reverse recapitalization).
G0063|C1|NA|NA|NA|E5|high|XBRL|Same value 275,000; period start shifted 2 days.
G0042|C3|C6|NA|NA|E6|high|10-Q 2023|Accretion -914,734 -> 914,734: sign tagging; HTML shows (914,734) in both.
G0073|X|NA|NA|NA|E6|medium|10-Q 2023|2,552,756 is accretion for 2022 ("December 31, 2022"), tagged to FY2021 context.
G0222|C6|NA|C6a|no|E6|high|10-Q 2021|"Basic and diluted net income per share, Non-redeemable ordinary shares $0.45 $(0.30) $0.15".
G0201|C3|NA|NA|NA|E6|medium|10-Q 2023|Old current liabilities 33,174,364 equals "Total liabilities": XBRL concept mis-tag; new 2,136,864.
G0043|C6|NA|C6b|no|E6|high|10-Q 2021|"Note 2 — Revision of Previously Issued Financial Statements": temp equity 321,377,450 178,622,550 500,000,000.
G0383|C6|NA|C6b|no|E6|high|10-Q 2021|"NOTE 2. REVISION ...": APIC $5,843,734 $(5,843,734) $ —.
G0017|C6|NA|C6a|no|E6|high|10-Q/A 2021|"Class A ordinary shares 290 (290) -".
G0056|C6|NA|C6a|no|E6|high|10-Q 2021|"Total stockholders' equity (deficit) 5,000,003 (39,988,530) (34,988,527)".
G0186|C6|NA|C6a|no|E6|high|10-Q 2021|"Weighted average number of Class B common stock 14,563,859 (5,938,859) 8,625,000".
G0115|C8|C3|NA|NA|E1|low|10-Q 2021|Previously reported Class A equity 11 with no new value; reverse recapitalization (exchange ratio 0.233).
G0187|C0|NA|NA|NA|E6|low|10-Q 2021|AOCI 394 still shown "$394" at June 30, 2021; fact not re-tagged.
"""
L += """
G0275|X|NA|NA|NA|E6|medium|10-Q 2021|165,000,000 is the PIPE investment amount tagged as share-based compensation forfeited; no prior value.
G0014|C6|NA|C6a|no|E6|high|10-Q/A 2021|"Basic and diluted net income per share, non-redeemable ordinary shares $0.19 $(0.14) $0.05".
G0132|C3|C6|NA|NA|E6|high|10-K 2025|Weighted shares 12,708,975 -> 847,265 (1-for-15 reverse split, retroactive).
G0310|C6|NA|C6a|no|E6|high|10-K/A 2020|"Class A – Private placement 1,000,000 (988,372) 11,628": two-class EPS restatement.
G0069|C6|NA|C6b|no|E6|medium|10-Q 2021|As-revised member; EPS Class A 0.23 after SPAC temp equity revision.
G0011|C6|NA|C6a|no|E4|low|10-Q 2021|SPAC temp equity restatement; units 30,000,000 with odd adjustment 60,000,000.
G0116|C6|NA|C6a|no|E6|high|10-K 2021|"Re-measurement of Class A Common Stock to redemption amount $(15,737,789) $(4,252,433) $(19,990,222)".
G0164|C6|NA|C6a|no|E6|high|10-Q 2021|"21,797,253 2,352,747 24,150,000" weighted Class A redeemable shares.
G0298|C1|NA|NA|NA|E5|high|XBRL|Same value 311; period start shifted 1 day.
G0220|C1|NA|NA|NA|E5|high|XBRL|Same value 117,965; period start shifted 1 day.
G0036|C4|NA|NA|NA|E3|high|8-K 2023 recast|Mortgage Originations discontinued; goodwill additions recast 1,294,230 -> 413,977.
G0384|C4|NA|NA|NA|E3|high|8-K 2023 recast|Intangibles gross 730,037 -> 381,300 after discontinued operations recast.
G0218|C3|NA|NA|NA|E3|medium|10-Q 2022|"retroactively recast as shares reflecting the Exchange Ratio of 0.306"; adjustment 12,294,000 on Reclassification member.
G0251|C6|C5|C6a|no|E4|medium|10-Q 2021|SPAC permanent-to-temporary equity reclassification 42.4M (P3: SPAC reclass treated as error).
G0287|C6|C5|C6a|no|E4|medium|10-Q 2021|Same as G0251 for 2020-12-31 (43.3M).
G0176|C6|NA|C6a|no|E6|high|10-Q 2021|"Total Liabilities $45,902 $14,123,750 $14,169,652"; SPAC warrants.
G0286|C3|NA|NA|NA|E6|high|10-Q 2022|"Retroactive application of recapitalization (16,023)": preferred converted retroactively.
G0197|C6|C3|C6a|no|E6|high|10-Q/A 2021|"Weighted average shares outstanding - Class B common stock 575,000 5,175,000 5,750,000".
"""
L += """
G0358|C6|NA|C6a|no|E6|high|10-K 2021|"Preferred Return(s) at 8% ... $945,298 ... $(945,298)": NCI/preferred return presentation restated.
G0334|C2|NA|NA|NA|E5|high|10-Q 2022|Same value 897,600 moved from tax-effect concept to SBC APIC concept.
G0415|C3|NA|NA|NA|E5|high|10-Q 2026|12,678,969 -> 12,679 thousands: rounding.
G0217|C5|C6|NA|NA|E1|low|10-Q 2023|Amortization adjustment 2.1M on Reclassification member; no values.
G0239|C5|C6|NA|NA|E1|low|10-Q 2023|Amortization adjustment 3.9M on Reclassification member; new 6,196.
G0224|C8|NA|NA|NA|E3|low|10-Q/A 2023|Option weighted exercise price 9.27 -> 10.5; no explanation found.
G0075|C6|NA|C6a|no|E6|high|10-Q/A 2023|"Total liabilities 421,308 (14,446) 406,862".
G0314|X|NA|NA|NA|E1|medium|10-K 2023|Forecast covenant value with no comparable old/new numbers.
G0076|C6|NA|C6b|no|E3|medium|10-Q 2021|"NOTE 2. REVISION OF PREVIOUSLY ISSUED FINANCIAL STATEMENTS"; EPS adjustment -0.04.
G0196|C3|C4|NA|NA|E6|high|10-Q 2022|"Retroactive application of reverse recapitalization ... (8)": APIC 97,745 -> 97,737.
G0289|C3|C4|NA|NA|E6|high|10-Q 2022|"Retroactive application of reverse recapitalization ... 75,751,869" (exchange ratio 27.585).
G0155|C6|NA|C6a|no|E6|high|10-Q/A 2022|"Proceeds from Direct Offering $13,069,600 $(2,664,344) $10,405,256".
G0171|C6|NA|C6b|no|E6|high|10-Q 2021|"NOTE 2. REVISION OF PREVIOUSLY ISSUED FINANCIAL STATEMENTS": temp equity 430,910,870 (33,276,670) 397,634,200.
G0256|C6|NA|C6a|no|E6|high|10-Q 2021|"Common Stock subject to possible redemption $305,339,510 $39,664,228 $345,003,738".
G0296|C3|NA|NA|NA|E5|high|10-Q 2023|4,668 thousands -> 4.7 million: rounding.
G0168|C6|NA|C6a|no|E6|high|10-Q 2021|"ordinary share not subject to redemption 7,353,459 (165,959) 7,187,500".
G0190|C6|NA|C6b|no|E6|high|10-Q 2022|"Note 2 — Revision of Previously Issued Financial Statements": 7,016,941 72,147 7,089,088.
G0174|C3|NA|NA|NA|E6|high|10-K/A 2024|Face amount $2,208,841 tagged 2,208,841,000: XBRL scale error in new filing.
"""
L += """
G0144|C3|NA|NA|NA|E5|high|10-K 2021|189,298,544 -> 189,299 thousands: rounding.
G0090|C3|NA|NA|NA|E5|high|10-Q 2024|31,542 thousands -> 31.5 millions: rounding.
G0058|C0|NA|NA|NA|E6|low|10-K 2022|Class B 5,031,250 shares unaffected by underwriting-fee-waiver restatement; fact not re-tagged.
G0059|C6|NA|C6a|no|E6|high|10-Q 2021|"non-redeemable Class B ordinary shares $(0.13) $0.03 $(0.10)"; temp equity restatement.
G0244|C6|NA|C6a|no|E6|high|10-K/A 2021|"Loss per share – Basic and Diluted (11.88) 0.40 (11.48)"; revenue contract errors.
G0062|C3|C6|NA|NA|E6|medium|10-Q/A 2021|Accretion -1,869 -> 1,869: sign tagging (same amount as trust interest income).
G0083|C0|NA|NA|NA|E6|high|10-Q/A 2021|Net loss (460,029) unchanged; adjustment 0 in temp equity restatement.
G0268|X|NA|NA|NA|E1|medium|10-K 2021|New-only value -25,000,000 shares on custom forfeiture member; no comparable prior fact.
G0204|C6|NA|C6a|no|E6|high|10-Q/A 2021|"Formation and operating costs $(288,784) $(85,000) $(373,784)"; ASC 718 error.
G0143|C7|NA|C7a|NA|E1|high|10-Q 2022|ROU asset 7,853 at 2022-01-01 on new-pronouncement adjustment (lease standard adoption).
G0248|C6|NA|C6a|no|E6|high|10-K 2022|"Basic and diluted net income per share $0.22 $(0.17) $0.04"; deferred underwriting fee waiver error.
G0277|C6|NA|C6b|no|E3|high|10-Q 2021|"immaterial misstatement related to the numerator in the earnings (loss) per share": (0.60) -> (0.53).
G0154|C6|NA|C6a|no|E6|high|10-Q 2021|"Additional paid-in capital $6,281,824 $(6,281,824) $ —".
G0212|C6|NA|C6a|no|E6|high|10-Q/A 2022|"Derivative warrant liability 4,148,556 28,041,937 32,190,493".
G0010|C6|NA|C6a|no|E6|high|10-K 2022|"Basic and diluted net income per share, Class A $0.16 $(0.14) $0.02"; underwriter waiver accounting error.
G0018|C6|NA|C6a|no|E6|high|10-Q 2022|"Accrued expenses $302,560 $612,249 $914,809".
G0235|C2|NA|NA|NA|E5|high|10-Q 2022|Same value 243,914 moved from Cash to cash incl. restricted/disposal group concept.
G0161|C6|NA|C6a|no|E6|high|10-K/A 2021|"Total revenues 205,142 (14,598) 190,544"; revenue on uncollectible rides.
"""
L += """
G0175|C0|NA|NA|NA|E6|high|10-Q 2023 (As Restated)|Revenue $54,548 unchanged; restatement only added sales-tax accruals to G&A.
G0045|C7|NA|C7b|NA|E6|high|10-K 2023|Populi purchase price "Total assets acquired and liabilities assumed 17,430 (1,076) 16,354" (as adjusted).
G0205|C7|NA|C7b|NA|E6|high|10-K 2023|"Intangible assets 22,830 (500) 22,330" (measurement-period adjustment).
G0309|C6|NA|C6a|no|E4|high|10-Q/A 2024|Warrants "incorrectly classified as equity instruments"; diluted EPS -0.06 -> 0.06 (adjustment 0.12).
G0153|C6|NA|C6b|no|E6|high|10-K 2022|"Deferred income taxes (670) (1,485) (2,155)"; December 2021 Period revised for immaterial error.
G0122|C6|NA|C6a|no|E4|low|10-Q/A 2025|New-only 2,769,719 convertible note loss in restated 10-Q/A; prior value not tagged.
G0264|C3|C6|NA|NA|E5|high|10-Q 2024|FX OCI 36 -> -36: sign tagging only.
G0265|C3|NA|NA|NA|E6|high|10-Q 2026|"9,214 shares issued and outstanding at ... December 31, 2025": 92,140 -> 9,214 after further reverse split.
G0349|C3|NA|NA|NA|E6|high|10-K 2024|Old 1,449,283,000 is a scale error; HTML "Change in Valuation Allowance ... 1,449" (thousands).
G0089|C6|C3|C6a|no|E6|medium|10-K 2024|"Total Stockholders' deficit (302,635) (2,582,783) (2,885,418)"; embedded derivative accounting.
G0202|C6|NA|C6a|no|E4|low|10-K 2023|Humble revenue timing misstatement; gross profit % fact with no tagged values.
G0280|C0|NA|NA|NA|E1|high|10-K/A 2023|Value 0 -> 0 with adjustment 0 (diluted EPS restatement does not touch this fact).
G0270|C8|NA|NA|NA|E1|low|10-Q 2023|Revenue adjustment 2,878,000 on restatement member with new-pronouncement axis; no event or explanation.
G0355|C6|NA|C6a|no|E4|high|10-K/A 2024|"understatements of Inventory and overstatements of Cost of goods sold"; pretax -15M -> -11M.
G0052|C6|NA|C6a|no|E6|high|10-Q/A 2025|"Net cash provided by (used in) financing activities 4,801,064 (1,156,669) 3,644,395".
"""
