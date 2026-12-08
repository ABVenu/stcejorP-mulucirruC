## 📝 Assignment: Python Sets, Tuples & Dictionaries — Fee Desk & Gear Locker

---

### Q1. Read an Exam Slip Tuple  
**Problem:**  
Declare `slip = (78, "Pass")`.  
- Print `slip[0]`  
- Print `slip[1]`  
- Print `len(slip)`  

**Variable to declare:**  
slip = (78, "Pass")  

**Sample Output:**  
78  
Pass  
2  

---

### Q2. One-Item Tuple vs a Number  
**Problem:**  
Declare `only_marks = (78,)` and `plain = (78)`.  
- Print `len(only_marks)`  
- Print `plain`  

**Variable to declare:**  
only_marks = (78,)  
plain = (78)  

**Sample Output:**  
1  
78  

---

### Q3. Pack and Unpack a Token Pair  
**Problem:**  
Pack two values into one tuple, then unpack them. Do **not** write a function.  
- Set `token_and_bill = (3, 40)`  
- Unpack into `count` and `price` in that order  
- Print `count`, then print `price`  
- Print `count * price`  

**Sample Output:**  
3  
40  
120  

---

### Q4. Drop Duplicate Roll Numbers  
**Problem:**  
A list repeats roll numbers: `nums = [1, 2, 1, 1, 3, 3, 3]`.  
- Build `unique_nums` with `list(set(nums))`  
- Print `unique_nums`  
- Print `len(unique_nums)`  

**Variable to declare:**  
nums = [1, 2, 1, 1, 3, 3, 3]  

**Sample Output:**  
[1, 2, 3]  
3  

(Order inside `unique_nums` may differ on your machine; length must be `3`.)

---

### Q5. Check Membership in a Set  
**Problem:**  
Declare `s = {2, 3, 5, 6, 7, 67}`.  
- Print whether `67 in s`  
- Print whether `68 in s`  
- Call `s.add(99)`  
- Print whether `99 in s`  

**Variable to declare:**  
s = {2, 3, 5, 6, 7, 67}  

**Sample Output:**  
True  
False  
True  

---

### Q6. Remove and Discard from a Set  
**Problem:**  
Start with `fruits = {"apple", "cherry", "banana"}`.  
- `remove("apple")`  
- `discard("banana")`  
- `discard("banana")` again (safe second call)  
- Print `fruits`  
- Print `len(fruits)`  

**Hint:** Explore **Python set `remove`** vs **set `discard`**. `remove` errors if the item is missing; `discard` does not.

**Variable to declare:**  
fruits = {"apple", "cherry", "banana"}  

**Sample Output:**  
{'cherry'}  
1  

(Set display order may vary; only `cherry` should remain.)

---

### Q7. Duty Lists — Intersection and Difference  
**Problem:**  
Declare `canteen = {"Meera", "Riya", "Arjun"}` and `library = {"Meera", "Kiran"}`.  
- Store `both = canteen & library`  
- Store `only_canteen = canteen - library`  
- Print `len(both)`  
- Print whether `"Meera" in both`  
- Print `sorted(only_canteen)` so order is clear  

**Sample Output:**  
1  
True  
['Arjun', 'Riya']  

---

### Q8. Sports Gear Dictionary  
**Problem:**  
Declare:

```python
gear = {
    "ball": "football",
    "cricket": "bat",
    "badminton": "shuttle",
}
```

- Print `gear["ball"]`  
- Print `gear["cricket"]`  
- Set `gear["ball"]` to `"basketball"` and print `gear["ball"]` again  
- Print `len(gear)`  

**Sample Output:**  
football  
bat  
basketball  
3  

---

### Q9. Nested Employee Names  
**Problem:**  
Declare:

```python
data_of_employee = {
    "name": ["Ram", "Shyam", "Ghanshyam"],
    "roll_number": [1, 2, 3],
}
```

- Print `data_of_employee["name"]`  
- Print `data_of_employee["name"][0]`  
- Print `data_of_employee["name"][1]`  
- Print `len(data_of_employee)`  

**Sample Output:**  
['Ram', 'Shyam', 'Ghanshyam']  
Ram  
Shyam  
2  

---

### Q10. UPI Row, Update Marks, and Total  
**Problem:**  
Do **not** write a function.  

1. Set `upi = {"payer": "Ananya", "amount": 250}`.  
2. Print `upi.get("payer")`, `upi.get("note")`, `upi.get("note", "No note")`, and `upi.get("amount", 0)` — each on its own line.  
3. Set `scores = {"Maths": 78, "Science": 86}` and `extra = {"Science": 90, "English": 91}`.  
4. Call `scores.update(extra)`.  
5. Print `scores["Science"]`, `scores["English"]`, and `scores["Maths"]`.  
6. Loop over `scores.items()`, add every score into `total` starting at `0`, and print `total`.  
7. Print `len(scores)`.  

**Hint:** For `update`, explore **Python dict `update`**. For the loop, use `for subject, score in scores.items():`.

**Sample Output:**  
Ananya  
None  
No note  
250  
90  
91  
78  
259  
3  

---

✅ **Submission Guidelines:**  
- Solve the questions one by one in <a href="https://onecompiler.com/python" target="_blank">OneCompiler</a> or in <a href="https://colab.research.google.com/" target="_blank">Google Colab</a>. On Google Colab, click the **New notebook** button, then write the code in that notebook.  
- After you finish coding one question, run the code. Where the question uses variables, check the code with different values of those variables.  
- Once the code is running properly, paste that code in the answer box.  
- Then go to the next question. When that question is done and running properly, paste its code in the same answer box, followed by a commented line:  

```
#---------
```

- Keep doing this until every question is in the answer box. Each question’s code is followed by `#---------`.  
