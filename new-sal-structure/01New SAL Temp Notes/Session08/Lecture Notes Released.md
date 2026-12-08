# Python — Lambda, Map, and Filter

## What You Will Learn in This Lesson

In the previous session you learned to **name a job** with `def`, pass **arguments**, and send a result back with **return**. That style works well when the logic needs several lines, a clear name, and reuse across the program.

Some jobs are tiny: add ten to a number, pick the score from a pair, or square every item in a list. Writing a full `def` block for each one makes the notebook longer than it needs to be.

This lesson adds three tools that fit those small jobs. **Lambda** writes a one-line function without a separate `def` name. **Map** runs a function on every item in a list-like collection. **Filter** keeps only the items that pass a yes-or-no test.

By the end of this lesson, you will be able to:

- Define a **lambda function**, call it, and use it with more than one argument
- Combine **lambda** with **sorted** to sort data by a custom rule
- Build a **nested lambda** that creates square, cube, and other power functions
- Choose **lambda** versus a normal **def** function for reuse and complexity
- Use **map** to transform iterables, including lazy evaluation and `list(map(...))`
- Use **filter** to extract items that meet a Boolean condition

---

## Lambda Functions — Definition and Syntax

You already know how to create a function with `def`, a name, parameters, and a body. A **lambda function** is another way to create a function in Python, but it is meant for **short, one-line** work.

- **Official Definition:** A **lambda function** is a small **anonymous** function defined with the **lambda** keyword. It can take any number of arguments but has **only one expression**, which is evaluated and returned.
- **In Simple Words:** Anonymous means **without its own name** at the definition site. You still can store it in a variable, but the syntax is one compact line instead of `def` plus `return`.
- **Real-Life Example:** At a chai stall you sometimes say “extra ginger, same as always” without writing a full recipe card. Lambda is that quick recipe when the logic fits on one line.

**Syntax shape:**

```text
lambda arguments : expression
```

- **`lambda`** — keyword that starts the function.
- **Arguments** — one or more names separated by commas, same idea as parameters.
- **Expression** — one piece of logic (not multiple statements). Its value is returned automatically.

```python
lambda x : x + 10  # Take x, add 10, return the result (not stored yet)
```

There is no `return` keyword—the expression value is sent back automatically. Loops, multi-line blocks, and `try` / `except` belong in a normal **`def`** function.

---

## Why Lambda Functions Are Useful

Before writing many lambdas, it helps to know **when** they earn their place next to `def`.

- **Conciseness:** If the whole job is “take a number and add ten,” a lambda keeps that on **one line**. A `def` version needs at least two lines (`def` line and `return` line).
- **Inline use:** Lambda shines as a **throwaway** function — use it once inside another function and do not maintain a separate name. Common partners include **sorted**, **map**, and **filter** (covered later in this lesson).
- **Readability for simple work:** For very small operations, a short lambda next to `sorted` or `map` can keep the main idea in one place. For heavy logic, a named `def` is easier to read.

Lambda is **always single-line**. If the logic grows, switch to `def`.

---

## First Lambda — Add 10 to Any Number

Suppose you have numbers in a list and you want **each number plus ten**. You could loop, or you could define a small function.

**Using lambda:**

```python
add_10 = lambda x : x + 10  # Store a lambda that adds 10 to x
print(add_10(5))  # Call it with 5; prints 15
```

**Same idea with `def`:**

```python
def add_10_def(x):  # Normal function with a clear name
    return x + 10  # Explicit return

print(add_10_def(5))  # Also prints 15
```

Both calls pass **`5`** and print **`15`**. If the rule later needs two steps on separate lines, switch to **`def`**.

---

## Lambda With Multiple Arguments

Lambda is not limited to one argument. You can pass **two or more** names before the colon.

**Multiply two numbers:**

```python
multiply = lambda x, y : x * y  # Two arguments, product as the expression
print(multiply(2, 3))  # Prints 6
```

The expression **`x * y`** is both the logic and the returned value.

---

## Lambda With `sorted` — Sort by Score, Not by Name

