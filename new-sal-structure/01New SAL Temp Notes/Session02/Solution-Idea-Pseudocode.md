# Solution Guide: Operators & Conditional Statements

Idea and pseudocode for each question. Use this as a plan before writing real Python code.

---

## Part A: Operators

---

### Q1. Mathematical Operators

**Problem.** Given `length = 10` and `width = 5`, print the area and perimeter of a rectangle.

**Idea.** Area is length times width. Perimeter is twice the sum of length and width. Parentheses force the addition to happen before multiplying by 2.

**Pseudocode.**

```
SET length = 10
SET width = 5
SET area = length * width
SET perimeter = 2 * (length + width)
PRINT "Area =", area
PRINT "Perimeter =", perimeter
```

---

### Q2. Arithmetic Operations

**Problem.** Given `a = 12` and `b = 5`, print addition, subtraction, multiplication, float division, integer division, modulus, and exponent.

**Idea.** Each operator does a different job: `/` keeps the decimal, `//` drops the fractional part, `%` gives the remainder, and `**` raises to a power. Print each result with a clear label.

**Pseudocode.**

```
SET a = 12
SET b = 5
PRINT "Addition:", a + b
PRINT "Subtraction:", a - b
PRINT "Multiplication:", a * b
PRINT "Division (float):", a / b
PRINT "Division (integer):", a // b
PRINT "Modulus:", a % b
PRINT "Exponent (a^b):", a ** b
```

---

### Q3. Operator Precedence

**Problem.** Evaluate `10 + 3 * 2 ** 2`, print the result, and explain why.

**Idea.** Python evaluates `**` first, then `*`, then `+`. So the expression becomes `10 + 3 * 4`, then `10 + 12`, which is `22`.

**Pseudocode.**

```
SET result = 10 + 3 * 2 ** 2
    // order: 2 ** 2 = 4, then 3 * 4 = 12, then 10 + 12 = 22
PRINT "Result:", result
PRINT "Explanation: Exponent has the highest precedence, then multiplication, then addition."
```

---

## Part B: Conditional Statements

---

### Q4. Even or Odd

**Problem.** Given `number = 7`, print whether it is even or odd.

**Idea.** A number is even when dividing by 2 leaves remainder `0`. Use `%` to get that remainder, then choose `Even` or `Odd`.

**Pseudocode.**

```
SET number = 7
IF number % 2 == 0 THEN
    PRINT "Even"
ELSE
    PRINT "Odd"
END IF
```

---

### Q5. Maximum of Three Numbers

**Problem.** Given `a = 12`, `b = 45`, and `c = 27`, print the largest number.

**Idea.** Start by assuming `a` is the largest. Replace that choice whenever `b` or `c` is greater.

**Pseudocode.**

```
SET a = 12
SET b = 45
SET c = 27
SET largest = a
IF b > largest THEN
    SET largest = b
END IF
IF c > largest THEN
    SET largest = c
END IF
PRINT "Largest number is", largest
```

---

### Q6. Grading System

**Problem.** Given `marks = 82`, print the grade using bands A (≥90), B (≥75), C (≥50), F (below 50).

**Idea.** Check the highest band first. Once one condition is true, skip the rest so a score like 82 becomes Grade B and does not fall through to Grade C.

**Pseudocode.**

```
SET marks = 82
IF marks >= 90 THEN
    PRINT "Grade A"
ELSE IF marks >= 75 THEN
    PRINT "Grade B"
ELSE IF marks >= 50 THEN
    PRINT "Grade C"
ELSE
    PRINT "Grade F"
END IF
```

---

### Q7. Leap Year Checker

**Problem.** Given `year = 2020`, print whether it is a leap year. Rule: divisible by 4, but not by 100 unless also divisible by 400.

**Idea.** Use `%` for divisibility. A year is a leap year if it is divisible by 400, or divisible by 4 and not by 100.

**Pseudocode.**

```
SET year = 2020
IF year % 400 == 0 OR (year % 4 == 0 AND year % 100 != 0) THEN
    PRINT "Leap Year"
ELSE
    PRINT "Not a Leap Year"
END IF
```

---

### Q8. Simple Calculator

**Problem.** Given `a = 8`, `b = 4`, and `operator = "*"`, perform the matching operation and print the result.

**Idea.** The operator is text. Compare it with `"+"`, `"-"`, `"*"`, and `"/"` and run only the matching calculation.

**Pseudocode.**

```
SET a = 8
SET b = 4
SET operator = "*"
IF operator == "+" THEN
    SET result = a + b
ELSE IF operator == "-" THEN
    SET result = a - b
ELSE IF operator == "*" THEN
    SET result = a * b
ELSE IF operator == "/" THEN
    SET result = a / b
END IF
PRINT "Result =", result
```

---

