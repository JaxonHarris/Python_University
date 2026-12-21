---
format: deep
prereq: Lesson 035 (unit tests, failures and errors), Lesson 023 (key functions and stable ties) and Lesson 016 (totals by key with `.get()`).
recall-answer: A **failure** (`F`) means a check ran and was false, such as `assertEqual` finding `0 != 1`. An **error** (`E`) means an unexpected exception stopped the test before its check could finish, such as `quantity("0")` raising after a `<=` bug.
recall-check: ["fail", "error|exception|raise|crash|stop"]
---
**What you'll be able to do after this lesson**

- State a report's rules before writing code: how updates combine, which rows are rejected, and how ties are ordered.
- Trace a batch from text to a ranked list and a rejection count.
- Explain why insertion order plus a stable sort keeps the first valid appearance ahead in a tie.
- Design test inputs whose order would expose a wrong tie rule.
- Name the earlier lesson behind each line of the report.

**Recall · 2 minutes** In Lesson 035, what's the difference between a test **failure** and a test **error**?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: two updates for one title

A desk receives two updates for one title. Should the second **replace** the first, **add** to it, or be **rejected**? State the rule before writing any code.

There's no single right answer, only a rule that someone has to choose and write down: a stock count might replace, a request count adds, and a duplicate invoice might be rejected. Today's report counts **requests**, so updates add. You'll trace a small report from text to a ranked list, using skills from almost every pack so far, and design a check that would catch a regression.

## 1 · Separate the decisions

Meridian Library's request report follows four rules:

- Each valid row adds its quantity to its title's total.
- A malformed or negative quantity counts as **rejected**, and processing continues with the next row.
- Titles are ranked by **descending** total.
- When totals tie, the title whose first valid row came **first** stays ahead.

For today, the reader has already parsed the CSV, and each row holds exactly two strings with a clean, non-blank ID. The lab moves those checks back into your program.

**Predict.**

```quiz
A row's quantity is `"0"`. Under these rules, what happens to it?
- It's rejected, because zero isn't positive
* It's valid: it adds 0, and its title appears in the ranking
- It's skipped without being counted anywhere
```

```quiz
Titles Z and A both total 3, and Z's first valid row came first. Which is ranked first?
- A, because it comes first alphabetically
- Either one; the rules don't say
* Z
```

## 2 · Work through one batch

```python
def by_count(pair):
    return pair[1]
def ranking(rows: list[list[str]]) -> tuple[list[tuple[str, int]], int]:
    totals = {}
    rejected = 0
    for tag, text in rows:
        try:
            n = int(text)
        except ValueError:
            rejected += 1
            continue
        if n < 0:
            rejected += 1
            continue
        totals[tag] = totals.get(tag, 0) + n
    return sorted(totals.items(), key=by_count, reverse=True), rejected
batch = [["Z", "2"], ["A", "3"], ["Z", "1"], ["M", "?"]]
print(ranking(batch))
```

Expect `([('Z', 3), ('A', 3)], 1)`. The function returns a tuple holding a list and an integer, as its hint says. Z's two rows add up to 3. M's `"?"` fails `int` and is rejected, and `continue` moves straight on to the next row.

Two features keep the tie in the right order. A dictionary remembers the order in which keys were **first inserted**, and updating Z's total later doesn't move it. Then a **stable** sort by count, from Lesson 023, keeps tied titles in that order, even with `reverse=True`.

**Predict.**

```quiz
What would `ranking([["M", "?"], ["M", "-4"]])` return?
* `([], 2)`
- `([('M', 0)], 2)`
- `([('M', -4)], 1)`
```

```quiz
In `ranking`, what does `continue` do after a rejection?
- Ends the loop
* Skips the rest of this pass and moves on to the next row
- Tries the same row again
```

## 3 · Look for hidden defects

Replace the first Z count with `"-2"` and trace again. That row is now rejected, so Z's first **valid** row comes after A's. A totals 3 and leads, Z totals 1, and there are 2 rejections.

Then try the rows A with 1, Z with 2 and A with 1. A and Z tie at 2, and A's first valid row came first, so A leads. But an **alphabetical** tie rule would also put A first, so this batch can't tell the right rule from the wrong one. To expose an alphabetical tie rule, the tied title that arrives first must come **later** in the alphabet, as Z does in the original batch.

**Predict.**

