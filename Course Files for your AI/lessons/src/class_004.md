---
format: deep
recall-answer: `==` (two equals signs) asks "are these equal?" and gives `True` or `False`. A single `=` points a name at a value.
recall-check: ["=="]
prereq: Lesson 002 (types, math and error messages) and Lesson 003 (variables, `=` and `==`).
---
**What you'll be able to do after this lesson**

- Write an `if` / `elif` / `else` chain that picks one of several actions.
- Say what a **condition** is and why it must give `True` or `False`.
- Spot the two indentation mistakes that change what a program does.
- Trace a four-way chain by hand: which part runs, and why the others don't.

**Recall · 2 minutes** Which symbol asks "are these two values equal?"

Use 20 minutes for the explanations, predictions and examples. Leave six minutes to practice on your own and two for the exit ticket.

## 1 · The condition

So far every line of your programs has run, top to bottom. Today your programs start making **decisions**: run some lines only when something is true.

A **condition** is a question whose answer is `True` or `False`, such as `temp > 30`. An `if` line asks the question. The indented lines under it, called a **block**, run only when the answer is `True`:

```python
>>> temp = 31
>>> if temp > 30:
...     print("It's hot")
It's hot
```

The `...` is the interactive prompt's way of saying "keep typing, this block isn't finished". In a `.py` file you just write the lines.

Three rules, and Python enforces all of them:

- The condition must give `True` or `False`. Comparisons like `>`, `<` and `==` do that.
- The `if` line ends with a colon `:`.
- The block under it is **indented**: pushed right by 4 spaces. Indentation isn't decoration in Python. It's how Python knows which lines belong to the `if`.

## 2 · `if`, `elif`, `else`

Most decisions have more than two outcomes. Python lets you chain them. `elif` is short for "else if": check another condition. `else` means "none of the above".

```python
score = 82
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
else:
    print("F")
```

How Python runs it: it checks each condition from the top. It runs the block of the **first** condition that's `True`, then skips the rest of the chain. `else` runs only if every condition above it was `False`.

So the order matters. If the chain checked `score >= 70` first, a score of 95 would print `C`, because `95 >= 70` is `True` and Python would stop looking.

**Predict, then check.**

? Python stops at the first true condition, and 95 >= 70 is True.
```quiz
With `score = 82`, what does the chain above print?
* `B`
- `C`
- `B` and then `C` (both blocks run)
? 82 >= 90 is False, 82 >= 80 is True, so Python prints B and skips the rest.
```

```quiz
If the chain checked `score >= 70` first, what would a score of 95 print?
- `A`, because Python picks the best match
* `C`, because the first true condition wins
```

## 3 · The two classic mistakes

| Mistake | What happens |
|---|---|
| Missing the colon: `if x > 5` | `SyntaxError: expected ':'`. Python stops before running anything. |
| Wrong indentation | `IndentationError`, or worse, no error at all. A line that isn't indented runs every time, whatever the condition says. There's no error message to warn you. |

**Rule of thumb:** the indentation shows which lines belong to the `if`. Every line in a block starts with the same number of spaces. The first line that *isn't* indented is back outside the `if`, and it always runs.

**Predict the output.**

```python
x = 10
if x > 5:
    print("big")
print("done")
```

```quiz
What does this print?
* `big` then `done`
- `big` only
```

```python
x = 3
if x > 5:
    print("big")
print("done")
```

```quiz
And with `x = 3`?
- `big` then `done`
* `done` only
? `print("done")` isn't indented, so it's outside the `if` and always runs.
```

## 4 · Trace a chain by hand

For each value of `n`, decide which line prints. Do it on paper first.

```python
n = __
if n < 0:
    print("negative")
elif n == 0:
    print("zero")
elif n % 2 == 0:
    print("positive even")
else:
    print("positive odd")
```

Values to try: `n = -3`, `n = 0`, `n = 8`, `n = 7`. (Remember from Lesson 002: `n % 2 == 0` means `n` divides by 2 with nothing left over, so it's even.)

Check one of them below. The example uses `n = 8`. Once you've checked it, change `8` to each of the other values and predict again. (If you can't run code yet, trace each one on paper.)

```runbox
n = 8
if n < 0:
    print("negative")
elif n == 0:
    print("zero")
elif n % 2 == 0:
    print("positive even")
else:
    print("positive odd")
```

```output
positive even
```

```quiz
With `n = 7`, which line prints?
* `positive odd`
- `positive even`
? 7 % 2 is 1, so the third condition is False and `else` runs.
```

```quiz
With `n = 0`, why doesn't `positive even` print, even though `0 % 2 == 0` is True?
- Because 0 isn't a number
* Python already ran the `zero` block and skipped the rest of the chain
```

**Independent practice** A thermometer reads a temperature. Write a three-way decision that prints `low` below 18, `normal` from 18 to 25, and `high` above 25. Test your program with 17, 18, 25 and 26. The values right at the cutoffs are where mistakes hide.

## 5 · Exit ticket

In two sentences: **Why must an `if` condition give `True` or `False`? What does Python do with the block when the condition is `False`?** Save your answer to `submissions/lesson_004_exit.txt`.

## 6 · Before next class

**Reading** (free, official, about 5 minutes): from the Python tutorial, **4.1 if Statements** at [docs.python.org/3/tutorial/controlflow.html](https://docs.python.org/3/tutorial/controlflow.html#if-statements).

**Coming up:** On {date:class-L005}, continue with [Lesson 005: comparisons and true/false logic](class_005.html), where you'll combine conditions with `and`, `or` and `not`.

Python Tutorial · if Statements | https://docs.python.org/3/tutorial/controlflow.html#if-statements
