# Assignment Objective

## Q1 (MCQ, Easy)

Consider:

```python
def show_welcome():
    print("Welcome to the canteen counter")

show_welcome()
show_welcome()
```

**Options:**
1. Nothing prints because `def` only stores the job
2. The welcome line prints once
3. The welcome line prints twice
4. A `TypeError`, because `show_welcome` needs an argument

**Correct:** 3

**Answer Explanation:**
`define` stores the function. Each call with `()` runs the body, so the print runs twice.

**Why other options are wrong:**
- Option 1: Calls run the body; the definition alone stays quiet.
- Option 2: There are two separate calls.
- Option 4: The function lists no parameters, so no argument is required.

## Q2 (MCQ, Easy)

```python
def greet(name):
    print("Hello " + name)

greet("Meera")
```

What is `name` in the definition, and what is `"Meera"` in the call?

**Options:**
1. Both are arguments
2. `name` is a parameter; `"Meera"` is an argument
3. `name` is an argument; `"Meera"` is a parameter
4. Both are parameters

**Correct:** 2

**Answer Explanation:**
Names in `def greet(name)` are parameters. Values passed at the call, such as `"Meera"`, are arguments.

**Why other options are wrong:**
- Option 1: The definition line holds the parameter name, not an argument.
- Option 3: The roles are reversed.
- Option 4: The call supplies the argument value.

## Q3 (MCQ, Easy)

```python
def doubled(marks):
    return marks * 2

print(doubled(18))
```

**Options:**
1. `18`
2. `36`
3. `None`
4. A `TypeError`

**Correct:** 2

**Answer Explanation:**
`return marks * 2` sends `36` back when `marks` is `18`. The outer `print` shows that value.

**Why other options are wrong:**
- Option 1: The function doubles the input.
- Option 3: `None` appears only when there is no `return` with a value.
- Option 4: Multiplying an integer by `2` is valid.

## Q4 (MCQ, Easy)

```python
def doubled(marks):
    marks * 2

print(doubled(18))
```

**Options:**
1. `36`
2. `18`
3. `None`
4. Nothing prints

**Correct:** 3

**Answer Explanation:**
The multiplication runs, but without `return` the function finishes with `None`. `print` displays `None`.

**Why other options are wrong:**
- Option 1: The result is not sent back to the caller.
- Option 2: The argument is not what gets printed.
- Option 4: `print(doubled(18))` still runs and shows `None`.

## Q5 (MCQ, Moderate)

```python
def calculate_area(length, width):
    return length * width

print(calculate_area(5, 3))
```

**Options:**
1. `8`
2. `15`
3. `16`
4. `(5, 3)`

**Correct:** 2

**Answer Explanation:**
Arguments fill `length` then `width` in order. `5 * 3` is `15`.

**Why other options are wrong:**
- Option 1: That would be addition, not multiplication.
- Option 3: `16` is the perimeter `2 * (5 + 3)`, not the area.
- Option 4: The function returns a number, not a tuple of the inputs.

## Q6 (MCQ, Moderate)

```python
def canteen_bill(plates, price=40):
    return plates * price

print(canteen_bill(2))
print(canteen_bill(2, 55))
```

**Options:**
1. `80` then `110`
2. `40` then `55`
3. `80` then `80`
4. A `TypeError` on the first print

**Correct:** 1

**Answer Explanation:**
The first call uses the default `price=40`, so `2 * 40` is `80`. The second call passes `55`, so `2 * 55` is `110`.

**Why other options are wrong:**
- Option 2: `plates` is still `2` in both calls.
- Option 3: The second call overrides the default price.
- Option 4: `plates` is provided; `price` has a default.

## Q7 (MSQ, Moderate)

```python
def upi_line(payer, amount, receiver):
    return payer + " paid Rs " + str(amount) + " to " + receiver

line = upi_line("Ananya", 250, "Canteen")
```

Which statements are true?

**Options:**
1. `payer`, `amount`, and `receiver` are parameters
2. `"Ananya"`, `250`, and `"Canteen"` are arguments in that order
3. `upi_line("Canteen", 250, "Ananya")` would build the same sentence as the call above
4. `str(amount)` is needed because `amount` is a number and the rest of the pieces are strings

**Correct:** 1, 2, 4

**Answer Explanation:**
Three parameters match three positional arguments. `str` converts the number for concatenation. Swapping argument order swaps the people in the sentence.

**Why other options are wrong:**
- Option 3: The first argument becomes `payer`, so the sentence would start with `"Canteen"`, not `"Ananya"`.

## Q8 (MSQ, Moderate)

```python
def result_status(marks):
    if marks >= 40:
        status = "Pass"
    else:
        status = "Retry"
    return status

print(result_status(40))
print(result_status(39))
```

Which statements are true?

**Options:**
1. The first print is `Pass`
2. The second print is `Retry`
3. `40 >= 40` is true, so the `if` branch runs for the first call
4. The function must print inside the body; `return` cannot send the word back

**Correct:** 1, 2, 3

**Answer Explanation:**
Boundary `40` passes. `39` takes the `else` branch. `return status` hands the chosen word to the caller.

**Why other options are wrong:**
- Option 4: `return` is the usual way to send a value back without printing inside the function.

## Q9 (MSQ, Hard)

```python
def greet_by_hour(current_hour):
    if current_hour < 12:
        return "Good morning"
    elif current_hour < 18:
        return "Good afternoon"
    else:
        return "Good evening"

print(greet_by_hour(1))
print(greet_by_hour(17))
print(greet_by_hour(19))
```

Which statements are true?

**Options:**
1. The three prints are `Good morning`, `Good afternoon`, and `Good evening` in that order
2. For `current_hour` equal to `17`, the `elif` branch runs
3. For `current_hour` equal to `19`, the `else` branch runs
4. All three `return` lines run on every call

**Correct:** 1, 2, 3

**Answer Explanation:**
Only one branch runs per call. `1` is morning, `17` is afternoon, `19` is evening.

**Why other options are wrong:**
- Option 4: The first matching branch ends the function; later branches are skipped.

## Q10 (MSQ, Hard)

```python
def calculate_total_price(amount, tax_rate):
    return amount + amount * tax_rate

def fee_note(marks, passing=40):
    if marks >= passing:
        return "Pass"
    else:
        return "Retry"

print(calculate_total_price(500, 0.18))
print(fee_note(35, 30))
```

Which statements are true?

**Options:**
1. `calculate_total_price(500, 0.18)` prints `590.0`
2. `0.18` means eighteen percent as a decimal rate
3. `fee_note(35, 30)` prints `Pass` because `35 >= 30`
4. `fee_note(35, 30)` uses `passing=40` because `40` is the default

**Correct:** 1, 2, 3

**Answer Explanation:**
`500 + 500 * 0.18` is `590.0`. The second argument `30` overrides the default passing line, so `35` passes.

**Why other options are wrong:**
- Option 4: A second argument replaces the default for that call only.
