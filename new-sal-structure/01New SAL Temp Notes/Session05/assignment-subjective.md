## 📝 Assignment: Python Lists & Strings — Canteen Slip Builder

---

### Q1. Greet Three Visitors  
**Problem:**  
Store three names in string variables and print one welcome line for each name.  
Do **not** write a function. Use string concatenation with `+` (for example `"Hello " + name + ", Welcome"`).  

**Variables to declare (you may use these names):**  
`name1 = "Meera"`  
`name2 = "Arjun"`  
`name3 = "Kabir"`  

Print three lines in this form: `Hello <name>, Welcome`  

**Sample Output:**  
Hello Meera, Welcome  
Hello Arjun, Welcome  
Hello Kabir, Welcome  

---

### Q2. Store and Measure a UPI Note  
**Problem:**  
Declare `note = "Paid 250"` and print:  
- The whole note  
- `len(note)`  
- The first character using `note[0]`  

**Variable to declare:**  
note = "Paid 250"  

**Sample Output:**  
Paid 250  
8  
P  

---

### Q3. Read a Roll Code  
**Problem:**  
Declare `code = "EC24110"` and print:  
- The first character  
- The last character (use a negative index)  
- The first two characters using a slice `0:2`  
- The length of the code with `len()`  

**Variable to declare:**  
code = "EC24110"  

**Sample Output:**  
E  
0  
EC  
7  

---

### Q4. Clean a Typed Item Name  
**Problem:**  
A student types a canteen item with extra spaces: `raw = "  samosa  "`.  
- Store a cleaned name in `item` using `strip()`  
- Store a label in `label` by calling `upper()` on `item`  
- Print `label`  
- Print `raw` again to show the original text is unchanged  

**Hint:** We used `upper()` in class. For `strip()`, explore **Python string `strip`** (docs or a short article). It trims spaces at the **start and end** only and returns a **new** string—it does not edit `raw`.

**Variables to declare:**  
raw = "  samosa  "  

**Sample Output:**  
SAMOSA  
  samosa  

---

### Q5. Update the Currency on a Bill Line  
**Problem:**  
A short bill line is stored as `bill = "Rs 55 for idli"`.  
- Build `updated` by replacing `Rs` with `INR`  
- Print `updated`  
- Print `bill`  

**Hint:** We discussed swapping text in a string, but not the exact method in class. Explore **Python string `replace`**—syntax is like `text.replace(old, new)`. It returns a new string; `bill` stays the same unless you reassign it.

**Variable to declare:**  
bill = "Rs 55 for idli"  

**Sample Output:**  
INR 55 for idli  
Rs 55 for idli  

---

### Q6. Split Marks from One Line  
**Problem:**  
Three subject marks arrive in one message: `marks_line = "78,86,91"`.  
- Split the line on each comma and store the list in `pieces`  
- Print `pieces`  
- Print `len(pieces)`  
- Print `pieces[0]`  

**Hint:** Explore **Python string `split`**. You call it on the string with the separator inside the brackets, for example `marks_line.split(",")`. It returns a **list** of pieces (still strings).

**Variable to declare:**  
marks_line = "78,86,91"  

**Sample Output:**  
['78', '86', '91']  
3  
78  

---

### Q7. Manage the Canteen Queue  
**Problem:**  
Start with `queue = ["Ana", "Ben"]`. Run these steps in order:  
1. `append("Cara")`  
2. `insert(1, "Dev")`  
3. `gone = queue.pop(0)`  
4. `queue.remove("Ben")`  

Print `gone`, then the final `queue`, then `len(queue)`.  

**Hint:** `append` and `insert` were covered in class. For **`pop`** and **`remove`**, explore **Python list `pop`** and **Python list `remove`**. `pop(0)` removes by **index** and gives you that item back; `remove("Ben")` deletes the first item with that **value**.

**Variable to declare:**  
queue = ["Ana", "Ben"]  

**Sample Output:**  
Ana  
['Dev', 'Cara']  
2  

---

### Q8. Join a Slip and Add Marks  
**Problem:**  
Work with a list of strings and a list of numbers. Do **not** write a function.  

1. Declare `order = ["TEA", "WATER", "SAMOSA"]`.  
2. Build one string `slip` by joining the items with `" | "` (use `" | ".join(order)`).  
3. Print `slip`.  
4. Declare `marks = [70, 85, 90, 88]`.  
5. Start `total = 0`, loop over `marks`, and add each value to `total`.  
6. Print `total`.  

**Hint:** The `for` loop and running total match what we did with lists in class. For joining text, explore **Python `str.join`**—the separator string comes **before** `.join`, for example `" | ".join(order)`.

**Sample Output:**  
TEA | WATER | SAMOSA  
333  

---

### Q9. Fix a Mark and Copy a Slice  
**Problem:**  
Declare `marks = [78, 86, 91, 67]`.  
- Change the value at index `1` to `85`  
- Store the first two marks in `top_two` using the slice `marks[0:2]`  
- Print `marks`  
- Print `top_two`  
- Print `len(marks)`  

**Hint:** Slicing and list length were covered in class. Changing one slot with `marks[1] = 85` is **list mutability** (lists can be edited; strings cannot). If needed, search **Python list index assignment**.

**Variable to declare:**  
marks = [78, 86, 91, 67]  

**Sample Output:**  
[78, 85, 91, 67]  
[78, 85]  
4  

---

### Q10. Print the Menu Board  
**Problem:**  
Declare `menu = ["Idli", "Dosa", "Tea"]`.  
- Use a `for` loop to print **each item on its own line** (do not write a function)  
- After the loop, print `len(menu)`  

**Variable to declare:**  
menu = ["Idli", "Dosa", "Tea"]  

**Sample Output:**  
Idli  
Dosa  
Tea  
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
