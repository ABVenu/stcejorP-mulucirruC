# Assignment Question QC Report

## Question-Level QC

| Question Number | Type | Remarks |
|---|---|---|
| Q1 | MCQ, Easy | Correct option: 3. Relevance: Yes. Lambda `x + 10` → `17`. |
| Q2 | MCQ, Easy | Correct option: 2. Relevance: Yes. Two-argument lambda product. |
| Q3 | MCQ, Easy | Correct option: 2. Relevance: Yes. Square via lambda. |
| Q4 | MCQ, Easy | Correct option: 1. Relevance: Yes. Zero-arg lambda call. |
| Q5 | MCQ, Moderate | Correct option: 2. Relevance: Yes. `sorted` + `key` on score tuple. |
| Q6 | MCQ, Moderate | Correct option: 2. Relevance: Yes. `list(map(...))` doubles. |
| Q7 | MSQ, Moderate | Correct options: 1, 2, 4. Relevance: Yes. Lambda rules. |
| Q8 | MSQ, Moderate | Correct options: 1, 2, 3. Relevance: Yes. `items()`, `reverse=True`, `sorted` returns list. |
| Q9 | MSQ, Hard | Correct options: 1, 2, 3. Relevance: Yes. Two-iterable `map`, lazy evaluation. |
| Q10 | MSQ, Hard | Correct options: 1, 2, 3. Relevance: Yes. Inclusive filter band; evens; filter vs map. |
| Subjective | Practical, Medium | Q1–Q5 lambda/map/sorted; Q6–Q10 `def` (Q7, Q9, Q10 call helper inside outer function; Q10 GST total + zero amount/tax edges). OneCompiler/Colab + `#---------`. No `input()`. Relevance: Yes. |

## Assignment-Level QC

| Criteria | Objective Assignment | Subjective Assignment |
|---|---:|---:|
| Content Coverage | 5 | 5 |
| Creativity | 5 | 5 |
| Structural Adherence | 5 | 5 |
| No Logical Mistakes | True | True |
| No Presentation Mistakes | True | True |

## Validation

Python checks run locally: lambda/map samples; driving and `result_note` helpers; `bill_summary("Canteen", 500, 0.18)` → 590.0; zero amount and zero tax → 0.0 and 200.0.

## CSV export QC — `AssignmentCreation.csv`

**File:** `AssignmentCreation.csv`  
**tagRelationships:** `6ad1ecd1fcc3d18a25f6f09d`  
**Rows:** 10 objective (6 MCSC + 4 MCMC) + 1 subjective; matches `assignment-objective.md` and `assignment-subjective.md`.

## Final QC Status

Expected QC result achieved. Assignments align with `Lecture Notes.md` / Session 08 transcript (lambda, sorted + key, map, filter) and subjective Q6–Q10 `def` helpers.
