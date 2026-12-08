# Solution: Mastering Control Flow – Conditionals & Loops in Python

https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/sal-2026/new-sal-temp-notes/session03/Solution.html?v=20261105d

This solution walks through each question in three parts:

1. **Idea** — what the program has to decide or repeat.
2. **Steps** — the order the program should follow.
3. **Code** — a complete program you can paste into a `.py` file or a notebook cell.

Each program is shown with the sample run, then a second run so every question is tested with at least two inputs.

---

## Part A: Conditional Statements

A conditional runs one block of code when a condition is true, and a different block when it is false. Python writes that with `if`, `elif`, and `else`.

---

### Q1. Positive, Negative or Zero

**Problem.** Read a number and print whether it is positive, negative, or zero.

**Idea.** A number falls into exactly one of three groups. Compare it with `0` and print the matching label.

**Steps.**

1. Read the number and convert it to `int`.
2. If the number is greater than `0`, print `Positive`.
3. If the number is less than `0`, print `Negative`.
4. Otherwise the number is `0`, so print `Zero`.

**Code.**

```python
number = int(input("Enter a number: "))

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")
```

**Sample run.**

```text
Enter a number: 0
Zero
```

**Second test.**

```text
Enter a number: -8
Negative
```

```text
Enter a number: 12
Positive
```

---

### Q2. Age Group Classifier

**Problem.** Read a person’s age and classify them as Child, Teenager, Adult, or Senior.

| Age | Group |
| --- | --- |
| less than 13 | Child |
| 13 to 19 | Teenager |
| 20 to 59 | Adult |
| 60 and above | Senior |

**Idea.** Check the ranges from the youngest group upward. The first true condition decides the group, so later conditions do not need to repeat the lower bound.

**Steps.**

1. Read the age and convert it to `int`.
2. If age is less than 13, print `Child`.
3. Else if age is less than or equal to 19, print `Teenager`.
4. Else if age is less than or equal to 59, print `Adult`.
5. Else print `Senior`.

**Code.**

```python
age = int(input("Enter age: "))

if age < 13:
    print("Child")
elif age <= 19:
    print("Teenager")
elif age <= 59:
    print("Adult")
else:
    print("Senior")
```

**Sample run.**

```text
Enter age: 45
Adult
```

**Second test.**

```text
Enter age: 16
Teenager
```

Boundary checks that confirm the ranges meet correctly:

| Age | Output |
| --- | --- |
| 12 | Child |
| 13 | Teenager |
| 19 | Teenager |
| 20 | Adult |
| 59 | Adult |
| 60 | Senior |

---

### Q3. Vowel or Consonant

**Problem.** Declare a character and print whether it is a vowel or a consonant.

**Idea.** Each vowel has a small letter and a capital letter: `a` and `A`, `e` and `E`, and so on. Use one `if` branch per letter, then `elif` for the next letter, until all ten vowels are covered. The final `else` prints `Consonant` when none of those branches match.

**Steps.**

1. Declare `character = "e"`.
2. If `character` is `a`, print `Vowel`. Else if it is `A`, print `Vowel`. Continue with `elif` for `e`, `E`, `i`, `I`, `o`, `O`, `u`, and `U`, each printing `Vowel` when it matches.
3. If none of those branches match, use `else` and print `Consonant`.

**Code.**

```python
character = "e"

if character == "a":
    print("Vowel")
elif character == "A":
    print("Vowel")
elif character == "e":
    print("Vowel")
elif character == "E":
    print("Vowel")
elif character == "i":
    print("Vowel")
elif character == "I":
    print("Vowel")
elif character == "o":
    print("Vowel")
elif character == "O":
    print("Vowel")
elif character == "u":
    print("Vowel")
elif character == "U":
    print("Vowel")
else:
    print("Consonant")
```

**Sample run.**

```text
Vowel
```

**Second test.**

```text
Consonant
```

```text
Vowel
```

(Use `character = "B"`, then `character = "O"`.)

---

### Q4. Number Divisibility

**Problem.** Declare a number and print whether it is divisible by both 3 and 5.

**Idea.** A number is divisible by another when the remainder is `0`. The `%` operator gives that remainder. Store the two remainders. Use an outer `if` for divisibility by 3, then an inner `if` for divisibility by 5, with `else` branches when a test fails.

**Steps.**

