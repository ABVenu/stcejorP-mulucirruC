# Solution QC Report

File: `Session04/Solution.html`  
Assignment: Python Building Blocks – Loops, Break, Continue & Nested Loops

## Iteration 1

Every program was run. All eight sample outputs match `assignment-subjective.md`. None of the programs call `input()`. Each question declares the variables named in the assignment.

| Question | Check |
| --- | --- |
| Q1 | `range(start, end + 1)` prints 1 through 10. `end = 3` prints 1, 2, 3. |
| Q2 | Sum of 1 through 5 is 15. `n = 10` prints Sum = 55. |
| Q3 | Table of 7 matches `7 x 1 = 7` through `7 x 10 = 70`. |
| Q4 | `break` runs before `print`, so the screen stops at 12. `stop_at = 5` prints 1 through 4. |
| Q5 | `continue` skips multiples of 3. The printed lines are 1, 2, 4, 5, 7, 8, 10, 11, 13, 14, 16, 17, 19, 20. |
| Q6 | Nested loops print five rows of stars. `rows = 3` prints three rows. |
| Q7 | Nested loops print the full tables of 1, 2, and 3, with a blank line between tables and no extra blank line after table 3. |
| Q8 | Guesses are stored in order, so the program does not read input. A negative guess uses `continue`. A matching guess uses `break`. The sample guesses 3, -1, 5, 7 print the four expected lines. `guesses = [8, -4, 7]` stops after the congratulations line. |

## Iteration 1 result

| Check | Result |
| --- | --- |
| Content Coverage | 5 |
| Creativity | 5 |
| Structural Adherence | 5 |
| No Logical Mistakes | True |
| No Presentation Mistakes | True |

Expected QC result achieved. Content Coverage, Creativity, and Structural Adherence are 5. No Logical Mistakes is True. No Presentation Mistakes is True.
