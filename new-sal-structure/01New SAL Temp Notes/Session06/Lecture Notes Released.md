# Python — Sets, Tuples & Dictionaries

## What You Will Learn in This Lesson

In the previous lesson you worked with **strings** and **lists**. You saw that text stays fixed once created, while a list can grow and change in place.

Real programs also need a **fixed row** you must not edit by mistake, a **bag of unique values** with no duplicates, and a **labelled lookup** where names mean more than `0`, `1`, and `2`.

This lesson covers **sets**, **tuples**, and **dictionaries**. You will still use lists as you already know them. List methods are not repeated here.

By the end of this lesson, you will be able to:

- Explain **mutable** versus **immutable** and pick the right collection for the job
- Build a **set**, test membership, add and remove values, and use **union**, **intersection**, and **difference**
- Create a **tuple**, read it by index, slice it, pack and unpack values, and write a **one-item tuple** with a comma
- Store **key–value pairs** in a **dictionary**, read and update them, and use **get**, **keys**, **values**, **items**, and **update**
- Convert among **list**, **tuple**, and **set** when you need uniqueness, order, or labels

---

## Mutable and Immutable — Why It Matters

Before sets and tuples, it helps to name two ideas you already touched with strings and lists.

- **Official Definition:** A **mutable** object is one whose **internal state can change** after it is created. You can add, remove, or replace parts without making a brand-new object with the same name.
- **In Simple Words:** Mutable means “you may edit this later.” Immutable means “treat this as locked.”
- **Real-Life Example:** Your name on a **Facebook profile** can be updated when you change settings. That record is **mutable** from the app’s point of view. A **printed line on an ATM slip** showing your card number should not be editable on screen—treating it as **immutable** protects you from tampering.

| Type you know | Mutable? | Quick reason |
|---------------|----------|--------------|
| **String** | No | You build a **new** string with methods; the old text does not change inside itself |
| **List** | Yes | `append`, `insert`, and item assignment edit the same list |

**Perspective matters.** A **discount tag** on a shopping app should behave like **immutable** data on the customer’s screen. **Date filters** on the same app are **mutable** because the user is meant to change them.

---

## Sets — Unique Values Without Order

You already store many values in a **list** with square brackets. Lists allow **duplicates** and a fixed **order** with indexes `0`, `1`, `2`, …

- **Official Definition:** A **set** is an **unordered** collection of **unique** values. Duplicates are dropped automatically.
- **In Simple Words:** A set is like a bag of distinct tokens. You care that each value appears once, not which seat it sits in.
- **Real-Life Example:** A list of roll calls might repeat a name by mistake. A set of roll numbers keeps **one entry per student**.

### How to declare a set

Use **curly braces** with comma-separated values:

```python
s = {1, 3, 5, 1, 2, 2}  # Curly braces build a set; duplicates are ignored
print(s)  # Only unique values remain; order is not guaranteed
```

**How the code works:**

- `1` and `2` were typed more than once. The set keeps a single `1` and a single `2`.
- Output order can look sorted for small integers on your machine, but **order is not part of the set’s promise**.
- With mixed values such as `11`, `67`, `10`, `45`, the display order can look random. That is normal.

**Empty set:** use `set()`, not `{}`. An empty `{}` creates an empty **dictionary**, not a set.

### Unordered means no indexing or slicing

- **Official Definition:** Because a set has **no defined order**, there is **no index** `0`, `1`, `2` and **no slicing** like a list or string.
- **In Simple Words:** You cannot ask “give me the third item” on a set. You can only ask “is this value inside?”
- **Real-Life Example:** A raffle drum mixes tickets. You care whether your number is in the drum, not which ticket sits on top.

**Trade-off:** Skipping order saves work inside the structure, so membership tests can be **fast** when the collection grows.

### Membership test

```python
s = {2, 3, 5, 6, 7, 8, 9, 10, 11, 32, 33, 45, 67}  # A set of many integers
print(67 in s)  # True when 67 is present
print(68 in s)  # False when 68 is missing
```

**How the code works:**

- `in` checks presence. It does not return a position, because there is no position.
- The result is a Boolean you can use in `if` conditions later.

### Remove duplicates from a list

```python
nums = [1, 2, 1, 1, 1, 3, 3, 3]  # A list with repeated values
unique_nums = list(set(nums))  # Set drops duplicates; list() brings back a list
print(unique_nums)  # Each value appears once; order may change
```

**How the code works:**

- `set(nums)` reads the list once and keeps unique values.
- `list(...)` wraps the set back into a list when you need indexing again.
- If order must stay exactly as first seen, you would use a different pattern. For many tasks, a set is enough.