```quiz
With the first Z count changed to `"-2"`, what does `ranking` return?
- `([('Z', 1), ('A', 3)], 2)`
- `([('Z', 3), ('A', 3)], 1)`
* `([('A', 3), ('Z', 1)], 2)`
```

```quiz
Which batch would catch a report that breaks ties alphabetically?
* `[["Z", "2"], ["A", "2"]]`
- `[["A", "2"], ["Z", "2"]]`
- `[["A", "1"], ["Z", "2"]]`
? The right rule puts Z first, the wrong one A.
```

## 4 · Worked example: check your traces

Here is `ranking` without its hint, run on the original batch, the two batches from Section 3, and one more with a zero. Predict all four lines from your traces, then press **Show example output**.

```runbox
# Worked example: check your traces from Sections 2 and 3
def by_count(pair):
    return pair[1]

def ranking(rows):
    totals = {}
    rejected = 0
    for tag, text in rows:
        try:
            n = int(text)
        except ValueError:
            rejected += 1
            continue
        if n < 0:
            rejected += 1
            continue
        totals[tag] = totals.get(tag, 0) + n
    return sorted(totals.items(), key=by_count, reverse=True), rejected

print(ranking([["Z", "2"], ["A", "3"], ["Z", "1"], ["M", "?"]]))
print(ranking([["Z", "-2"], ["A", "3"], ["Z", "1"], ["M", "?"]]))
print(ranking([["A", "1"], ["Z", "2"], ["A", "1"]]))
print(ranking([["K", "0"], ["M", "?"], ["M", "-4"]]))
```

```output
([('Z', 3), ('A', 3)], 1)
([('A', 3), ('Z', 1)], 2)
([('A', 2), ('Z', 2)], 0)
([('K', 0)], 2)
```

The second line confirms that a rejected row doesn't hold a place in the tie order: Z's first valid row came after A's. The third is the batch an alphabetical rule would pass by accident. The last shows a valid zero: K appears in the ranking with 0, while M's two bad rows appear only in the rejection count.

Now change `reverse=True` to `reverse=False`, and predict all four lines before you run it. Which lines don't change, and why?

## 5 · Connect earlier skills

**Predict.**

```quiz
Which earlier skills keep Z ahead of A when both total 3?
- Binary search, from Lesson 020
* A stable sort, from Lesson 023, plus the dictionary's insertion order
- Type hints, from Lesson 034
```

| Line in `ranking` | Skill | Where you learned it |
|---|---|---|
| `for tag, text in rows:` | unpacking a pair | Lesson 014 |
| `n = int(text)` inside `try` | catching a failed conversion | Lesson 030 |
| `continue` | skipping to the next pass | Lesson 009 |
| `totals.get(tag, 0) + n` | totals by key | Lesson 016 |
| `sorted(..., key=by_count, reverse=True)` | key functions and stable ties | Lessons 022 and 023 |
| `return ..., rejected` | returning a pair | Lesson 014 |
| `-> tuple[list[tuple[str, int]], int]` | type hints | Lesson 034 |

The rule for the day: **write the rules down first, then test the rows whose order would expose a wrong rule.**

**Independent practice** Write a `unittest` method that checks the original result, including its order, and a second one for a batch with only invalid quantities. For each, name the smallest code change that would make it fail. Finally, decide whether binary search by title would work on the ranked list, and state which property would have to hold first.

## 6 · Exit ticket

In two or three sentences: **Explain to a branch manager why a rejected row differs from a valid zero. Name one place where your test checks a business rule, and one assumption about the input that still needs a separate check.** Save your answer to `submissions/lesson_036_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **Sort Stability and Complex Sorts** in the Python Sorting HOWTO at [docs.python.org/3/howto/sorting.html](https://docs.python.org/3/howto/sorting.html#sort-stability-and-complex-sorts), again. This time, notice how sorting in several passes relies on stability. Then use the [12-week review sheet](review.md) for retrieval practice. Pairs with Sections 2 and 3.

**Coming up:** HW-015 is due **{date:homework-HW-015}, 11:59 p.m. CT**. The Pack 12 lab, a catalog request audit like today's report, and the Pack 12 quiz are on **{date:lab-Week-12}**. Pack 13 starts on {date:class-L037} with [Lesson 037: Unicode and UTF-8 budgets](../week_13/class_037.html).

Python Sorting HOWTO · Sort Stability and Complex Sorts | https://docs.python.org/3/howto/sorting.html#sort-stability-and-complex-sorts