You have seen **sorted** on a plain list of numbers. It returns a **new list** in ascending order by default.

```python
l1 = [1, 3, 7, 2, 4, 6]  # Unsorted numbers
print(sorted(l1))  # New list: [1, 2, 3, 4, 6, 7]
```

**Important detail:** `sorted(...)` always returns a **list**, even when the input is a tuple. In a notebook, press **Shift + Tab** inside the brackets after a function name to read parameters such as **iterable**, **key**, and **reverse**.

- **`reverse=False`** — ascending sort (default).
- **`reverse=True`** — descending sort.
- **`key`** — optional function that tells Python **what to sort by** for each item.

**Problem:** Sort students by **score**, not alphabetically by name.

```python
d1 = {  # Name -> score
    "Amit": 95,
    "Rahul": 85,
    "Arjun": 80,
    "Varad": 98,
}
print(sorted(d1))  # Sorts keys (names) only: ['Amit', 'Arjun', 'Rahul', 'Varad']
```

Direct `sorted(d1)` sorts **names**, because dictionary keys are the names.

**Step 1 — turn items into pairs:**

```python
students = list(d1.items())  # List of (name, score) tuples
print(students)
# Example: [('Amit', 95), ('Rahul', 85), ('Arjun', 80), ('Varad', 98)]
```

**Step 2 — sort pairs by score (second item in each tuple):**

```python
by_score = sorted(students, key=lambda x: x[1])  # x is one (name, score) tuple
print(by_score)  # Ascending by score: Arjun, Rahul, Amit, Varad
```

Each **`x`** is one **`(name, score)`** tuple: **`x[1]`** is the score used for ordering.

**Descending by score** (highest first), as in class when **`reverse=True`**:

```python
top_first = sorted(students, key=lambda x: x[1], reverse=True)  # Varad 98 before Amit 95
print(top_first)
```

**How the code works:**

- **`reverse=True`** flips the default ascending order so larger scores appear first.
- **`sorted`** still returns a **new list**; the original **`students`** list is unchanged.

---

## Nested Lambda — A Power Function Factory

Some lambdas return **another lambda**. That pattern builds small **custom functions** from one template.

**Goal:** Create `square` and `cube` functions from one `power_function` template.

```python
power_function = lambda n: lambda x: x ** n  # Outer n fixes the power; inner x is the value

square = power_function(2)  # n is 2: function that squares
cube = power_function(3)  # n is 3: function that cubes

print(f"Square of 4 is {square(4)}")  # 4 ** 2 -> 16
print(f"Cube of 3 is {cube(3)}")  # 3 ** 3 -> 27
```

**`power_function(2)`** fixes **`n = 2`** and returns the inner lambda; **`square(4)`** then sets **`x = 4`** and evaluates **`4 ** 2`**. The same template builds cube, fourth power, and so on.

```mermaid
%%{init: {"flowchart": {"htmlLabels": false, "curve": "basis", "padding": 24, "nodeSpacing": 80, "rankSpacing": 90, "diagramPadding": 48}}}%%
flowchart TD
    A["power_function(2)"] --> B["Outer lambda sets n = 2"]
    B --> C["Returns inner lambda x: x ** n"]
    C --> D["square(4) sets x = 4"]
    D --> E["Evaluates 4 ** 2 → 16"]
```

**Activity:** Create **`fourth = power_function(4)`** and print **`fourth(2)`**. The expected result is **`16`**.

---

## When to Use Lambda Versus a Normal Function

Lambda is not a replacement for every function. Use the right tool for **reuse** and **complexity**.

| Situation | Better choice | Reason |
|-----------|---------------|--------|
| Logic used many times across the file | **`def`** | Named functions are easier to find and test |
| Multi-line steps, loops, or `try` / `except` | **`def`** | Lambda allows only **one expression** |
| You want a **docstring** to explain behavior | **`def`** | Lambdas cannot carry a docstring block |
| One-line rule inside `sorted`, `map`, or `filter` | **lambda** | Keeps the custom rule next to the call |
| Simple math on one or two arguments once | **lambda** | Less boilerplate than `def` + `return` |

