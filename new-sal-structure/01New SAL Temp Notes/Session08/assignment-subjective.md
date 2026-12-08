## 📝 Assignment: Python — Lambda, Map & Functions

---

### Q1. Lambda — Add Ten  
**Problem:**  
Create `add_10 = lambda x: x + 10`.  
Print `add_10(5)` and `add_10(12)`.  

**Sample Output:**  
15  
22  

---

### Q2. Lambda — Multiply Two Numbers  
**Problem:**  
Create `multiply = lambda a, b: a * b`.  
Print `multiply(3, 7)` and `multiply(6, 6)`.  

**Sample Output:**  
21  
36  

---

### Q3. Sort Pairs by Score  
**Problem:**  
Set `scores = [("Meera", 88), ("Arjun", 72), ("Riya", 91)]`.  
Build `by_marks = sorted(scores, key=lambda pair: pair[1])` (ascending by score).  
Print `by_marks` on one line (Python’s normal list display).  

**Sample Output:**  
[('Arjun', 72), ('Meera', 88), ('Riya', 91)]  

---

### Q4. Nested Lambda — Square and Cube  
**Problem:**  
Set `power_function = lambda n: lambda x: x ** n`.  
Set `square = power_function(2)` and `cube = power_function(3)`.  
Print `square(4)` and `cube(3)` on separate lines.  

**Sample Output:**  
16  
27  

---

### Q5. Map — Double Each Number  
**Problem:**  
Set `nums = [1, 2, 3, 4, 5]`.  
Set `doubled = list(map(lambda x: x * 2, nums))`.  
Print `doubled`.  

**Sample Output:**  
[2, 4, 6, 8, 10]  

---

### Q6. Return Doubled Marks (`def`)  
**Problem:**  
Define `doubled(marks)` with **`def`** that **returns** `marks * 2` (do not print inside the function).  
Print `doubled(18)` and `doubled(40)`.  

**Sample Output:**  
36  
80  

---

### Q7. Driving Eligibility — Call a Helper Inside Another Function  
**Problem:**  
Define two functions with **`def`**:

1. **`is_eligible(age)`** — **returns** `True` when `age >= 18`, otherwise `False`.  
2. **`driving_eligibility_test(name, age)`** — must **call** `is_eligible(age)` inside the body and **return** a string (do not print inside either function):
   - If eligible: `Hello <name>, you are eligible to drive`
   - If not eligible: `Hello <name>, you are not eligible to drive. You can apply after <X> year` when `<X>` is `1`, or `... after <X> years` when `<X>` is not `1`.  
     Here `<X>` means `18 - age`.

Print the return value of **`driving_eligibility_test("Meera", 20)`** and **`driving_eligibility_test("Kabir", 15)`** on separate lines.

**Sample Output:**  
Hello Meera, you are eligible to drive  
Hello Kabir, you are not eligible to drive. You can apply after 3 years.  

---

### Q8. Canteen Bill with Default Price (`def`)  
**Problem:**  
Define `canteen_bill(plates, price=40)` with **`def`** that **returns** `plates * price`.  
Print `canteen_bill(2)` and `canteen_bill(3, 55)`.  

**Sample Output:**  
80  
165  

---

### Q9. Exam Result — Helper Decides, Outer Function Builds the Message  
**Problem:**  
Define two functions with **`def`**:

1. **`is_pass(marks)`** — **returns** `True` when `marks >= 40`, otherwise `False`.  
2. **`result_note(name, marks)`** — must **call** `is_pass(marks)` and **return** a string:
   - If pass: `Hello <name>, Pass`
   - Otherwise: `Hello <name>, Retry`

Print `result_note("Amit", 40)`, `result_note("Zoe", 39)`, and `result_note("Riya", 91)` on separate lines.

**Edge conditions:** Use **`>=`** on the pass line so **exactly** `40` counts as pass.

**Sample Output:**  
Hello Amit, Pass  
Hello Zoe, Retry  
Hello Riya, Pass  

---

### Q10. Bill With Tax — Total From a Helper, Message From Another Function  
**Problem:**  
Define two functions with **`def`**:

1. **`calculate_total_price(amount, tax_rate)`** — **returns** `amount + amount * tax_rate` (`tax_rate` is a decimal, e.g. `0.18` for 18%).  
2. **`bill_summary(item, amount, tax_rate)`** — must **call** `calculate_total_price(amount, tax_rate)`, store the result, and **return** exactly:  
   `<item> total with tax: <total>`  
   (use `+` to build the string; convert the number with `str`).

Print the return value of these calls, each on its own line:

- `bill_summary("Canteen", 500, 0.18)`
- `bill_summary("Counter", 0, 0.18)`
- `bill_summary("Tokens", 200, 0)`

**Edge conditions:** **Zero amount** and **zero tax** must still use the same formula (no crashes).

**Sample Output:**  
Canteen total with tax: 590.0  
Counter total with tax: 0.0  
Tokens total with tax: 200.0  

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