### `set(...)`, loops, `add`, `remove`, and `discard`

Build a set from any iterable, then walk it without indexes:

```python
fruits = set(("apple", "cherry", "banana"))  # Tuple in; set of unique strings out
for item in fruits:  # No indexing; each fruit prints once
    print(item)
```

### Changing a set

```python
s = {2, 3, 5, 6, 7, 8, 9, 10, 11, 32, 33, 45, 67}  # Starting set
s.add(99)  # Insert one new value
print(s)  # 99 appears somewhere; 45 may still look “last” on your screen
```

**How the code works:**

- `add` puts one value in the set if it was missing.
- Position is not chosen by you. That proves the collection is unordered.

```python
t = {"apple", "cherry", "banana"}  # Three fruits
t.remove("apple")  # Delete apple; error if apple is not there
print(t)  # apple is gone
t.discard("banana")  # Delete banana if present; no error if missing
t.discard("banana")  # Safe second call; nothing happens
```

**How the code works:**

- `remove` raises **KeyError** when the value is absent. It tells you the delete failed.
- `discard` tries to remove and **stays quiet** if the value was already gone.
- Use `remove` when a missing value should be treated as a bug. Use `discard` when absence is fine.

### Union, intersection, and difference

When two groups overlap, set operators name the overlap clearly.

- **Official Definition:** **Union** is all values from both sets. **Intersection** is values in both. **Difference** is values in the first set but not the second.
- **In Simple Words:** Union is “everyone together.” Intersection is “only the common ones.” Difference is “only from the first group.”
- **Real-Life Example:** Students in **canteen duty** and **library duty** might share one name. Intersection finds that shared name. Difference finds canteen-only names.

```python
canteen = {"Meera", "Riya", "Arjun"}  # Names on canteen duty
library = {"Meera", "Kiran"}  # Names on library duty
print(canteen | library)  # Union: all distinct names from both
print(canteen & library)  # Intersection: Meera
print(canteen - library)  # Difference: Riya and Arjun only
```

**How the code works:**

- `|` is union. Duplicates such as `Meera` appear once.
- `&` keeps only names in both sets.
- `-` keeps names in `canteen` that are not in `library`.

---

## Tuples — Ordered and Immutable

Lists and tuples both keep **order** and allow **indexing** and **slicing**. The big change is edit rights.

- **Official Definition:** A **tuple** is an **ordered**, **immutable** sequence of values, usually written in **round brackets**.
- **In Simple Words:** A tuple is a fixed pack. You read it by position, but you do not rewrite a slot in place.
- **Real-Life Example:** **Exam marks** published for review should not be edited accidentally. Storing them as a tuple signals “read only.”

### Syntax reminder

| Collection | Brackets |
|------------|----------|
| List | `[ ]` square |
| Set | `{ }` curly with values only |
| Tuple | `( )` round |
| Dictionary | `{ }` curly with `key: value` pairs |

```python
t = (1, 2, 6, 7)  # A tuple of four integers
print(type(t))  # class tuple
print(t)  # Order is kept; duplicates are allowed if you type them
```

**How the code works:**

- Round brackets build a tuple when commas separate values.
- `type(t)` confirms `tuple`, not `list`.
- Immutability means `t[2] = 9` would raise **TypeError**.

Tuples allow **duplicate** values; sets do not. Pick uniqueness or fixed order first.

### Merge two tuples

```python
t = (1, 2, 6, 7)  # First pack
t1 = (7, 6, 5)  # Second pack
t3 = t + t1  # Concatenation builds a new tuple
print(t3)  # Order follows t then t1
```

**How the code works:**

- `+` on tuples creates a **new** tuple. Original tuples stay unchanged.
- Order is defined: first tuple, then second.

### Indexing and slicing (same rules as lists)

```python
t3 = (1, 2, 6, 7, 7, 6, 5)  # Combined tuple from the example above
print(t3[:])  # Full copy as a slice
print(t3[::-1])  # Reverse order
print(t3[::2])  # Every second item starting at index 0
```

**How the code works:**

- `[:]` walks from start to end with step `1`.
- `[::-1]` uses step `-1` to walk backwards.
- `[::2]` picks indexes `0`, `2`, `4`, … which can be described as “every other item” from the start.

### One-item tuple — the comma rule

```python
not_a_tuple = (78)  # Parentheses alone: this is just the integer 78
one_item = (78,)  # Trailing comma makes a one-item tuple
print(type(not_a_tuple))  # class int
print(type(one_item))  # class tuple
```

**How the code works:**

- Without a comma, Python treats `(78)` as grouping around a number.
- The comma after `78` tells Python you mean a tuple with one slot.

### Packing and unpacking

