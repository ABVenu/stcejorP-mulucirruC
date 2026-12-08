# Assignment Objective

## Q1 (MCQ, Easy)

An exam slip is stored as `slip = (78, "Pass")`. What does the code below display?

```python
print(slip[0])
print(len(slip))
```

**Options:**
1. `Pass` and then `2`
2. `78` and then `2`
3. `78` and then `1`
4. `78` and then `Pass`

**Correct:** 2

**Answer Explanation:**
Index `0` is the first item, `78`. The tuple has two items, so `len(slip)` is `2`.

**Why other options are wrong:**
- Option 1: `"Pass"` sits at index `1`, not index `0`.
- Option 3: A one-item tuple needs a trailing comma, such as `(78,)`.
- Option 4: The second print is `len(slip)`, which is a number, not the string `"Pass"`.

## Q2 (MCQ, Easy)

Consider:

```python
only_marks = (78,)
plain = (78)
print(len(only_marks))
print(type(plain))
```

**Options:**
1. `1` and then `<class 'tuple'>`
2. `78` and then `<class 'int'>`
3. `1` and then `<class 'int'>`
4. `2` and then `<class 'tuple'>`

**Correct:** 3

**Answer Explanation:**
The comma in `(78,)` builds a one-item tuple, so its length is `1`. Parentheses around `78` without a comma are just grouping, so `plain` is an integer.

**Why other options are wrong:**
- Option 1: `plain` is not a tuple.
- Option 2: `len(only_marks)` counts items; it does not print the value `78`.
- Option 4: The one-item tuple has length `1`, not `2`.

## Q3 (MCQ, Easy)

Roll codes are stored as:

```python
rolls = {"CS01", "EC02", "CS01"}
print(len(rolls))
```

**Options:**
1. `3`
2. `2`
3. `1`
4. `0`

**Correct:** 2

**Answer Explanation:**
A set keeps each value once. `"CS01"` is stored a single time together with `"EC02"`, so the length is `2`.

**Why other options are wrong:**
- Option 1: The duplicate `"CS01"` does not count twice.
- Option 3: Two distinct codes remain after duplicates drop.
- Option 4: The set is not empty.

## Q4 (MCQ, Easy)

Sports gear is stored as:

```python
gear = {"ball": "football", "cricket": "bat"}
print(gear["ball"])
```

**Options:**
1. `bat`
2. `football`
3. `cricket`
4. A `KeyError`

**Correct:** 2

**Answer Explanation:**
The key `"ball"` maps to the value `"football"`.

**Why other options are wrong:**
- Option 1: `"bat"` is the value for the key `"cricket"`.
- Option 3: `"cricket"` is a key, not the value printed.
- Option 4: `"ball"` is present in the dictionary.

## Q5 (MCQ, Moderate)

A list holds repeated values:

```python
nums = [1, 2, 1, 1, 3, 3]
unique = list(set(nums))
print(len(unique))
```

**Options:**
1. `6`
2. `3`
3. `2`
4. `1`

**Correct:** 2

**Answer Explanation:**
`set(nums)` keeps `1`, `2`, and `3` once each. Wrapping back in `list` still has three distinct values, so the length is `3`.

**Why other options are wrong:**
- Option 1: Six is the length of the original list, not the unique list.
- Option 3: Three unique numbers remain, not two.
- Option 4: More than one value survives deduplication.

## Q6 (MCQ, Moderate)

A fruit set is built and edited:

```python
t = {"apple", "cherry", "banana"}
t.remove("apple")
t.discard("mango")
```

Which statement is true about the final state of `t`?

**Options:**
1. `"apple"` is still in `t` because `discard` was called after `remove`
2. `"mango"` was never in `t`, and `discard` did not raise an error
3. `remove("mango")` would have behaved the same as `discard("mango")` here
4. `t` is empty after both lines run

**Correct:** 2

**Answer Explanation:**
`remove` deletes `"apple"`. `discard("mango")` is safe when `"mango"` is missing; it does nothing and does not raise an error.

**Why other options are wrong:**
- Option 1: `remove("apple")` already deleted `"apple"`.
- Option 3: `remove` on a missing value raises `KeyError`; `discard` does not.
- Option 4: `"cherry"` and `"banana"` remain.

## Q7 (MSQ, Moderate)

Duty lists are stored as:

```python
canteen = {"Meera", "Riya", "Arjun"}
library = {"Meera", "Kiran"}
both = canteen & library
only_canteen = canteen - library
```

Which statements are true?

**Options:**
1. `len(both)` is `1` and `"Meera"` is in `both`
2. `"Arjun"` is in `only_canteen`
3. `"Kiran"` is in `only_canteen`
4. `len(canteen | library)` is `4`

**Correct:** 1, 2, 4

**Answer Explanation:**
The intersection is `{"Meera"}`. Difference keeps canteen names not in library, so `Riya` and `Arjun` stay. Union collects four distinct names.

**Why other options are wrong:**
- Option 3: `"Kiran"` is library-only, not in the canteen-minus-library set.

## Q8 (MSQ, Moderate)

```python
fixed = (10, 20, 30)
editable = list(fixed)
editable[1] = 25
```

Which statements are true?

**Options:**
1. `fixed` is still `(10, 20, 30)` after the edit on `editable`
2. `editable` becomes `[10, 25, 30]`
3. `fixed[1] = 25` would run without error
4. `list(fixed)` copies values into a new mutable list

**Correct:** 1, 2, 4

**Answer Explanation:**
Tuples do not change in place. `list(fixed)` builds a separate list that can be edited at index `1`.

**Why other options are wrong:**
- Option 3: Item assignment on a tuple raises `TypeError`.

## Q9 (MSQ, Hard)

```python
seen = set()
seen.add("UPI-14")
seen.add("UPI-15")
seen.add("UPI-14")
print(len(seen))
print("UPI-14" in seen)
seen.remove("UPI-15")
print(len(seen))
print("UPI-15" in seen)
```

Which statements are true?

**Options:**
1. The first `len(seen)` print is `2`
2. The first membership print is `True`
3. After `remove("UPI-15")`, `len(seen)` is `1`
4. After `remove("UPI-15")`, `"UPI-15" in seen` is `True`

**Correct:** 1, 2, 3

**Answer Explanation:**
Duplicate `"UPI-14"` stores once with `"UPI-15"`, so length `2`. After removing `"UPI-15"`, only `"UPI-14"` remains.

**Why other options are wrong:**
- Option 4: `"UPI-15"` was removed, so membership is false.

## Q10 (MSQ, Hard)

```python
upi = {"payer": "Ananya", "amount": 250}
print(upi.get("note"))
print(upi.get("note", "No note"))
print(upi.get("amount", 0))

scores = {"Maths": 78, "Science": 86}
extra = {"Science": 90, "English": 91}
scores.update(extra)
```

Which statements are true?

**Options:**
1. The first `get("note")` print is `None`
2. The second `get("note", "No note")` print is `No note`
3. After `update`, `scores["Science"]` is `90`
4. After `update`, `scores["Maths"]` is removed

**Correct:** 1, 2, 3

**Answer Explanation:**
Missing keys return `None` or the supplied default. `update` overwrites `Science` to `90` and adds `English`; `Maths` stays `78`.

**Why other options are wrong:**
- Option 4: `update` does not delete keys that are absent from `extra`.