1. Declare `number = 15`.
2. Store `number % 3` in `remainder_three` and `number % 5` in `remainder_five`.
3. If `remainder_three` is `0`, check `remainder_five`. If it is also `0`, print `Divisible by both 3 and 5`. If not, print `Not divisible by both 3 and 5`.
4. If `remainder_three` is not `0`, print `Not divisible by both 3 and 5`.

**Code.**

```python
number = 15
remainder_three = number % 3
remainder_five = number % 5

if remainder_three == 0:
    if remainder_five == 0:
        print("Divisible by both 3 and 5")
    else:
        print("Not divisible by both 3 and 5")
else:
    print("Not divisible by both 3 and 5")
```

**Sample run.**

```text
Divisible by both 3 and 5
```

**Second test.**

```text
Not divisible by both 3 and 5
```

(Use `number = 9`.)

---

## Part B: Loops

A loop repeats a block of code. A `for` loop is a good fit when you know how many times to repeat, often with `range()`. A `while` loop is a good fit when the repetition depends on a changing value, such as stripping digits off a number.

---

### Q5. Sum of Natural Numbers

**Problem.** Read `n` and print the sum of the first `n` natural numbers using a loop.

For `n = 5`, the sum is `1 + 2 + 3 + 4 + 5 = 15`.

**Idea.** Start a total at `0`. Visit each number from `1` through `n` and add it to the total.

**Steps.**

1. Read `n` and convert it to `int`.
2. Set `total = 0`.
3. For each number `i` in `range(1, n + 1)`, add `i` to `total`.
4. Print `Sum =` followed by `total`.

`range(1, n + 1)` stops one before `n + 1`, so the last value added is `n`.

**Code.**

```python
n = int(input("Enter n: "))
total = 0

for i in range(1, n + 1):
    total = total + i

print("Sum =", total)
```

**Trace for n = 5.**

| i | total after adding i |
| --- | --- |
| 1 | 1 |
| 2 | 3 |
| 3 | 6 |
| 4 | 10 |
| 5 | 15 |

**Sample run.**

```text
Enter n: 5
Sum = 15
```

**Second test.**

```text
Enter n: 10
Sum = 55
```

---

### Q6. Multiplication Table

**Problem.** Read a number and print its multiplication table from 1 to 10.

**Idea.** The multiplier runs from 1 to 10. On each pass, multiply the given number by that multiplier and print one line.

**Steps.**

1. Read the number and convert it to `int`.
2. For each `i` in `range(1, 11)`:
   - Compute `product = number * i`.
   - Print `number x i = product`.

**Code.**

```python
number = int(input("Enter a number: "))

for i in range(1, 11):
    product = number * i
    print(number, "x", i, "=", product)
```

**Sample run.**

```text
Enter a number: 6
6 x 1 = 6
6 x 2 = 12
6 x 3 = 18
6 x 4 = 24
6 x 5 = 30
6 x 6 = 36
6 x 7 = 42
6 x 8 = 48
6 x 9 = 54
6 x 10 = 60
```

**Second test.**

```text
Enter a number: 3
3 x 1 = 3
3 x 2 = 6
3 x 3 = 9
3 x 4 = 12
3 x 5 = 15
3 x 6 = 18
3 x 7 = 21
3 x 8 = 24
3 x 9 = 27
3 x 10 = 30
```

---

### Q7. Factorial using Loop

**Problem.** Read `n` and print `n!` using a loop.

`5! = 5 × 4 × 3 × 2 × 1 = 120`. By definition, `0! = 1`.

**Idea.** Start the result at `1`. Multiply it by every integer from `1` through `n`. Starting at `1` also makes `0!` print `1`, because the loop body never runs when `n` is `0`.

**Steps.**

1. Read `n` and convert it to `int`.
2. Set `factorial = 1`.
3. For each `i` in `range(1, n + 1)`, set `factorial = factorial * i`.
4. Print `Factorial =` followed by `factorial`.

**Code.**

```python
n = int(input("Enter n: "))
factorial = 1

for i in range(1, n + 1):
    factorial = factorial * i

print("Factorial =", factorial)
```

**Trace for n = 5.**

| i | factorial after multiplying |
| --- | --- |
| 1 | 1 |
| 2 | 2 |
| 3 | 6 |
| 4 | 24 |
| 5 | 120 |

**Sample run.**

```text
Enter n: 5
Factorial = 120
```

**Second test.**

