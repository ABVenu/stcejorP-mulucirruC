# Python — The Power of Functions

## What You Will Learn in This Lesson

In the previous lesson you stored data in **sets**, **tuples**, and **dictionaries**. You already know how to **decide** with `if` and `else` and how to **repeat** with loops from earlier work.

Those tools are enough to solve a small problem once, from top to bottom. They become tiring when the same job appears again. A greeting line, a rectangle area formula, or a GST total should not be copied and pasted every time the inputs change.

This lesson gives that job a **name**. You will define a function, call it, pass values in, and get a value back.

By the end of this lesson, you will be able to:

- Explain why a function exists: it repeats less and names one job
- Define a function with `def` and **call** it by name
- Tell a **parameter** apart from an **argument**
- Send a result back with `return`
- Pass **more than one** value, and give a parameter a **default**
- Use `if` and `else` inside a function you already know how to write

---

## Why Functions Exist

A program without functions is like a shop that writes the full bill formula on every slip. The formula is the same. Only the plate count changes.

- **Official Definition:** A **function** is a named block of code that performs one job and can be used whenever that job is needed.
- **In Simple Words:** A function is a labelled recipe. You write the steps once, then ask for the recipe by name.
- **Real-Life Example:** The canteen always does “plates × price”. Staff do not invent a new method for every student. They reuse the same job with new numbers.

Copying the same lines has three costs.

- A mistake must be fixed in every copy.
- A reader cannot see the **job**, only a pile of lines.
- A later change, such as adding a small packing charge, must be edited in many places.

A function removes those costs. The job has one home. Each use supplies fresh numbers.

Functions also help in three ways you will see in class:

- **Organization:** The formula lives in one place. If the rule changes, you edit one function instead of many scattered lines.
- **Reusability:** You write the block once and call it whenever the job is needed.
- **Abstraction:** The caller passes simple inputs, such as an email address and subject, without rewriting the hidden steps behind the job.

A teaching example for abstraction is `send_email(recipient, subject, message)`. The real steps to connect to a mail server can stay inside the function. The caller only passes three strings and reads a short confirmation line.

```python
def send_email(recipient, subject, message):  # Three parameters in fixed order
    # Complex delivery logic would live here in a real application
    print("Email sent to", recipient, "with subject", subject, "and message", message)  # Simple stand-in

send_email("amit@example.com", "Hello", "How are you doing today?")  # Caller uses a simple interface
```

**How the code works:**

- The first argument binds to `recipient`, the second to `subject`, the third to `message`.
- Order matters. Swapping arguments swaps the meaning.
- The caller does not need to see every low-level step. That hiding is abstraction.

**Modularity** means splitting one big program into smaller functions, each with one job. One function can read input, another can process it, and another can print the result.

```python
def input_data():  # Job 1: read and typecast a number
    raw = input("Enter a number: ")  # Text from the user
    number = int(raw)  # Convert to integer for maths
    return number, type(number)  # Return two values as one tuple

def process_data(number):  # Job 2: square the number
    return number ** 2  # Send the square back

def output_result(square):  # Job 3: display the answer
    print(f"Square of the number is {square}")  # One clear print line

num, data_type = input_data()  # Unpack the two returned values
print("You entered", num, "and its type is", data_type)  # Confirm what was read
result = process_data(num)  # Run the processing job
output_result(result)  # Run the display job
```

**How the code works:**

- `return number, type(number)` packs two values. The caller unpacks with `num, data_type = ...`.
- Each function has a single responsibility. Fixing the square formula means editing `process_data` only.
- This pattern scales better than one long block that mixes input, maths, and printing.

```mermaid
%%{init: {"flowchart": {"htmlLabels": false, "curve": "basis", "padding": 24, "nodeSpacing": 80, "rankSpacing": 90, "diagramPadding": 48}}}%%
flowchart TD
    A[Same job needed again] --> B{Written as a function?}
    B -->|No| C[Copy the lines]
    C --> D[Fix every copy if the job changes]
    B -->|Yes| E[Call the name with new values]
    E --> F[One definition does the work]
```

