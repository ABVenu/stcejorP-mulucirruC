# Solution QC Report

File: `Session03/Solution.md`  
Assignment: Mastering Control Flow – Conditionals & Loops in Python

## Iteration 1

Every program was run against the sample input and a second input. Q1, Q2, Q4, Q5, Q6, Q7, Q8, and Q10 matched the sample output. Q2 boundary ages 12, 13, 19, 20, 59, and 60 matched the stated groups.

Two output checks failed, and the closing instructions did not follow the assignment.

| Question | Finding |
| --- | --- |
| Q3 | `letter in "aeiou"` treats `""` and `"ae"` as vowels, because both are substrings of `"aeiou"`. The written idea says the input is one letter. |
| Q9 | `print(a, end=" ")` leaves a trailing space. The sample line is `0 1 1 2 3 5 8`. The run produced `0 1 1 2 3 5 8 `. |
| Closing section | The assignment asks for a `.py` file or notebook, two tests, a Google Drive link with view access, or a paste in the answer box. The solution mentioned only the paste path. |

Those three items were corrected in `Solution.md`. Q3 now accepts one letter and asks again for any other input. Q9 prints a space only between terms. The submit section now includes the Drive link and the paste option.

## Iteration 2

| Check | Result |
| --- | --- |
| Content Coverage | 5 |
| Creativity | 5 |
| Structural Adherence | 5 |
| No Logical Mistakes | True |
| No Presentation Mistakes | True |

| Question | Sample output match | Second test |
| --- | --- | --- |
| Q1 | Zero | Negative for `-8`, Positive for `12` |
| Q2 | Adult | Teenager for `16`; boundaries 12, 13, 19, 20, 59, 60 match |
| Q3 | Vowel | Consonant for `B`, Vowel for `O`; blank, `ae`, and `7` ask for a single letter |
| Q4 | Divisible by both 3 and 5 | `9` is not divisible by both; `30` is |
| Q5 | Sum = 15 | Sum = 55 for `n = 10` |
| Q6 | `6 x 1 = 6` through `6 x 10 = 60` | Table of 3 matches `3 x i` |
| Q7 | Factorial = 120 | 24 for `n = 4`; 1 for `n = 0` |
| Q8 | 4321 | 809 for `908` |
| Q9 | `0 1 1 2 3 5 8` | `0 1 1 2 3 5 8 13 21 34` for `n = 10`; `0` for `n = 1` |
| Q10 | Number of digits = 5 | 3 for `100`; 1 for `0`; 2 for `-42` |

Expected QC result achieved. Content Coverage, Creativity, and Structural Adherence are 5. No Logical Mistakes is True. No Presentation Mistakes is True.
