# Assignment Question QC Report

## Question-Level QC

| Question Number | Type | Remarks |
|---|---|---|
| Q1 | MCQ, Easy | Correct option: 2. Relevance: Yes. Tuple index `0` and `len` 2. |
| Q2 | MCQ, Easy | Correct option: 3. Relevance: Yes. `(78,)` length 1; `(78)` is `int`. |
| Q3 | MCQ, Easy | Correct option: 2. Relevance: Yes. Set dedupes duplicate `"CS01"`. |
| Q4 | MCQ, Easy | Correct option: 2. Relevance: Yes. Dict key lookup `gear["ball"]`. |
| Q5 | MCQ, Moderate | Correct option: 2. Relevance: Yes. `list(set(nums))` length 3. |
| Q6 | MCQ, Moderate | Correct option: 2. Relevance: Yes. `discard` on missing value is safe. |
| Q7 | MSQ, Moderate | Correct options: 1, 2, 4. Relevance: Yes. `&`, `-`, and `|` on duty sets. |
| Q8 | MSQ, Moderate | Correct options: 1, 2, 4. Relevance: Yes. Tuple fixed; list copy editable. |
| Q9 | MSQ, Hard | Correct options: 1, 2, 3. Relevance: Yes. Set `add` dedupe and `remove`. |
| Q10 | MSQ, Hard | Correct options: 1, 2, 3. Relevance: Yes. `get` defaults and `update`. |
| Subjective | Practical, Medium | Ten parts (Q1–Q10): tuples, sets, dicts, no `def`. Hints on `remove`/`discard`, `update`, `items`. OneCompiler/Colab + `#---------` submission. Dataset: No. Relevance: Yes (Lecture Notes Released). |

## Assignment-Level QC

| Criteria | Objective Assignment | Subjective Assignment |
|---|---:|---:|
| Content Coverage | 5 | 5 |
| Creativity | 5 | 5 |
| Structural Adherence | 5 | 5 |
| No Logical Mistakes | True | True |
| No Presentation Mistakes | True | True |

## Final QC Status

Expected QC result achieved. Correct options verified against Python 3 semantics. Subjective avoids `token_bill` function; unpacking is direct like Session 05 style.