The diagram is the whole idea of this lesson. Name the job once. Call that name whenever the job is needed.

---

## Defining a Function with `def`

- **Official Definition:** **`def`** is the keyword that starts a function definition. It is followed by the function name, parentheses, a colon, and an indented body.
- **In Simple Words:** `def` means “I am naming these indented lines.”
- **Real-Life Example:** Writing “Tea recipe” at the top of a card is like `def`. The steps under the title are the body. The card does not make tea until someone follows it.

Rules that keep a definition easy to read:

- The name uses lowercase letters and underscores, such as `canteen_bill`.
- The name should say the job, not a vague word like `do_stuff`.
- The body is indented by four spaces. Python uses that indent to know what belongs inside.
- A definition does not run the job. It only stores the job under that name.

```python
def show_welcome():  # Define a function named show_welcome with no inputs
    print("Welcome to the canteen counter")  # This line runs only when the function is called

def say_hello():  # Another empty-parameter example from class
    return "Hello"  # Return a string when called
```

**How the code works:**

- `def` stores the function. It does not print or return until you call it.
- `say_hello()` returns the string `"Hello"` when you call it with parentheses.

---

## Calling a Function

- **Official Definition:** A **function call** is the use of a function’s name with parentheses, which runs the body of that function.
- **In Simple Words:** The definition is the recipe card. The call is the moment you actually follow the card.
- **Real-Life Example:** The canteen has a written step “shout the token number”. Shouting “Token 14” at the counter is the call. The written step alone does not shout.

```python
def show_welcome():  # Store the welcome job under this name
    print("Welcome to the canteen counter")  # Print one welcome line when called

show_welcome()  # Call the function; parentheses mean "run it now"
show_welcome()  # Call the same job a second time without copying the print
```

**How the code works:**

- The first two lines only define the function.
- `show_welcome()` runs the body once and prints the welcome line.
- The second call runs the same body again.
- You did not copy the `print` line. You reused the name.
- Parentheses are required. Writing `show_welcome` without `()` only points at the function. It does not run it.

Output:

```text
Welcome to the canteen counter
Welcome to the canteen counter
```

Call a function only after its `def` has appeared in the file. Python reads from top to bottom. A call placed above its definition raises `NameError` because the name does not exist yet.

---

## Parameters and Arguments

A function that always prints the same sentence is a small win. Real jobs need fresh data. The marks change. The UPI amount changes. The plate count changes.

- **Official Definition:** A **parameter** is a name listed in the function definition. An **argument** is the actual value supplied at the call.
- **In Simple Words:** The parameter is the blank on the form. The argument is what you write in that blank today.
- **Real-Life Example:** The canteen form has a blank labelled “plates”. That blank is the parameter. When Riya writes `3`, the number `3` is the argument.

```python
def greet(name):  # name is the parameter: a blank for the person's name
    print("Hello " + name)  # Build one greeting line with the argument

greet("Amith")  # Amith is the argument for this call
greet("Arnav")  # Arnav is a different argument for the same parameter
```

**How the code works:**

- `name` has no value on the `def` line. It receives a value only when you call `greet(...)`.
- Each call runs the same `print` pattern with a new name.
- You did not copy the greeting logic twice. You called the function twice.
- This version uses `print` and does not `return` anything. Python still finishes the call with `None` as the result.

| Idea | Where it appears | Example in this program |
|------|------------------|-------------------------|
| Parameter | Inside the parentheses of `def` | `name` |
| Argument | Inside the parentheses of the call | `"Amith"`, `"Arnav"` |
| Body | Indented lines under `def` | The `print` line |

People mix the two words because both sit inside parentheses. If you are **writing** the function, the names are parameters. If you are **using** the function, the values are arguments.

---

## Returning a Result

Printing is for the human at the screen. Often the program itself needs the answer so it can keep working. `return` hands that answer back to the caller.