```text
Enter n: 4
Factorial = 24
```

```text
Enter n: 0
Factorial = 1
```

---

### Q8. Reverse a Number

**Problem.** Read an integer and print its digits in reverse order, using a loop.

For `1234`, the reverse is `4321`.

**Idea.** Take the last digit with `% 10`, attach it to the reversed number, then drop that digit with integer division `// 10`. Repeat until the original number becomes `0`.

**Steps.**

1. Read the number and convert it to `int`.
2. Set `reversed_number = 0`.
3. While `number > 0`:
   - `digit = number % 10`
   - `reversed_number = reversed_number * 10 + digit`
   - `number = number // 10`
4. Print `reversed_number`.

Multiplying the reversed number by 10 shifts its digits one place to the left, which makes room for the next digit.

**Code.**

```python
number = int(input("Enter a number: "))
reversed_number = 0

while number > 0:
    digit = number % 10
    reversed_number = reversed_number * 10 + digit
    number = number // 10

print(reversed_number)
```

**Trace for 1234.**

| number | digit | reversed_number |
| --- | --- | --- |
| 1234 | 4 | 4 |
| 123 | 3 | 43 |
| 12 | 2 | 432 |
| 1 | 1 | 4321 |
| 0 | loop ends | 4321 |

**Sample run.**

```text
Enter a number: 1234
4321
```

**Second test.**

```text
Enter a number: 908
809
```

---

### Q9. Fibonacci Series

**Problem.** Read `n` and print the first `n` Fibonacci numbers.

The series starts `0, 1`. Each later term is the sum of the two terms before it. For `n = 7` the line is `0 1 1 2 3 5 8`.

**Idea.** Keep the last two terms in `a` and `b`. Print `a`, then move the window forward: the old `b` becomes the new `a`, and `a + b` becomes the new `b`.

**Steps.**

1. Read `n` and convert it to `int`.
2. Set `a = 0` and `b = 1`.
3. Repeat `n` times. On each pass, print `a`, then set `a, b = b, a + b`.
4. Put a space after every term except the last one, so the line matches `0 1 1 2 3 5 8` with no extra space at the end.

**Code.**

```python
n = int(input("Enter n: "))
a = 0
b = 1

for i in range(n):
    if i == n - 1:
        print(a)
    else:
        print(a, end=" ")
    a, b = b, a + b
```

`end=" "` keeps the terms on one line. The last term uses a normal `print`, so the line ends after `8` and then moves down.

**Trace for n = 7.**

| Pass | printed | a becomes | b becomes |
| --- | --- | --- | --- |
| 1 | 0 | 1 | 1 |
| 2 | 1 | 1 | 2 |
| 3 | 1 | 2 | 3 |
| 4 | 2 | 3 | 5 |
| 5 | 3 | 5 | 8 |
| 6 | 5 | 8 | 13 |
| 7 | 8 | 13 | 21 |

**Sample run.**

```text
Enter n: 7
0 1 1 2 3 5 8
```

**Second test.**

```text
Enter n: 10
0 1 1 2 3 5 8 13 21 34
```

---

### Q10. Count Digits in a Number

**Problem.** Read an integer and count how many digits it has, using a loop.

`98765` has 5 digits.

**Idea.** Each integer division by 10 removes one digit. Count how many times you can do that before the number becomes `0`. The number `0` itself has one digit, so handle that before the loop.

**Steps.**

1. Read `n` and convert it to `int`.
2. If `n` is negative, use its positive value with `abs` so the sign is not counted as a digit.
3. If `n` is `0`, the count is `1`.
4. Otherwise set `count = 0`, and while `n > 0`:
   - add `1` to `count`
   - set `n = n // 10`
5. Print `Number of digits =` followed by `count`.

**Code.**

```python
n = int(input("Enter n: "))
n = abs(n)
count = 0

if n == 0:
    count = 1
else:
    while n > 0:
        count = count + 1
        n = n // 10

print("Number of digits =", count)
```

**Trace for 98765.**

| n | count |
| --- | --- |
| 98765 | 1 |
| 9876 | 2 |
| 987 | 3 |
| 98 | 4 |
| 9 | 5 |
| 0 | loop ends |

**Sample run.**

```text
Enter n: 98765
Number of digits = 5
```

**Second test.**

```text
Enter n: 100
Number of digits = 3
```

```text
Enter n: 0
Number of digits = 1
```
