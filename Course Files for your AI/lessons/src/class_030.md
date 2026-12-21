---
format: deep
prereq: Lesson 029 (methods that must return an answer), Lesson 018 (checking text before `int()`) and Lessons 010–011 (opening files with `with open(...)`).
recall-answer: `len(self)` asks the cart for its own length, which calls `__len__` again, and again, until Python raises `RecursionError`. `len(self.tags)` asks a **different** object, the list, which already knows its length.
recall-check: ["recursion|again|itself|forever|loop|never (end|stop)|infinite|list|different"]
---
**What you'll be able to do after this lesson**

- Explain what happens when an **exception** is raised and nothing handles it.
- Use `raise` to reject a value that breaks your own rule.
- Wrap a risky step in `try` and `except`, and use `else` for the success path.
- Place a handler so that one bad row doesn't stop the rows after it.
- Tell an empty file apart from a missing one, and keep other errors visible.

**Recall · 2 minutes** In Lesson 029, why must `__len__` return `len(self.tags)` rather than `len(self)`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: one bad row

A batch of quantities arrives as text: `"2"`, `"-1"`, `"two"` and `"0"`. Recall Lesson 018: what happens when `int` receives the text `"two"`? Should the valid row after it be ignored?

`int("two")` raises `ValueError`, and without a handler the program stops right there, so the valid `"0"` is never counted. Lesson 018 avoided that by checking the text before converting it. Today you'll use Python's own error mechanism: reject an invalid value, recover at the right level, and tell an empty input apart from a missing file.

## 1 · Separate detection from recovery

An **exception** is Python's word for an error that happens while the program runs. It stops the usual line-by-line order. A function can use `raise` to report a problem to whoever called it. Python then looks for a matching **handler**: first in the current function, then in its caller, and so on outward. With no match, the exception travels all the way out and ends the program with a **traceback**.

Put the operation that might fail inside `try`. Use `except` to name the failure you know how to handle. In the code below, two different things can go wrong: `int()` fails on `"two"` before your own rule even runs, and your rule raises on `-1`. For this row both mean the same thing, an unsuitable quantity, so one `except ValueError` handles both.

**Predict.**

```quiz
What does `raise ValueError("negative quantity")` do inside a function?
- Prints the message and carries on
- Returns the message as a string
* Stops the function and reports the problem to the caller
```

```quiz
An exception is raised, and no `except` anywhere matches it. What happens?
* The program stops with a traceback
- Python skips that line and continues
- The function returns `None`
```

## 2 · Reject one row at a time

```python
def quantity(text):
    n = int(text)
    if n < 0:
        raise ValueError("negative quantity")
    return n
for raw in ["2", "-1", "two", "0"]:
    try:
        count = quantity(raw)
    except ValueError:
        print("rejected")
    else:
        print("accepted", count)
```

Expect `accepted 2`, two `rejected` lines, then `accepted 0`. The `else` part runs only when the `try` part finished **without** an exception, so a failed row never reuses an earlier count. Zero is accepted, because the rule rejects only negatives.

Now, on paper, move the `try` outside the loop, so the whole loop sits inside it. The first rejection jumps straight to the handler, **after** the loop, so `"two"` and `"0"` are never processed.

**Predict.**

```quiz
What does `quantity(" 7 ")` return?
- It raises `ValueError`
* `7`
- `" 7 "`
? `int` ignores spaces around the digits.
```

```quiz
With the `try` moved outside the loop, how many `accepted` lines print?
- 2
- 0
* 1
? The first rejection ends the whole loop.
```

## 3 · Handle a missing file

```python
def read_batch(path):
    try:
        with open(path, encoding="utf-8") as source:
            return source.read().splitlines()
    except FileNotFoundError:
        return None
rows = read_batch("meridian_demo_missing_030.txt")
if rows is None:
    print("No batch received")
else:
    print("Rows", len(rows))
```

Run it in a fresh practice folder. With the file absent, `open` raises `FileNotFoundError`, the handler returns `None`, and you see `No batch received`. Now create an **empty** file with that exact name and run it again: you see `Rows 0`. Zero rows and no file are different facts, and `None` keeps them apart. A manager should hear "the batch never arrived", not "the batch was empty".