- **Official Definition:** **`return`** sends a value from the function back to the place where the function was called, and then ends that call.
- **In Simple Words:** `return` is the parcel the function gives back. `print` only shows something. It does not hand a parcel to the next line.
- **Real-Life Example:** A marks clerk can shout “78” across the room, or write 78 on a slip and hand it to you. The slip is `return`. You can file that slip. A shout disappears.

```python
def doubled_marks(marks):  # Define a job that doubles one mark
    doubled = marks * 2  # Work out the doubled value
    return doubled  # Hand the value back to the caller

stored = doubled_marks(36)  # Call the function and keep what it returns
print(stored)  # Print the stored result, which is 72
```

**How the code works:**

- `doubled_marks(36)` runs the body with `marks` equal to `36`.
- `doubled` becomes `72`.
- `return doubled` sends `72` back. That value lands in `stored`.
- `print(stored)` shows `72`. The print is outside the function, so you can see the parcel.
- After `return`, no further line inside that call runs. This function has no line after `return`, so the call simply ends.

A function with no `return` still finishes. Python then hands back a special value called `None`, which means “nothing was sent”.

```python
def doubled_marks(marks):  # Define the same job name again for this example
    doubled = marks * 2  # Calculate 72 when marks is 36, but do not return it
print(doubled_marks(36))  # Print None, because the function sent nothing back
```

**How the code works:**

- The arithmetic runs, then the function ends without `return`.
- The call’s result is `None`.
- `print` shows `None`. Students often think this means the multiplication failed. The multiplication worked. The parcel was never sent.
- If you need the answer later, add `return`.

Use `print` inside a function when the job is “show this message”. Use `return` when the job is “give me a value I can store, test, or pass onward”.

```python
def canteen_total(plates, price):  # Two blanks: how many plates, and the price of one
    total = plates * price  # Multiply to get the bill amount
    return total  # Send the amount back so the caller can keep it

bill = canteen_total(3, 45)  # 3 plates at 45 rupees each
print(bill)  # Print 135
note = "Pay " + str(bill)  # Build a short note from the returned number
print(note)  # Print Pay 135
```

**How the code works:**

- The function returns a number, not a sentence.
- `bill` holds `135`, so later lines can use `bill` again.
- `str(bill)` turns the number into text so it can be joined with `"Pay "`.
- If the function had only printed `135`, the variable `bill` would not exist, and the note could not be built.

---

## More Than One Parameter

Most real jobs need several facts at once. A UPI note needs who paid, how much, and who received it.

- **Official Definition:** A function may list **multiple parameters**, separated by commas. The call must pass arguments in the same order, unless a later topic changes that habit.
- **In Simple Words:** One blank is not enough when the job needs two or three facts. Keep the order the same at the definition and at the call.
- **Real-Life Example:** A payment slip has “From”, “Amount”, and “To”. If you fill those boxes in the wrong order, the note names the wrong person.

Rectangle area and perimeter use two numbers every time. One function per formula keeps the maths in one place.

```python
def calculate_area(length, width):  # Two parameters; names need not match outer variables
    return length * width  # Area formula for a rectangle

def calculate_perimeter(length, width):  # Same two blanks, different job
    return 2 * (length + width)  # Perimeter formula

length = 5  # Centimetres in the example
width = 3  # Centimetres in the example
print(f"Area of rectangle is {calculate_area(length, width)}")  # 15
print(f"Perimeter of rectangle is {calculate_perimeter(length, width)}")  # 16
```

**How the code works:**

- At the call, `length` and `width` from outside are copied into the parameters in order.
- `5 * 3` is `15`. Twice of `5 + 3` is `16`.
- An f-string can call a function inside `{...}` so you print a label and the result together.
- If the formula ever changes, you fix it inside the function, not on every print line.

A later session goes deeper into how functions can take a flexible number of values. In this lesson, you list every parameter yourself and pass one argument for each required parameter.

---

## Default Parameter Values

Some blanks have a usual answer. The canteen tea is ₹40 unless the board says otherwise. A default saves you from repeating that usual answer.

