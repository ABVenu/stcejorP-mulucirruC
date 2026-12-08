## 📝 Assignment: Python Functions — Canteen Counter & Greetings

---

### Q1. Define and Call a Welcome Function  
**Problem:**  
Define a function `show_welcome` with **no parameters** that prints exactly:  
`Welcome to the canteen counter`  

Call `show_welcome()` **twice** so the line appears two times.  

**Sample Output:**  
Welcome to the canteen counter  
Welcome to the canteen counter  

---

### Q2. Greet Two Students  
**Problem:**  
Define `greet(name)` that prints `Hello <name>` (use `+` to join text).  
Call it for `"Meera"` and `"Arjun"`.  

**Sample Output:**  
Hello Meera  
Hello Arjun  

---

### Q3. Return Doubled Marks  
**Problem:**  
Define `doubled(marks)` that **returns** `marks * 2` (do not print inside the function).  
Print the result of `doubled(18)` and `doubled(40)`.  

**Sample Output:**  
36  
80  

---

### Q4. Missing `return`  
**Problem:**  
Define `broken_double(marks)` with only the line `marks * 2` in the body—**no** `return`.  
Print `broken_double(10)`.  

**Sample Output:**  
None  

---

### Q5. Rectangle Area  
**Problem:**  
Define `calculate_area(length, width)` that **returns** `length * width`.  
Print `calculate_area(5, 3)` and `calculate_area(10, 2)`.  

**Sample Output:**  
15  
20  

---

### Q6. Canteen Bill with a Default Price  
**Problem:**  
Define `canteen_bill(plates, price=40)` that **returns** `plates * price`.  
Print `canteen_bill(2)` and `canteen_bill(2, 55)`.  

**Sample Output:**  
80  
110  

---

### Q7. Pass or Retry from Marks  
**Problem:**  
Define `result_status(marks)` that **returns** `"Pass"` when `marks >= 40`, otherwise `"Retry"`.  
Use `if` and `else`. Print `result_status(40)`, `result_status(39)`, and `result_status(91)`.  

**Sample Output:**  
Pass  
Retry  
Pass  

---

### Q8. Greet by Hour (include edge cases)  
**Problem:**  
Define `greet_by_hour(current_hour)` using **24-hour** time:  
- Return `"Good morning"` when `current_hour < 12`  
- Return `"Good afternoon"` when `current_hour < 18` (use `elif`)  
- Otherwise return `"Good evening"`  

**Edge conditions:** Your `if` / `elif` limits must behave correctly at **noon** and **6 p.m.**—hours that sit on a boundary, not clearly “morning” or “afternoon” in plain language. Test those boundaries in your prints; do not assume only “obvious” hours like `1` or `19`.

Print the results of **all** of these calls, in order:  
`greet_by_hour(11)`, `greet_by_hour(12)`, `greet_by_hour(17)`, `greet_by_hour(18)`, `greet_by_hour(19)`  

**Sample Output:**  
Good morning  
Good afternoon  
Good afternoon  
Good evening  
Good evening  

---

### Q9. Price with GST (include edge cases)  
**Problem:**  
Define `calculate_total_price(amount, tax_rate)` that **returns** `amount + amount * tax_rate`.  
(`tax_rate` is a decimal, e.g. `0.18` for 18%.)  

**Edge conditions:** Handle **zero tax** and a **zero base amount** without changing the formula—your function should still return the correct number (not crash or skip the maths).

Print the results of **all** of these calls, in order:  
`calculate_total_price(500, 0.18)`, `calculate_total_price(500, 0.05)`, `calculate_total_price(500, 0)`, `calculate_total_price(0, 0.18)`  

**Sample Output:**  
590.0  
525.0  
500.0  
0.0  

---

### Q10. Fee Note with Default Passing Line (include edge cases)  
**Problem:**  
Define `fee_note(marks, passing=40)` that **returns** `"Pass"` when `marks >= passing`, else `"Retry"`.  

**Edge conditions:** Use **`>=`**, not `>`, so a mark **exactly on** the passing line counts as `"Pass"`. Test the default line (`40`), one mark below it, and the custom line (`30`) including **equal** marks and **one below**.

Print the results of **all** of these calls, in order:  
`fee_note(39)`, `fee_note(40)`, `fee_note(38)`, `fee_note(35, 30)`, `fee_note(30, 30)`, `fee_note(29, 30)`  

**Sample Output:**  
Retry  
Pass  
Retry  
Pass  
Pass  
Retry  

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