The `with` block closes the file even when `return` leaves it early. Other failures, such as denied access, aren't caught here, so they stay visible instead of being disguised as a missing file.

**Predict.**

```quiz
The file exists but is empty. What does `read_batch` return?
* `[]`, an empty list
- `None`
- It raises `FileNotFoundError`
? The program prints `Rows 0`.
```

```quiz
Why test `rows is None` rather than `if not rows`?
- `is None` runs faster
* `not rows` is also true for an empty list
- `not rows` raises an error when `rows` is `None`
? An empty file would look missing.
```

## 4 · Worked example: where the handler sits

The same rows go through `quantity` twice: once with the handler inside the loop, once with the whole loop inside `try`. Predict both lines, then press **Show example output**.

```runbox
# Worked example: the handler's position decides which rows survive
def quantity(text):
    n = int(text)
    if n < 0:
        raise ValueError("negative quantity")
    return n

rows = ["3", "x", "-1", "6", " 2 "]

total = 0
rejected = 0
for raw in rows:
    try:
        count = quantity(raw)
    except ValueError:
        rejected += 1
    else:
        total += count
print("inside the loop:", total, "units,", rejected, "rows rejected")

total = 0
try:
    for raw in rows:
        total += quantity(raw)
except ValueError:
    print("around the loop: stopped with", total, "units")
```

```output
inside the loop: 11 units, 2 rows rejected
around the loop: stopped with 3 units
```

The first version handles each row inside the loop, so a bad row costs only itself: 11 units accepted, and 2 rows rejected. The second wraps the whole loop, so the first bad row, `"x"`, ends the loop with only 3 units counted. Same function, same rows: only the handler's position changed.

Now edit `rows` so that the only bad row is the last one, and predict both lines before you run it.

## 5 · Exceptions on one card

**Predict.**

```quiz
What happens when the loop in Section 2 meets the row `"3.5"`?
- `quantity` returns `3`
- `quantity` returns `3.5`
* `int` raises `ValueError`
? The row is rejected.
```

| Piece | Example | What it does |
|---|---|---|
| `raise` | `raise ValueError("negative quantity")` | stops the function and reports a problem to its caller |
| `try` | `count = quantity(raw)` inside `try:` | runs a step that might fail |
| `except` | `except ValueError:` | handles only the failure it names |
| `else` | `print("accepted", count)` inside `else:` | runs only when the `try` part finished without an exception |
| `None` for absent | `return None` on `FileNotFoundError` | keeps "no file" apart from "empty file" |

The rule for the day: **raise where you detect a problem; handle it where you know what to do next. Name the exception you expect, and let the others stay visible.**

**Independent practice** In a fresh practice folder, make a file with 4, bad, -3 and 2 on separate lines. Pass its filename to `read_batch`. When the file is present, process its lines with `quantity`, keeping a total and a separate count of rejected rows; predict both numbers first. Then check the missing, empty and all-invalid cases. Never print a raw row or the path in the summary.

## 6 · Exit ticket

In two or three sentences: **Explain why a broad handler that turns every error into an empty list could mislead a manager. Where should the quantity handler go if the next row must still be processed?** Save your answer to `submissions/lesson_030_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **Handling Exceptions** and **Raising Exceptions** in the Python tutorial at [docs.python.org/3/tutorial/errors.html](https://docs.python.org/3/tutorial/errors.html#handling-exceptions). Pairs with Sections 1 and 2.

**Coming up:** HW-013 is due **{date:homework-HW-013}, 11:59 p.m. CT**; its `add` method raises `ValueError` for a blank tag, as `quantity` does for a negative. The Pack 10 lab, a Meridian archive that may be missing, empty or damaged, and the Pack 10 quiz are on **{date:lab-Week-10}**. Pack 11 starts on {date:class-L031} with [Lesson 031: importing a module](../week_11/class_031.html).

Python Tutorial · Handling Exceptions | https://docs.python.org/3/tutorial/errors.html#handling-exceptions