- **Official Definition:** A **default parameter value** is a value written in the definition with `=`. If the call omits that argument, Python uses the default.
- **In Simple Words:** The form already has “40” pencilled in. Leave it, or write over it for one visit.
- **Real-Life Example:** The mess assumes a standard plate. A student who wants the special plate says so. Everyone else stays on the standard price.

```python
def canteen_bill(plates, price=40):  # price defaults to 40 if the call omits it
    total = plates * price  # Use the given price or the default
    return total  # Send the bill back

print(canteen_bill(2))  # Omit price, so price is 40 and the bill is 80
print(canteen_bill(2, 55))  # Pass 55, so the default is not used and the bill is 110
```

**How the code works:**

- `plates` has no default. Every call must pass it.
- `price=40` means “use 40 when this argument is missing”.
- `canteen_bill(2)` binds `plates` to `2` and `price` to `40`.
- `canteen_bill(2, 55)` binds `price` to `55` for that call only. The definition still says `40` for the next call.
- Defaults must come **after** parameters that have no default. `def canteen_bill(price=40, plates)` is a syntax error.

GST on a bill is another two-parameter job: base amount and tax rate as a decimal.

```python
def calculate_total_price(amount, tax_rate):  # amount before tax; tax_rate like 0.18 for 18%
    return amount + amount * tax_rate  # Base plus tax

print(calculate_total_price(500, 0.18))  # 500 + 90 = 590.0
print(calculate_total_price(500, 0.05))  # 500 + 25 = 525.0
```

**How the code works:**

- `0.18` means eighteen percent, not the number `18`.
- The function returns the final price. The caller can print it or store it.
- You can wrap the call in an f-string when you want a full sentence on screen.

---

## Decisions Inside a Function

You already know `if` and `else`. Placing them inside a function means the **decision is part of the named job**. Callers ask for the result. They do not rewrite the rule.

- **Official Definition:** A function body may contain any statements you already know, including `if` and `else`. The condition uses parameters or values computed from them.
- **In Simple Words:** The recipe can say “if the marks are enough, write Pass, otherwise write Retry.”
- **Real-Life Example:** The exam cell does not ask every teacher to remember the pass rule. The cell has one job: look at the marks and return Pass or Retry.

```mermaid
%%{init: {"flowchart": {"htmlLabels": false, "curve": "basis", "padding": 24, "nodeSpacing": 80, "rankSpacing": 90, "diagramPadding": 48}}}%%
flowchart TD
    A[Call result_status with marks] --> B{marks >= 40?}
    B -->|Yes| C[status becomes Pass]
    B -->|No| D[status becomes Retry]
    C --> E[return status]
    D --> E
    E --> F[Caller stores or prints the word]
```

```python
def greet_by_hour(current_hour):  # Hour in 24-hour form, e.g. 1 or 17
    if current_hour < 12:  # Before noon
        return "Good morning"  # Send the morning greeting and end the call
    elif current_hour < 18:  # From noon up to 6 p.m.
        return "Good afternoon"  # Send the afternoon greeting
    else:  # 6 p.m. and later
        return "Good evening"  # Send the evening greeting

print(greet_by_hour(1))  # Morning
print(greet_by_hour(17))  # Afternoon
print(greet_by_hour(19))  # Evening
```

**How the code works:**

- Only one branch runs. The first true condition wins.
- `return` inside a branch ends the function immediately. Later branches are skipped.
- `1 < 12` is true, so the first message is morning.
- `17` is not less than `12` but is less than `18`, so afternoon.
- A real app can read the clock from a module later. Here you pass `current_hour` to test the logic.

```python
def result_status(marks):  # Define a job that turns marks into a word
    if marks >= 40:  # Pass rule you already know how to write
        status = "Pass"  # Choose Pass when the condition is true
    else:  # The marks are below 40
        status = "Retry"  # Choose Retry when the condition is false
    return status  # Send the chosen word back

print(result_status(40))  # Boundary: 40 is Pass
print(result_status(39))  # One mark below the line is Retry
```

