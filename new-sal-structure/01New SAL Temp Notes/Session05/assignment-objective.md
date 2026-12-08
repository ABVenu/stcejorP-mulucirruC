# Assignment Objective

## Q1 (MCQ, Easy)

A canteen token is stored as `token = "T14"`. What does the code below display?

```python
print(token[0])
print(token[-1])
```

**Options:**
1. `1` and then `T`
2. `T` and then `4`
3. `T` and then `1`
4. `4` and then `T`

**Correct:** 2

**Answer Explanation:**
Index `0` is the first character, `T`. Index `-1` counts from the right and is the last character, `4`.

**Why other options are wrong:**
- Option 1: The first index is not `1`; that is the second character.
- Option 3: `-1` is the last seat, which is `4`, not `1`.
- Option 4: The order of the two prints is first character, then last character.

## Q2 (MCQ, Easy)

A roll-style code is stored as `roll = "CS24018"`. Which statement is true?

**Options:**
1. `roll[0:2]` is `CS` and `len(roll)` is `7`
2. `roll[0:2]` is `CS24` and `len(roll)` is `7`
3. `roll[0:2]` is `CS` and `len(roll)` is `6`
4. `roll[0:2]` is `24018` and `len(roll)` is `7`

**Correct:** 1

**Answer Explanation:**
The slice `0:2` takes indexes `0` and `1` only, so the result is `CS`. The string has seven characters, so `len(roll)` is `7`.

**Why other options are wrong:**
- Option 2: Stop index `2` is not included, so the slice stops before `2`.
- Option 3: Seven characters sit in indexes `0` through `6`.
- Option 4: `24018` is what you get from `roll[2:]`, not from `roll[0:2]`.

## Q3 (MCQ, Easy)

A name is stored as `name = "himanshu"`. The code runs:

```python
shout = name.upper()
print(name)
print(shout)
```

**Options:**
1. Both lines show `HIMANSHU`
2. The first line shows `himanshu` and the second shows `HIMANSHU`
3. The first line shows `HIMANSHU` and the second shows `himanshu`
4. `upper` edits `name` in place, so both lines show `HIMANSHU`

**Correct:** 2

**Answer Explanation:**
`upper` returns a new string. The variable `name` still points at the original lowercase text, so the first print is unchanged and the second print is `HIMANSHU`.

**Why other options are wrong:**
- Option 1: Only `shout` holds the uppercase result; `name` is not replaced automatically.
- Option 3: The prints follow the order `name` first, then `shout`.
- Option 4: Strings are immutable; methods build new text instead of editing the old object.

## Q4 (MCQ, Easy)

A canteen order starts as `order = ["tea", "samosa"]`. Then this runs:

```python
order.append("water")
print(order[0])
print(len(order))
```

**Options:**
1. `water` and then `2`
2. `samosa` and then `3`
3. `tea` and then `3`
4. `tea` and then `2`

**Correct:** 3

**Answer Explanation:**
`append` adds one item at the end. The first item is still at index `0`, so `order[0]` is `tea`. The list now has three items.

**Why other options are wrong:**
- Option 1: `append` does not replace index `0`, and the length grows to `3`.
- Option 2: Index `0` is unchanged; only the length increases.
- Option 4: After one `append`, the list has three items, not two.

## Q5 (MCQ, Moderate)

A greeting is stored as `name = "Hi"`. The code runs:

```python
longer = name + " there"
print(longer)
print(name)
```

**Options:**
1. Both lines show `Hi there`
2. The first line shows `Hi there` and the second shows `Hi`
3. The first line shows `Hi` and the second shows `Hi there`
4. A `TypeError`, because two strings cannot be joined with `+`

**Correct:** 2

**Answer Explanation:**
`+` builds a new string in `longer`. The name `name` still refers to the original two-character string, so the second print stays `Hi`.

**Why other options are wrong:**
- Option 1: Only `longer` holds the combined text; `name` is unchanged.
- Option 3: The prints follow `longer` first, then `name`.
- Option 4: Concatenating strings with `+` is valid in Python.

