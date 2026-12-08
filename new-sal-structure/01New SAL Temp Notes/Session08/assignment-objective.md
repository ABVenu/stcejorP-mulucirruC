# Assignment Objective

## Q1 (MCQ, Easy)

```python
add_10 = lambda x: x + 10
print(add_10(7))
```

**Options:**
1. `7`
2. `10`
3. `17`
4. `None`

**Correct:** 3

**Answer Explanation:**
The lambda returns `x + 10`. When `x` is `7`, the result is `17`.

**Why other options are wrong:**
- Option 1: That is the argument, not the return value.
- Option 2: Ten is added to seven, not returned alone.
- Option 4: A lambda with an expression returns that value, not `None`.

## Q2 (MCQ, Easy)

```python
multiply = lambda x, y: x * y
print(multiply(4, 5))
```

**Options:**
1. `9`
2. `20`
3. `45`
4. A `TypeError`

**Correct:** 2

**Answer Explanation:**
Both arguments are used in the expression `x * y`, so `4 * 5` is `20`.

**Why other options are wrong:**
- Option 1: That would be addition, not multiplication.
- Option 3: `45` would be `9 * 5`, not `4 * 5`.
- Option 4: Two arguments match the two parameters in the lambda.

## Q3 (MCQ, Easy)

```python
square = lambda n: n * n
print(square(6))
```

**Options:**
1. `12`
2. `36`
3. `6`
4. `None`

**Correct:** 2

**Answer Explanation:**
The expression `n * n` with `n = 6` evaluates to `36`.

**Why other options are wrong:**
- Option 1: Doubling would be `n + n`, not squaring.
- Option 3: The argument is not what gets printed.
- Option 4: The lambda returns the expression value.

## Q4 (MCQ, Easy)

```python
def greet():
    return "Hello"

quick = lambda: "Hello"
print(quick())
```

**Options:**
1. The screen shows `Hello` once from `quick()`
2. `quick()` raises an error because lambda cannot return text
3. The screen shows `None`
4. `quick` must be called as `quick("Hello")`

**Correct:** 1

**Answer Explanation:**
A zero-argument lambda can return a string. `quick()` runs the expression and prints `Hello`.

**Why other options are wrong:**
- Option 2: Returning a string from a lambda is valid.
- Option 3: The expression value is returned, not `None`.
- Option 4: No parameter is defined on this lambda.

## Q5 (MCQ, Moderate)

```python
scores = [("Meera", 88), ("Arjun", 72), ("Riya", 91)]
ordered = sorted(scores, key=lambda pair: pair[1])
print(ordered[0][0])
```

**Options:**
1. `Meera`
2. `Arjun`
3. `Riya`
4. `91`

**Correct:** 2

**Answer Explanation:**
Sorting by `pair[1]` orders by score ascending: `72`, then `88`, then `91`. The first name is `Arjun`.

**Why other options are wrong:**
- Option 1: Meera’s score is middle in this sort order.
- Option 3: Riya has the highest score and appears last.
- Option 4: The print uses `[0][0]`, the first name, not a score.

## Q6 (MCQ, Moderate)

```python
nums = [1, 2, 3, 4]
doubled = list(map(lambda x: x * 2, nums))
print(doubled)
```

**Options:**
1. `[1, 2, 3, 4]`
2. `[2, 4, 6, 8]`
3. A map object address only
4. `[1, 4, 9, 16]`

**Correct:** 2

**Answer Explanation:**
`map` applies the lambda to each item; `list(...)` collects `[2, 4, 6, 8]`.

**Why other options are wrong:**
- Option 1: Values are transformed, not copied unchanged.
- Option 3: Wrapping with `list` materializes the results.
- Option 4: That pattern squares each number, not doubles.

## Q7 (MSQ, Moderate)

Which statements about **lambda functions** are true?

**Options:**
1. A lambda is an **anonymous** function defined with the `lambda` keyword
2. A lambda body can contain **only one expression**, not multiple statements
3. You must always write `return` inside a lambda
4. A lambda stored in a variable can be called like `name(arguments)`

**Correct:** 1, 2, 4

**Answer Explanation:**
Lambda is anonymous, single-expression, and callable when assigned to a name. The expression’s value is returned without a `return` keyword.

**Why other options are wrong:**
- Option 3: The expression value is returned automatically; `return` is not used in lambda syntax.

## Q8 (MSQ, Moderate)

```python
d1 = {"Amit": 95, "Rahul": 85, "Arjun": 80}
by_score = sorted(d1.items(), key=lambda x: x[1], reverse=True)
print(by_score[0])
```

Which statements are true?

**Options:**
1. `by_score[0]` is `('Amit', 95)` because `95` is the highest score
2. `key=lambda x: x[1]` tells `sorted` to compare using each pair’s score
3. `sorted(d1)` alone would sort by student names, not by marks
4. `sorted` returns a new **tuple** when the input came from `dict.items()`

**Correct:** 1, 2, 3

**Answer Explanation:**
`items()` yields `(name, score)` pairs. `reverse=True` puts the highest score first. Plain `sorted(d1)` sorts keys (names).

**Why other options are wrong:**
- Option 4: `sorted` always returns a **list**, even when sorting tuples.

## Q9 (MSQ, Hard)

```python
list1 = [1, 2, 3]
list2 = [10, 20, 30]
combined = list(map(lambda x, y: x + y, list1, list2))
print(combined)
```

Which statements are true?

**Options:**
1. The print shows `[11, 22, 33]`
2. `map` can take **more than one** iterable when the function expects multiple arguments
3. Without `list(...)`, `map(...)` is lazy and does not show all results as a plain list
4. `map` keeps only items where a condition is `True`

**Correct:** 1, 2, 3

**Answer Explanation:**
Element-wise addition pairs `1+10`, `2+20`, `3+30`. Multiple iterables and lazy map objects match the lesson.

**Why other options are wrong:**
- Option 4: Keeping items by a yes/no test is **`filter`**, not `map`.

## Q10 (MSQ, Hard)

```python
marks = [5, 10, 15, 20, 25]
in_band = list(filter(lambda x: 10 <= x <= 20, marks))
evens = list(filter(lambda x: x % 2 == 0, [11, 12, 13, 14]))
```

Which statements are true?

**Options:**
1. `in_band` is `[10, 15, 20]` because both `10` and `20` are included
2. `evens` is `[12, 14]`
3. The lambda in `filter` should behave like a **Boolean test** on each item
4. `filter` transforms every item to double its value

**Correct:** 1, 2, 3

**Answer Explanation:**
Inclusive bounds keep `10`, `15`, and `20`. Even test keeps `12` and `14`. Filter selects; it does not map to new values.

**Why other options are wrong:**
- Option 4: Doubling every item would be a **`map`** job.