**How the code works:**

- Each call starts fresh. The previous call’s `status` does not leak into the next call.
- Exactly one branch runs. Then the function reaches the shared `return`.
- The caller receives a string and prints it. The function does not print.

Output:

```text
Good morning
Good afternoon
Good evening
Pass
Retry
```

You can combine a default with a decision.

```python
def fee_note(marks, passing=40):  # Default pass line is 40
    if marks >= passing:  # Compare with default or override
        return "Pass"  # Meets the line
    else:  # Below the line
        return "Retry"  # Does not meet the line

print(fee_note(38))  # Retry with default 40
print(fee_note(35, 30))  # Pass when the line is 30
```

**How the code works:**

- `fee_note(38)` uses `passing=40` because the second argument was omitted.
- `fee_note(35, 30)` overrides the default. `35 >= 30` is true, so the result is `Pass`.

---

## Activity: Name the Bill

Write a function named `plate_cost` with two parameters, `plates` and `rate`. Return `plates * rate`. Do not print inside the function.

Then run these three lines and write down what you expect before you look:

```python
print(plate_cost(3, 45))  # First check
print(plate_cost(1, 40))  # Second check
print(plate_cost(5, 20))  # Third check
```

**Check your answer:**

- `plate_cost(3, 45)` returns `135`.
- `plate_cost(1, 40)` returns `40`.
- `plate_cost(5, 20)` returns `100`.
- If you see `None`, the function printed the number but did not `return` it.
- If you see an error about arguments, the call and the definition do not have the same number of required values.

A correct definition looks like this:

```python
def plate_cost(plates, rate):  # plates and rate are both required
    total = plates * rate  # Multiply to get the cost
    return total  # Hand the cost back
```

---

## Mistakes That Hide the Result

| What you see | Likely cause | What to change |
|--------------|--------------|----------------|
| Nothing prints | The function was defined but never called | Add a call with parentheses |
| `None` on the screen | The body prints or computes, but there is no `return` | `return` the value you need |
| `TypeError` about missing arguments | A required parameter was not passed | Pass that argument, or give it a default |
| Wrong person or wrong number | Arguments are in a different order from the parameters | Match the order in `def` |
| `NameError` on the call | The call appears above the `def` | Move the definition higher in the file |
| `SyntaxError` near `def` | A default parameter is placed before a required one | Put parameters with defaults last |
| `IndentationError` | The body is not indented | Indent every body line by four spaces |

Read the error from the bottom up until you see your file name. The line number is the first place to look, not a reason to rewrite the whole function.

---

---

## Key Takeaways

- A function exists so you repeat less and so the job has a clear name.
- `def` stores the job. A call with parentheses runs it.
- Parameters are the blanks in the definition. Arguments are the values in the call.
- `return` hands a value back. Without it, the caller receives `None`.
- A function can take several parameters, use a default, and use `if` / `else` inside the body.

In the next session you will look at where a name lives, inside the function or outside it, and at how a function can call itself and still stop. That session builds on the `def`, call, and `return` you used here.

---

## Important Commands, Libraries, and Terminologies

| Term or syntax | What it means in this lesson |
|----------------|------------------------------|
| `function` | A named block that performs one job and can be reused |
| `def` | Keyword that defines a function |
| Function name | The label you call, written in lowercase with underscores |
| Function call | `name(...)`, which runs the body |
| Parameter | Name in the definition that receives a value |
| Argument | Actual value passed in a call |
| `return` | Sends a value back to the caller and ends that call |
| `None` | The result when a function does not return anything |
| Multiple parameters | Several names in `def`, separated by commas, matched by order |
| Default parameter | `name=value` in the definition, used when the call omits that argument |
| Positional order | Arguments fill parameters from left to right |
| Function body | The indented lines that belong to the function |
| `if` / `else` inside a function | A decision that is part of the named job |
| `str(...)` | Turns a number into text so it can be joined into a message |