**Key differences to remember:**

- **Lambda:** anonymous syntax, **single expression**, no full statement block.
- **`def`:** named, **multiple statements**, error handling, documentation, and easier maintenance.

**Rule of thumb:** Lambda for **short and simple** operations, especially as a **key** or **argument** to another function. **`def`** when the logic is **complex** or you will **reuse** the function often.

**Documentation with a normal function:** A **`def`** block can include a **docstring**—a short explanation string right under the function name. That text helps future readers understand the job without reading every line.

```python
def adjust_score(x):  # Named function you expect to reuse
    """Add 10 to x, then square the result."""  # Docstring explains the job
    x = x + 10  # First step in plain statements
    x = x ** 2  # Second step; impossible to express as one lambda expression
    return x  # Send the final value back

print(adjust_score(5))  # (5 + 10) ** 2 -> 225
```

**How the code works:**

- The docstring sits inside triple quotes and documents intent; lambda has no equivalent slot.
- Two assignment steps show why **maintainability** favors **`def`** when logic grows.
- Lambda cannot host **`try` / `except`** or multiple statements the way this example does.

---

## Map Functions — Apply a Function to Every Item

After lambda, the next built-in partner is **map**. It takes a function and an **iterable** (such as a list) and applies the function to **each element**.

- **Official Definition:** **`map(function, iterable, ...)`** applies the given function to every item of the iterable and returns a **map object** (an iterator).
- **In Simple Words:** Map is a conveyor belt: every item passes through the same machine (your function), and you collect the outputs.
- **Real-Life Example:** Every exam sheet in a stack gets the same “add grace marks” rule applied once.

**Syntax:**

```text
map(function, iterable)
```

You may pass **more than one iterable** when the function expects multiple arguments (shown later).

---

## Lazy Evaluation and `list(map(...))`

Map does **not** always compute all results the moment you call it. It often **remembers the plan** and waits until you ask for values.

- This behavior is called **lazy evaluation** (sometimes described as lazy execution).
- The return value is a **map object**, not a plain list.
- To see all results at once, wrap with **`list(...)`**.

Think of map as accepting the recipe first and cooking only when you ask for the plate. Calling **`map`** stores **what** to do and **where** to do it; **`list(...)`** is the moment you insist on seeing every transformed item.

**Square every number in a list:**

```python
numbers = [1, 2, 3, 4]  # Iterable of integers
squared_map = map(lambda x: x * x, numbers)  # Plan: square each item; not all computed yet
print(squared_map)  # Map object at some memory address
print(list(squared_map))  # Now compute: [1, 4, 9, 16]
```

Wrap with **`list(...)`** when you need every squared value visible at once.

---

## Map With User Input — Split Strings, Then `int`

When input arrives as **one string** of numbers separated by spaces, you split first, then map **`int`** on each piece.

```python
raw = input("Enter numbers separated by space: ")  # User types: 1 2 3 4 5
parts = raw.split()  # Split on whitespace -> list of strings
print(parts)  # ['1', '2', '3', '4', '5']

nums = list(map(int, parts))  # Apply int to each string fragment
print(nums)  # [1, 2, 3, 4, 5]
```

Use **`split(",")`** when the prompt asks for commas. After **`list(map(int, parts))`**, you can chain **`list(map(lambda x: x * x, nums))`** to square the same input.

**How the code works:**

- **`input`** returns one string; **`split`** breaks it into a list of smaller strings.
- **`map(int, ...)`** is the pattern from class: apply **`int`** to each fragment without a manual loop.
- Combining **`map`** with **`lambda`** reuses the same list for a second transformation.

---

## More Map Examples

### Uppercase and capitalize on words

```python
words = ["hello", "world", "python"]  # List of strings
uppered = list(map(str.upper, words))  # Built-in str.upper on each word
print(uppered)  # ['HELLO', 'WORLD', 'PYTHON']

capitalized = list(map(str.capitalize, words))  # First letter upper, rest lower
print(capitalized)  # ['Hello', 'World', 'Python']
```

