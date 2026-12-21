---
format: deep
prereq: Lesson 033 (conversion errors versus rule errors), Lesson 030 (`raise ValueError` and handlers) and Lesson 016 (totals by key with `.get()`).
recall-answer: `many` fails the **conversion**: `type=int` can't turn it into a number, so the parser stops the run before `main` checks anything. `-2` converts to a perfectly good integer, and then the program's own **rule** rejects it with `parser.error`.
recall-check: ["many", "-2|negative|minus|rule"]
---
**What you'll be able to do after this lesson**

- Read a **type hint** such as `list[str]`, `dict[str, int]` or `-> int`.
- Annotate a function's parameters and its return value.
- Explain why a hint never converts or checks a value while the program runs.
- Pair each hint with the conversion and range check that the data still needs.
- Spot a requirement that a hint leaves unstated, such as "exactly two fields".

**Recall · 2 minutes** In Lesson 033, `delivery.py Hill -2` and `delivery.py Hill many` both stop with an error. Which comes from the conversion, and which from the program's own rule?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: what kind of value is this?

A CSV reader hands you the fields `"Hill"` and `"12"`. Which one can you add to a numeric total immediately?

Neither, as they stand: both are **text**, and `"12"` needs `int()` first. Someone reading your function can't always see that from the code alone. Today you'll describe a function's input and output types in its first line, then show why a conversion and a range check still matter.

## 1 · Read a signature

A function's **signature** is its first line: its name, its parameters and what it returns. A **type hint**, also called an annotation, describes what a function expects and what it returns. In Python 3.9 or newer:

- `list[str]` describes a list of strings.
- `dict[str, int]` describes a dictionary with string keys and integer values.
- The part after `->` describes the intended **return** type.

Annotations communicate expectations to readers, and to optional checking tools that read code without running it. Python itself doesn't enforce them, and you need no extra tools for this lesson.

**Predict.**

```quiz
How do you read `dict[str, int]`?
- A list holding a string and an integer
- A string that contains a dictionary
* A dictionary with string keys and integer values
```

```quiz
In `def total(counts: list[int]) -> int:`, what does `-> int` describe?
* The type of value the function is meant to return
- The type of `counts`
- A conversion Python applies to the result
```

## 2 · Follow the values

```python
def branch_totals(rows: list[list[str]]) -> dict[str, int]:
    totals: dict[str, int] = {}
    for name, raw in rows:
        count = int(raw)
        if count < 0:
            raise ValueError("negative count")
        totals[name] = totals.get(name, 0) + count
    return totals
print(branch_totals([["Hill", "2"], ["Hill", "3"]]))
print(branch_totals([]))
```

Expect `{'Hill': 5}` and then `{}`. The outer list holds rows, and each inner list holds text, just as a CSV reader would give it. `int(raw)` does the conversion, and the `if` does the range check; the hints only describe the shapes.

Notice what the hint `list[list[str]]` allows: any number of strings in each row. The line `for name, raw in rows:` unpacks each row into **exactly two** names, a requirement the hint leaves unstated. A row with three fields would raise `ValueError` at that line.

**Predict.**

```quiz
What does `branch_totals([["Bay", "4"], ["Hill", "1"], ["Bay", "0"]])` return?
- `{'Bay': 0, 'Hill': 1}`
* `{'Bay': 4, 'Hill': 1}`
- `{'Bay': '40', 'Hill': '1'}`
```

```quiz
What happens with the row `["Hill", "2", "extra"]`?
- The hint rejects it before the function runs
- `"extra"` is ignored
* `ValueError`
? The row can't unpack into two names.
```

## 3 · Challenge a promise

```python
def twice(count: int) -> int:
    return count * 2
print(twice(4))
print(twice("4"))
```

The second call deliberately breaks the hint. Predict both lines, then compare. Python prints `8`, then `44`, because multiplying a string by an integer **repeats** the string. The annotation never converted `"4"` and never stopped the call. A type checker, run separately before the program, could flag that call; Python on its own simply runs it.

**Predict.**

```quiz
What does `twice("ab")` return?
* `'abab'`
- `TypeError`
- `0`
```

```quiz
`count: int` is a hint on a parameter. What does it do while the program runs?
- Converts the argument to an `int`
* Nothing
- Raises `TypeError` for a string
? It documents the expectation, and Python doesn't check it.
```

## 4 · Worked example: a hint, a conversion and a check

`add_count` updates a totals dictionary in place, so its return hint is `-> None`. The loop sends it five rows, and two are bad in different ways. `except ValueError as problem` gives the caught exception a name, so you can print its message. Predict all three lines, then press **Show example output**.

```runbox
# Worked example: a hint, a conversion and a check do different jobs
def add_count(totals: dict[str, int], name: str, raw: str) -> None:
    count = int(raw)
    if count < 0:
        raise ValueError("negative count")
    totals[name] = totals.get(name, 0) + count

totals: dict[str, int] = {}
rows = [["Hill", "2"], ["Bay", " 4 "], ["Hill", "-1"], ["Oak", "x"], ["Hill", "3"]]
for name, raw in rows:
    try:
        add_count(totals, name, raw)
    except ValueError as problem:
        print("skipped", name, problem)
print(totals)
```

```output
skipped Hill negative count
skipped Oak invalid literal for int() with base 10: 'x'
{'Hill': 5, 'Bay': 4}
```

The two skipped rows fail in different places. `"-1"` converts without trouble, so its message is your rule's own words; `"x"` fails inside `int`, so its message is Python's. `" 4 "` passes, because `int` ignores spaces around the digits. Nothing in the output came from the hints: they described every value correctly, the bad rows included.

Now add the call `add_count(totals, "Lake", 2)`, passing a number instead of text, just before the last print. Predict what happens: does the hint stop it?

## 5 · Hints on one card

**Predict.**

```quiz
A function is hinted `-> int`, but one path through it ends without a `return`. What does that path give back?
- `0`
- A `TypeError` raised by the hint
* `None`
? The hint doesn't change what the code does.
```

| Job | Done by | Example |
|---|---|---|
| describe the shapes | a hint | `rows: list[list[str]]`, `-> dict[str, int]` |
| turn text into a number | a conversion | `int(raw)` |
| enforce a business rule | your own check | `if count < 0: raise ValueError("negative count")` |
| catch a broken promise before running | an optional type checker | it could flag `twice("4")` |

The rule for the day: **a hint describes; only code converts and checks. Write all three.**

**Independent practice** Write `read_counts` to accept a list of strings and return a list of integers, with both sides annotated. Reject a negative count with `ValueError`. Try an empty list, a zero, a negative and a word, in separate calls. Which failures come from `int`, and which from your own rule? Why can't an `int` hint alone exclude a negative value?

## 6 · Exit ticket

In two or three sentences: **Annotate a function that takes branch names and returns a dictionary of occurrence counts. Give an example of an input that fits your hint but should still fail a library rule.** Save your answer to `submissions/lesson_034_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the opening section of the [`typing`](https://docs.python.org/3/library/typing.html) module documentation, including its note that Python doesn't enforce annotations. The rest of the page is reference. Pairs with Sections 1 and 3.

**Coming up:** HW-015 (bounded quantities) is due **{date:homework-HW-015}, 11:59 p.m. CT**; its first task annotates a function like today's. On {date:class-L035}, continue with [Lesson 035: repeatable tests](class_035.html).

Python Standard Library · typing | https://docs.python.org/3/library/typing.html