**Packing** means putting several values into one tuple at once. **Unpacking** assigns them to separate names in order.

```python
def token_bill(count_price):  # count_price is a tuple of two numbers
    count, price = count_price  # Unpack into two names
    return count * price  # Multiply after unpacking

pair = (3, 40)  # Pack: three tokens at forty rupees each
print(token_bill(pair))  # 120
```

**How the code works:**

- `pair` holds two values in fixed order.
- `count, price = count_price` maps left names to right positions.
- `token_bill((3, 40))` unpacks to `3` and `40`, then returns `120`.

### When you must edit — convert to list

```python
fixed = (10, 20, 30)  # Immutable tuple
editable = list(fixed)  # New list with the same order
editable[1] = 25  # Lists allow in-place change
print(editable)  # 10, 25, 30
```

**How the code works:**

- `list(fixed)` copies values into a mutable list.
- Change the list when business rules allow edits. Keep the tuple when you want a read-only snapshot.

---

## Dictionaries — Key–Value Pairs

Indexes `0`, `1`, `2` work, but they do not tell you **what** each slot means.

- **Official Definition:** A **dictionary** is an **ordered** collection of **key–value pairs**. Each **key** maps to one **value**. Keys act like custom indexes.
- **In Simple Words:** A dictionary is a labelled notebook. You look up `"ball"` and read `"football"`, not “item at zero.”
- **Real-Life Example:** A sports bag list might use `0` for football and `1` for bat. Keys `"football"`, `"cricket"`, and `"badminton"` are easier to remember than raw numbers.

- **Changeable** entries; **unique keys** (repeating a key overwrites); **values may repeat**.

```python
gear = {  # Curly braces with key: value pairs
    "ball": "football",  # Key ball maps to football
    "cricket": "bat",  # Key cricket maps to bat
    "badminton": "shuttle",  # Key badminton maps to shuttle
}
print(gear["ball"])  # football
print(gear["cricket"])  # bat
```

**How the code works:**

- The colon separates key on the left from value on the right.
- Commas separate pairs.
- `gear["ball"]` uses the key like an index.

### Overwriting a key

```python
gear["ball"] = "basketball"  # Same key, new value
print(gear["ball"])  # basketball replaces football
```

**How the code works:**

- The key `"ball"` still exists once.
- The old value is replaced, not stacked.

### Nested values — employee data

```python
data_of_employee = {  # Dictionary with list values
    "name": ["Ram", "Shyam", "Ghanshyam"],  # List under key name
    "roll_number": [1, 2, 3],  # Parallel list of roll numbers
}
print(data_of_employee["name"])  # Full name list
print(data_of_employee["name"][0])  # Ram at index 0 inside the list
print(data_of_employee["name"][1])  # Shyam at index 1
```

**How the code works:**

- A dictionary value can be **any** object, including a list.
- `["name"][1]` first picks the list, then index `1`.
- Keys give meaning; lists inside keep order.

### Car record example

```python
car = {  # One car described by several keys
    "brand": "Ford",  # Single string value
    "model": "Mustang",  # Single string value
    "year": 1965,  # Integer year
    "colors": ["red", "white", "blue"],  # List of color options
}
print(car["brand"])  # Ford
print(car["colors"])  # Full color list
```

**How the code works:**

- Mix simple values and lists in one dictionary.
- `car["colors"]` returns the whole list when a customer asks for options.

### Length and looping

`len(data_of_employee)` counts **keys** (here `2`). `len(data_of_employee["name"])` counts list items (`3`). To print each name with `range`, use `for i in range(len(names)): print(names[i])`.

### Update a value

```python
car["colors"][0] = "yellow"  # Change first color in the list
print(car["colors"])  # yellow, white, blue
```

**How the code works:**

- The key `"colors"` still points to the same list object.
- Index `0` inside that list changes from `red` to `yellow`.

### Remove entries — `pop`, `popitem`, `clear`

```python
removed_colors = car.pop("colors")  # Remove key colors; return its list
print(removed_colors)  # The list that was stored
print(car)  # Dictionary without colors key

last_pair = car.popitem()  # Remove and return one arbitrary key-value pair
print(last_pair)  # Tuple like ('year', 1965) depending on order
print(car)  # Smaller dictionary

car.clear()  # Drop all pairs
print(car)  # {}
```

**How the code works:**

- `pop("colors")` needs the **key name**. It returns the value that was removed.
- `popitem()` removes one pair when you do not want to name the key first.
- `clear()` empties the whole dictionary.

### `get`, `keys`, `values`, `items`

