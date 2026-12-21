---
format: deep
recall-answer: Python runs only the first block whose condition is `True`, then skips the rest of the chain, including any later `elif` or `else`, even if their conditions are also true.
recall-check: ["first|only one|skip"]
prereq: Lesson 004 (`if` / `elif` / `else`) and Lessons 002 and 003 (types, math, variables).
---
**What you'll be able to do after this lesson**

- Read and write the six comparison symbols.
- Combine conditions with `and`, `or` and `not`, and predict the answer.
- Explain **short-circuiting** and how it can prevent an error.
- Use `in` and `not in` to check whether some text contains other text.
- Turn a real rule, like "who may enter the pool", into one condition.

**Recall · 2 minutes** In an `if` / `elif` chain, what happens after the first condition that is `True`?

Use 20 minutes for the explanations, predictions and examples. Leave six minutes to practice on your own and two for the exit ticket.

## 1 · The six comparison symbols

A **comparison** checks two values and gives `True` or `False`, which is exactly what an `if` condition needs (Lesson 004).

| Symbol | Meaning | Example | Result |
|---|---|---|---|
| `==` | equal to | `5 == 5` | `True` |
| `!=` | not equal to | `5 != 6` | `True` |
| `<` | less than | `3 < 4` | `True` |
| `>` | greater than | `3 > 4` | `False` |
| `<=` | less than or equal to | `4 <= 4` | `True` |
| `>=` | greater than or equal to | `5 >= 4` | `True` |

Two things to watch:

- `=` (one sign) stores a value. `==` (two signs) compares. Mixing them up is the most common beginner slip (Lesson 003).
- You can **chain** comparisons the way you would in math. `1 <= x <= 10` means "x is between 1 and 10, including both ends".

**Predict.**

```quiz
`3 <= 4 <= 3 + 1`
* True
- False
```

```quiz
`2 < 3 < 2`
- True
* False
? It means 2 < 3 and 3 < 2, and 3 < 2 is False.
```

## 2 · Combining conditions: `and`, `or`, `not`

Sometimes one question isn't enough. Python joins conditions with three plain English words:

```python
>>> age = 20
>>> age >= 18 and age < 65
True
>>> age >= 18 or age < 13
True
>>> not (age >= 18)
False
```

| Word | Gives `True` when… | Memory hook |
|---|---|---|
| `and` | both sides are `True` | "both, or nothing" |
| `or` | at least one side is `True` | "either one counts" |
| `not` | the side after it is `False` (it flips the answer) | "the opposite" |

Here's every combination in one table. `A` and `B` stand for any two conditions:

| A | B | A and B | A or B | not A |
|---|---|---|---|---|
| True | True | True | True | False |
| True | False | False | True | False |
| False | True | False | True | True |
| False | False | False | False | True |

**Which goes first?** `not` first, then `and`, then `or`. So `a or b and c` means `a or (b and c)`. When a condition gets long, add brackets anyway. They make it easier to read.

**Predict.**

```quiz
`True and False`
* False
- True
```

```quiz
`False or True`
- False
* True
```

```quiz
`not False`
* True
- False
```

## 3 · Short-circuiting: Python stops early

Python checks `and` and `or` from left to right, and stops as soon as it knows the answer. This is called **short-circuiting**.

- `False and anything` is always `False`, so Python never looks at the right side.
- `True or anything` is always `True`, so again the right side is skipped.

```python
>>> False and print("never runs")
False
>>> True or print("never runs")
True
```

Why it's useful: the left side can **guard** the right side. Dividing by zero causes an error, so check first:

```python
count = 0
total = 30
if count != 0 and total / count > 5:
    print("busy day")
print("checked")
```

`count != 0` is `False`, so Python never does `total / count`, and there's no `ZeroDivisionError`. Swap the two sides and the program crashes. The safety check always goes on the **left** of `and`.

**Predict.**

```quiz
`False and 1/0`
- `ZeroDivisionError`
* False
? `and` already knows the answer is False, so it never does the division.
```

```quiz
`True or 1/0`
* True
- `ZeroDivisionError`
? `or` already knows the answer is True, so it never does the division.
```

## 4 · `in` and `not in`

`in` asks "is this inside that?" For strings, it checks whether one piece of text appears inside another:

```python
>>> "a" in "banana"
True
>>> "z" not in "banana"
True
```

The answer is `True` or `False`, so `in` works as a condition too. (In Pack 3 you'll use `in` with **lists**, collections of many values.)

**Predict.**

```quiz
`"an" in "banana"`
- False
* True
```

```quiz
`"n" not in "banana"`
* False
- True
? "banana" does contain "n", so `not in` gives False.
```

## 5 · Turn a rule into one condition

**Rule:** "A visitor may enter the pool if they are 18 or older, or if they are under 18 and came with a guardian."

Here it is as one condition, for one visitor. `guardian` is `True` if they came with a guardian:

```runbox
age = 14
guardian = True
allowed = age >= 18 or (age < 18 and guardian)
print(age, guardian, allowed)
```

```output
14 True True
```

Now change the first two lines and predict each answer before you check: a 25-year-old with no guardian (`age = 25`, `guardian = False`), and a 14-year-old with no guardian. You should get `True` and then `False`.

```quiz
`age = 14`, `guardian = False`. What is `allowed`?
- True
* False
? 14 >= 18 is False, and (True and False) is False, so `or` gets False on both sides.
```

**Independent practice** A library kiosk lets someone borrow a book if they have an active card **and** either the front desk is open **or** a staff member is at the kiosk. Make three variables (`active_card`, `desk_open`, `staff_here`) and write one condition. Find a set of values where removing the brackets changes the answer.

## 6 · Exit ticket

In two sentences: **What does short-circuiting mean, and how can it prevent an error? With `and`, which side should hold the safety check?** Save your answer to `submissions/lesson_005_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 5 minutes): from the Python tutorial, **5.7 More on Conditions** at [docs.python.org/3/tutorial/datastructures.html](https://docs.python.org/3/tutorial/datastructures.html#more-on-conditions). Skip the parts about sequences; you'll meet those later.

**Coming up:** On {date:class-L006}, continue with [Lesson 006: checking what the user types](class_006.html).

Python Tutorial · More on Conditions | https://docs.python.org/3/tutorial/datastructures.html#more-on-conditions