### Add two lists element-wise

```python
list1 = [1, 2, 3]  # First sequence
list2 = [4, 5, 6]  # Second sequence, same length
added = list(map(lambda x, y: x + y, list1, list2))  # Pair items from both lists
print(added)  # [5, 7, 9] because 1+4, 2+5, 3+6
```

### Length of each name

```python
names = ["Amit", "Rajendra", "Aryan"]  # Names of different lengths
lengths = list(map(len, names))  # len applied to each string
print(lengths)  # [4, 8, 5]
```

### Celsius to Fahrenheit with a user-defined function

```python
def c_to_f(temp):  # User-defined converter
    return (temp * 9 / 5) + 32  # Standard C -> F formula

celsius = [0, 20, 30, 40]  # Temperatures in Celsius
fahrenheit = list(map(c_to_f, celsius))  # Map the function over the list
print(fahrenheit)  # [32.0, 68.0, 86.0, 104.0]
```

### Label each number odd or even

```python
numbers = [1, 2, 3, 4, 5]  # Mixed parity
labels = list(map(
    lambda x: "even" if x % 2 == 0 else "odd",  # Ternary expression in one line
    numbers,
))
print(labels)  # ['odd', 'even', 'odd', 'even', 'odd']
```

**Activity:** Build a list of five integers and use **`map`** with a lambda to **double** each value; print the resulting list.

---

## Filter Functions — Keep What Passes a Test

**Filter** is the cousin of map. Instead of transforming every item, it **keeps** items where a function returns a **true** value.

- **Official Definition:** **`filter(function, iterable)`** extracts elements from the iterable for which the function returns **True**.
- **In Simple Words:** Filter is a sieve: only items that pass the condition fall through.
- **Real-Life Example:** From a class attendance sheet, keep only rows where “present” is marked yes.

**Syntax** matches map: **function first**, **iterable second**. The function should behave like a **yes/no test** (Boolean).

Like map, filter returns an iterator and uses **lazy evaluation**. Use **`list(filter(...))`** to materialize results.

**Common filter jobs you will see again:**

- Keep **even** or **odd** numbers from a numeric list.
- Drop **empty** strings, or strings that are blank after **`strip`**.
- Keep values inside a **numeric range**, such as marks between two cutoffs.
- Keep **dictionaries** in a list when a field passes a rule, such as **`score > 70`**.

The function you pass should return a **Boolean**. Filter keeps the item when that Boolean is **True**.

---

## Filter Even Numbers

```python
list1 = [20, 10, 11, 12, 13, 14, 15]  # Mixed numbers
evens = list(filter(lambda x: x % 2 == 0, list1))  # Keep divisible by 2
print(evens)  # [20, 10, 12, 14]
```

**How the code works:**

- **`x % 2 == 0`** is **True** for even values; filter keeps those elements only.
- Order in the output follows the original list order among kept items.

---

## Filter Non-Empty Strings (and Handle Spaces)

```python
strings = ["hello", "", "world", "", "", "python"]  # Some empty strings
non_empty = list(filter(lambda x: len(x) > 0, strings))  # Length test
print(non_empty)  # ['hello', 'world', 'python']
```

A string that contains **only a space** has length greater than zero, so it would **pass** `len(x) > 0` even though it looks blank.

**Fix with `strip`:**

```python
strings = ["hello", "", " ", "world", "python"]  # Includes a space-only entry
non_empty = list(filter(lambda x: len(x.strip()) > 0, strings))  # Strip then test
print(non_empty)  # ['hello', 'world', 'python']
```

**How the code works:**

- **`strip`** removes spaces at the ends; a space-only string becomes empty and fails the length test.
- This pattern is safer than **`len(x) > 0`** when users type accidental spaces.

---

## Filter Numbers in a Range (Inclusive)

Keep values **from 10 through 20 inclusive**:

```python
numbers = [5, 10, 15, 20, 25, 30]  # Wider range
in_range = list(filter(lambda x: 10 <= x <= 20, numbers))  # Inclusive bounds
print(in_range)  # [10, 15, 20]
```

---

## Filter List of Dictionaries — Passing Score

Work with a **list of dictionaries**, each describing one student:

```python
students = [  # List of dicts with name and score keys
    {"name": "Amit", "score": 90},
    {"name": "Ashish", "score": 85},
    {"name": "Arjun", "score": 68},
    {"name": "Charlie", "score": 55},
]

pass_students = list(
    filter(lambda student: student["score"] > 70, students)  # Keep score above 70
)
print(pass_students)
# [{'name': 'Amit', 'score': 90}, {'name': 'Ashish', 'score': 85}]
```

**How the code works:**

- Each **`student`** is one dictionary; **`student["score"]`** reads the marks field.
- Filter returns **whole dictionaries** that pass the test, not just the scores.
- **Arjun** and **Charlie** drop out because **`68`** and **`55`** are not greater than **`70`**.

**Activity:** Change the condition to **`>= 85`** on the same list and count how many dictionaries remain.

---

## Map Versus Filter — Quick Comparison

| Tool | What it does | Typical lambda result | Output size |
|------|----------------|----------------------|-------------|
| **map** | Applies a function to **every** item | Any value (number, string, etc.) | Same length as input (for one iterable) |
| **filter** | Keeps items where test is **True** | **True** or **False** | Same or **smaller** than input |

Both return iterators until you wrap with **`list`**. Both support lazy evaluation.

---

## Key Takeaways

- **Lambda** defines a one-expression anonymous function with the **`lambda`** keyword; use it for short rules, especially inside **`sorted`**, **map**, and **filter**.
- **`sorted(iterable, key=...)`** lets you sort by a custom field; pairs from **`dict.items()`** plus **`key=lambda x: x[1]`** sort by score.
- **Nested lambda** can factory-build related functions such as square and cube from **`power_function(n)`**.
- **`map`** transforms each element; **`filter`** selects elements that pass a Boolean test; both often need **`list(...)`** to see all results.
- Prefer **`def`** when logic is multi-line, reused heavily, or needs documentation and error handling.

These ideas connect directly to everyday data work: cleaning input strings, converting types, sorting records, and keeping rows that meet a rule. Pipelines that combine **`map`** and **`filter`** appear often when you process lists in later topics.

---

## Important Commands, Libraries, and Terminologies

| Term / syntax | Meaning |
|---------------|---------|
| **`lambda args : expr`** | One-line anonymous function; expression value is returned |
| **Anonymous function** | Function without a `def` name at the point of creation |
| **Expression** | Single evaluable piece of logic (not a full multi-line block) |
| **`sorted(iterable, key=None, reverse=False)`** | New sorted **list**; optional **`key`** function per item |
| **`dict.items()`** | Pairs **`(key, value)`** suitable for sorting by value |
| **`map(func, iterable, ...)`** | Apply **`func`** to each item; returns **map object** |
| **`filter(func, iterable)`** | Keep items where **`func(item)`** is true; returns filter object |
| **Iterable** | Object you can loop over (list, tuple, dict keys, etc.) |
| **Lazy evaluation** | Iterator computes on demand when you consume it |
| **`list(...)`** | Materialize map/filter results into a plain list |
| **`str.split()`** | Split a string into a list (default: whitespace) |
| **`int(...)`** | Convert a string to an integer |
| **`str.upper` / `str.capitalize`** | String transforms usable with **map** |
| **`len(x)`** | Length of a string or collection |
| **`x.strip()`** | Remove leading/trailing spaces from a string |
| **`x ** n`** | Raise **`x`** to power **`n`** |
| **`x % 2 == 0`** | True when **`x`** is even |
| **Shift + Tab** | Notebook shortcut to peek at function documentation |
| **Boolean test** | Expression that is True or False; required mindset for **filter** |
| **`def` vs lambda** | Named multi-line functions versus single-line throwaway functions |
