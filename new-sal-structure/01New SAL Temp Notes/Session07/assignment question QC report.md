# Assignment Question QC Report

## Question-Level QC

| Question Number | Type | Remarks |
|---|---|---|
| Q1 | MCQ, Easy | Correct option: 3. Relevance: Yes. Two calls run `show_welcome` twice. |
| Q2 | MCQ, Easy | Correct option: 2. Relevance: Yes. Parameter vs argument. |
| Q3 | MCQ, Easy | Correct option: 2. Relevance: Yes. `return` doubles to 36. |
| Q4 | MCQ, Easy | Correct option: 3. Relevance: Yes. Missing `return` → `None`. |
| Q5 | MCQ, Moderate | Correct option: 2. Relevance: Yes. Area `5*3` = 15. |
| Q6 | MCQ, Moderate | Correct option: 1. Relevance: Yes. Default price 40 then override 55. |
| Q7 | MSQ, Moderate | Correct options: 1, 2, 4. Relevance: Yes. Three parameters; `str(amount)`. |
| Q8 | MSQ, Moderate | Correct options: 1, 2, 3. Relevance: Yes. `if`/`else` + `return`. |
| Q9 | MSQ, Hard | Correct options: 1, 2, 3. Relevance: Yes. `elif` time greeting branches. |
| Q10 | MSQ, Hard | Correct options: 1, 2, 3. Relevance: Yes. GST 590.0; `fee_note(35,30)` Pass. |
| Subjective | Practical, Medium | Ten parts (Q1–Q10); Q8–Q10 require boundary edge prints (hours 12/18, zero GST/amount, `>=` pass line). OneCompiler/Colab + `#---------`. Relevance: Yes. |

## Assignment-Level QC

| Criteria | Objective Assignment | Subjective Assignment |
|---|---:|---:|
| Content Coverage | 5 | 5 |
| Creativity | 5 | 5 |
| Structural Adherence | 5 | 5 |
| No Logical Mistakes | True | True |
| No Presentation Mistakes | True | True |

## CSV export QC — `AssignmentCreation.csv`

**File:** `AssignmentCreation.csv`  
**tagRelationships:** `6ad1ecbd7d52f9a186c03c93`  
**Rows:** 10 objective (6 MCSC + 4 MCMC) + 1 subjective; matches `assignment-objective.md` and `assignment-subjective.md` (including Q8–Q10 edge cases).

## Final QC Status

Expected QC result achieved. Python checks: `canteen_bill(2)` → 80; `calculate_total_price(500,0.18)` → 590.0; `greet_by_hour(17)` → Good afternoon; `fee_note(35,30)` → Pass.
