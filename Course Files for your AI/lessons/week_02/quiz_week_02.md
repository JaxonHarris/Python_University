# Pack 2 quiz

**After the Pack 2 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

**Q1.** What does `3 < 4 <= 5` evaluate to, and why?

**Q2.** What is the value of `1 <= 2 <= 3`? What is the value of `3 <= 2 <= 1`?
Explain in one sentence what chained comparisons do.

**Q3.** What does this print, and why?
```python
x = 5
if x == 5:
    print("equal")
if x = 5:
    print("again")
```

**Q4.** For each pair, say whether `A and B`, `A or B`, and `not A` is True or False:

| A | B |
|---|---|
| `True` | `False` |
| `False` | `False` |

**Q5.** What is the value of `True or (1 / 0)`? What is the value of
`False and (1 / 0)`? Explain what Python does in each case.

**Q6.** Trace and answer: for `n = -3`, `n = 0`, `n = 8`, and `n = 7`, which line
prints in this chain?
```python
if n < 0:
    print("negative")
elif n == 0:
    print("zero")
elif n < 10:
    print("small positive")
else:
    print("big")
```

**Q7.** A classmate writes this to print "ok" for anyone aged 18 or more:
```python
if age = 18:
    print("ok")
```
What is wrong with it, and what is the corrected line?

**Q8.** Is `"an" in "banana"` True or False? Is `"z" not in "banana"` True or False?
What do `in` and `not in` test, and what type do they return?

**Q9.** Write one compound condition (using `and` and/or `or` and/or `not`) that is
True exactly when a variable `age` is at least 18 but not 65 or older.
(One line, no `if` needed — just the condition.)

**Q10.** Trace and answer: the user types `"abc"`, then `"10"` in response to this
loop. How many times does the loop body run, and what is `n` at the end?
```python
text = input("Enter a whole number: ")
while not text.isdigit():
    print("That is not a whole number. Try again.")
    text = input("Enter a whole number: ")
n = int(text)
```