## Q6 (MCQ, Moderate)

A list is `a = [1, 2, 3]`. The code runs:

```python
a.insert(1, 78)
print(a)
print(len(a))
```

**Options:**
1. `[1, 78, 2, 3]` and then `4`
2. `[78, 1, 2, 3]` and then `4`
3. `[1, 2, 78, 3]` and then `4`
4. `[1, 2, 3, 78]` and then `4`

**Correct:** 1

**Answer Explanation:**
`insert(1, 78)` opens a gap at index `1` and places `78` there. The list becomes `[1, 78, 2, 3]` with length `4`.

**Why other options are wrong:**
- Option 2: Index `1` is the second position, not the front.
- Option 3: `78` is not inserted at index `2`.
- Option 4: That pattern matches `append`, not `insert(1, ...)`.

## Q7 (MSQ, Moderate)

Consider:

```python
item = "himanshu"
a = item.upper()
b = item.capitalize()
```

Which statements are true?

**Options:**
1. `a` is `HIMANSHU` and `item` is still `himanshu`
2. `b` is `Himanshu` and `item` is unchanged
3. `item.upper()` edits `item` in place so `item` becomes `HIMANSHU`
4. `len(item)` is `8`

**Correct:** 1, 2, 4

**Answer Explanation:**
`upper` and `capitalize` each return a new string. The original `item` is never modified. The word `himanshu` has eight characters.

**Why other options are wrong:**
- Option 3: String methods do not change the existing string; you store the result in a new name if you need it.

## Q8 (MSQ, Moderate)

`marks = [78, 86, 91, 67]`. The code runs:

```python
marks[1] = 85
subset = marks[0:2]
```

Which statements are true?

**Options:**
1. `marks[1]` is `85` and `len(marks)` is still `4`
2. `subset` is `[78, 85]` and slicing does not remove items from `marks`
3. `subset` is `[78, 86]` because assignment does not affect slicing
4. `marks[1] = 85` raises `TypeError` because lists cannot be edited

**Correct:** 1, 2

**Answer Explanation:**
Lists are mutable, so index `1` can hold `85`. A slice copies a piece into `subset` without shortening `marks`.

**Why other options are wrong:**
- Option 3: After assignment, index `1` is `85`, so the slice `0:2` is `[78, 85]`.
- Option 4: Item assignment on a list is allowed; that is different from assigning into a string index.

## Q9 (MSQ, Hard)

```python
a = [1, 2, 3]
b = [5, 6, 7]
a.append(9)
a.insert(1, 78)
a.extend(b)
```

Which statements are true?

**Options:**
1. After all three calls, `a` is `[1, 78, 2, 3, 9, 5, 6, 7]`
2. `78` sits at index `1` after `insert(1, 78)`
3. `extend(b)` adds the items from `b` at the end of `a`
4. `append(9)` always inserts `9` at index `0`

**Correct:** 1, 2, 3

**Answer Explanation:**
`append` adds at the end, `insert(1, 78)` places `78` at the second position, and `extend` appends each element of `b` in order.

**Why other options are wrong:**
- Option 4: `append` adds one item after the current last index, not at the front.

## Q10 (MSQ, Hard)

```python
name = "Hi"
order = ["TEA"]
order.append("SAMOSA")
```

Which statements are true?

**Options:**
1. `name[0]` is `H` and `name[-1]` is `i`
2. `name[0] = "h"` runs without error and changes the string to `hi`
3. After `append`, `order` is `["TEA", "SAMOSA"]` and `len(order)` is `2`
4. `append` removes the previous first item from `order`

**Correct:** 1, 3

**Answer Explanation:**
String indexing works like list indexing. Strings are immutable, so item assignment on `name` would raise `TypeError`. `append` adds one item at the end and keeps earlier items.

**Why other options are wrong:**
- Option 2: Strings do not support item assignment; the session showed this with a `TypeError`.
- Option 4: `append` grows the list; it does not delete `TEA`.
