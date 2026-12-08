## 📝 Assignment: Python Building Blocks – Loops, Break, Continue & Nested Loops

---

### Q1. Print Numbers Using a Loop  
**Problem:**  
Declare `start` and `end`, then print every whole number from `start` to `end` using a `for` loop.  

**Variables to declare:**  
start = 1  
end = 10  

**Sample Output:**  
1  
2  
3  
4  
5  
6  
7  
8  
9  
10  

---

### Q2. Sum of First N Natural Numbers  
**Problem:**  
Declare a positive integer `n` and print the sum of the first `n` natural numbers using a loop.  

**Variables to declare:**  
n = 5  

**Sample Output:**  
Sum = 15  

---

### Q3. Multiplication Table  
**Problem:**  
Declare a number and print its multiplication table from 1 to 10 using a loop.  

**Variables to declare:**  
number = 7  

**Sample Output:**  
7 x 1 = 7  
7 x 2 = 14  
7 x 3 = 21  
7 x 4 = 28  
7 x 5 = 35  
7 x 6 = 42  
7 x 7 = 49  
7 x 8 = 56  
7 x 9 = 63  
7 x 10 = 70  

---

### Q4. Stop at a Specific Number (Break)  
**Problem:**  
Print the whole numbers from 1 up to `limit`. Stop the loop with `break` when the number reaches `stop_at`, and do not print `stop_at`.  

**Variables to declare:**  
limit = 20  
stop_at = 13  

**Sample Output:**  
1  
2  
3  
4  
5  
6  
7  
8  
9  
10  
11  
12  

---

### Q5. Skip Multiples of 3 (Continue)  
**Problem:**  
Print the whole numbers from 1 up to `limit`. Skip every number that is divisible by `skip` using `continue`.  

**Variables to declare:**  
limit = 20  
skip = 3  

**Sample Output:**  
1  
2  
4  
5  
7  
8  
10  
11  
13  
14  
16  
17  
19  
20  

---

### Q6. Right-Angled Star Pattern  
**Problem:**  
Declare `rows` and print a right-angled star pattern of that many rows using nested loops.  

**Variables to declare:**  
rows = 5  

**Sample Output:**  
*  
**  
***  
****  
*****  

---

### Q7. Multiplication Tables (1 to 3)  
**Problem:**  
Use nested loops to print the multiplication tables from `first` through `last`. Each table runs from 1 to `upto`.  

**Variables to declare:**  
first = 1  
last = 3  
upto = 10  

**Sample Output:**  
Table of 1  
1 x 1 = 1  
1 x 2 = 2  
1 x 3 = 3  
1 x 4 = 4  
1 x 5 = 5  
1 x 6 = 6  
1 x 7 = 7  
1 x 8 = 8  
1 x 9 = 9  
1 x 10 = 10  

Table of 2  
2 x 1 = 2  
2 x 2 = 4  
2 x 3 = 6  
2 x 4 = 8  
2 x 5 = 10  
2 x 6 = 12  
2 x 7 = 14  
2 x 8 = 16  
2 x 9 = 18  
2 x 10 = 20  

Table of 3  
3 x 1 = 3  
3 x 2 = 6  
3 x 3 = 9  
3 x 4 = 12  
3 x 5 = 15  
3 x 6 = 18  
3 x 7 = 21  
3 x 8 = 24  
3 x 9 = 27  
3 x 10 = 30  

---

### Q8. Guess the Secret Number  
**Problem:**  
Declare `secret` and a list of guesses in the order they are tried. Do not use `input()`. Walk through `guesses` with a loop.  
- If a guess is negative, print `Negative numbers are not allowed. Try again.` and use `continue` so the rest of that pass does not run.  
- If a guess equals `secret`, print `Congratulations! You guessed it correctly.` and stop the loop with `break`.  
- Otherwise print `Wrong guess. Try again.`  

**Variables to declare:**  
secret = 7  
guesses = [3, -1, 5, 7]  

**Sample Output:**  
Wrong guess. Try again.  
Negative numbers are not allowed. Try again.  
Wrong guess. Try again.  
Congratulations! You guessed it correctly.  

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
