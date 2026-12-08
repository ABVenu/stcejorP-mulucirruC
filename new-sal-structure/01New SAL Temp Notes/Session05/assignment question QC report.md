# Assignment Question QC Report

## Question-Level QC

| Question Number | Type | Remarks |
|---|---|---|
| Q1 | MCQ, Easy | Correct option: 2. Relevance: Yes. Index `0` is `T` and index `-1` is `4`. |
| Q2 | MCQ, Easy | Correct option: 1. Relevance: Yes. Slice `0:2` is `CS` and `len` is `7`. |
| Q3 | MCQ, Easy | Correct option: 2. Relevance: Yes. `upper` returns a new string; `name` stays lowercase (transcript string methods). |
| Q4 | MCQ, Easy | Correct option: 3. Relevance: Yes. `append` adds at the end, so index `0` stays `tea` and the length is `3`. |
| Q5 | MCQ, Moderate | Correct option: 2. Relevance: Yes. `+` builds a new string; original `name` unchanged (transcript concatenation). |
| Q6 | MCQ, Moderate | Correct option: 1. Relevance: Yes. `insert(1, 78)` on `[1,2,3]` → `[1,78,2,3]`, len `4` (transcript `insert`). |
| Q7 | MSQ, Moderate | Correct options: 1, 2, 4. Relevance: Yes. `upper` / `capitalize` immutability; `len` on string. |
| Q8 | MSQ, Moderate | Correct options: 1, 2. Relevance: Yes. Item assignment and a slice that does not remove items. |
| Q9 | MSQ, Hard | Correct options: 1, 2, 3. Relevance: Yes. `append`, `insert`, `extend` sequence (transcript list methods). |
| Q10 | MSQ, Hard | Correct options: 1, 3. Relevance: Yes. String index / immutability vs list `append` (transcript). |
| Subjective | Practical, Medium | Medium difficulty: Yes. Ten sub-questions (Q1–Q10): strings (`+`, index, slice, methods, split, join), lists (append/insert/pop/remove, item assignment, slice copy, `for` loop print and sum). No `def`. Progressive difficulty: Yes. Clear submission instructions: Yes (OneCompiler/Colab, `#---------` between parts, same as Session 01–02). Dataset needed: No. Relevance: Yes. Lists and strings only. |

## Assignment-Level QC

| Criteria | Objective Assignment | Subjective Assignment |
|---|---:|---:|
| Content Coverage | 5 | 5 |
| Creativity | 5 | 5 |
| Structural Adherence | 5 | 5 |
| No Logical Mistakes | True | True |
| No Presentation Mistakes | True | True |

## Final QC Status

Expected QC result achieved.