```python
car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1965,
    "colors": ["yellow", "white", "blue"],
}
print(car.get("colors"))  # Same idea as car["colors"] when key exists
print(car.get("mileage", "unknown"))  # Safe default when key is missing
print(list(car.keys()))  # All keys
print(list(car.values()))  # All values
print(list(car.items()))  # Pairs as tuples
```

**How the code works:**

- `get` avoids **KeyError** when you supply a default for missing keys.
- `keys`, `values`, and `items` are views you often wrap in `list(...)` for printing.
- `items` is useful in loops: `for key, value in car.items():`.

### Merge with `update`

```python
science_marks = {"Science": 88, "English": 90}  # First report card slice
science_marks.update({"Science": 90, "Math": 85})  # Refresh Science; add Math
print(science_marks)  # Science becomes 90; English stays 90; Math added
```

**How the code works:**

- `update` accepts another dictionary.
- Existing keys get new values. New keys are inserted.

---

## Converting Among List, Tuple, and Set

You are not locked into one shape. Convert when the task changes.

```python
my_list = [1, 2, 4, 6, 6, 9, 5]  # List with a duplicate 6
my_tuple = tuple(my_list)  # Tuple keeps order and duplicates
my_set = set(my_list)  # Set drops duplicate 6
back_to_list = list(my_set)  # List again, unique values only
print(my_tuple)  # Same order as my_list
print(my_set)  # No duplicate 6
print(back_to_list)  # Unique values; order not guaranteed from set
```

**How the code works:**

- `tuple(...)` and `set(...)` accept any iterable, including a list.
- `list(...)` copies a set or tuple into a list when you need mutability or indexing.
- Do not name a variable `list`; use names like `scores_list` so you do not hide the built-in type.

---

## Choosing List, Tuple, Set, or Dictionary

| Need | Prefer |
|------|--------|
| Ordered row you will edit | **List** |
| Ordered row that must stay fixed | **Tuple** |
| Unique values, fast membership, order not important | **Set** |
| Labels and structured records | **Dictionary** |

### Fee desk walk — one story, four tools

Imagine a college fee desk for one day.

```python
receipt_line = ("Riya", 8000)  # Tuple: name and amount frozen for the slip
student_ids = {101, 102, 103, 102}  # Set: unique IDs who paid today
fee_detail = {  # Dictionary: labelled fields for the desk screen
    "name": "Riya",
    "course": "BSc",
    "paid": 8000,
}
print(receipt_line[0])  # Read-only name from tuple
print(len(student_ids))  # 3 after duplicate 102 drops
print(fee_detail.get("paid"))  # Labelled lookup
```

**Quick check:** Which type fits a daily-edited canteen menu, unique fest tokens, and a labelled UPI row like `{"status": "success", "amount": 250}`?

---

## Key Takeaways

- **Mutable** objects can change in place; **immutable** objects such as strings and tuples should be copied or converted before you edit.
- **Sets** store **unique** values in **no fixed order**. Use `in`, `add`, `remove` or `discard`, and `|`, `&`, `-` for combining groups.
- **Tuples** keep **order** and allow **indexing** and **slicing**, but not in-place item assignment. Use `(value,)` for a one-item tuple and unpack with `a, b = pair`.
- **Dictionaries** map **unique keys** to values, support nested lists, and expose `get`, `keys`, `values`, `items`, `update`, `pop`, `popitem`, and `clear`.
- Convert among **list**, **tuple**, and **set** when you need editing, fixed snapshots, or uniqueness.

---

## Important Commands, Libraries, and Terminologies

| Term or syntax | What it means in this lesson |
|----------------|------------------------------|
| Mutable | Object whose contents can change after creation |
| Immutable | Object whose slots cannot be changed in place |
| Set `{a, b}` | Unordered unique values; use `set()` when empty |
| `x in s` | True if value is in the set |
| `s.add(x)` | Insert one value |
| `s.remove(x)` | Delete value; error if missing |
| `s.discard(x)` | Delete value; no error if missing |
| `a \| b`, `a & b`, `a - b` | Union, intersection, difference |
| Tuple `(a, b)` | Ordered immutable sequence |
| `(x,)` | One-item tuple; comma required |
| Packing / unpacking | Build a tuple of values; assign to multiple names |
| Dict `{key: value}` | Labelled lookup with unique keys |
| `d[key]` / `d.get(key, default)` | Read value; `get` avoids error on missing key |
| `len(d)` | Number of keys at top level |
| `d.update(other)` | Merge or overwrite keys from another mapping |
| `d.pop(key)` | Remove a key and return its value |
| `d.popitem()` | Remove and return one key–value pair |
| `d.clear()` | Empty the dictionary |
| `d.keys()` / `values()` / `items()` | Views of keys, values, or pairs |
