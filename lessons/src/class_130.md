---
format: deep
prereq: Lesson 129 (keeping claims tied to evidence), Lesson 126 (abstaining with a desk offer) and Lesson 120 (counting with `Counter`).
recall-answer: `reply` returns **`"DESK"`**. The three sources hold two **distinct** values, `18:00` and `17:00`, so the evidence conflicts and the router abstains. A majority vote is not safe, because duplicate copies of one outdated notice could outvote the correct source.
recall-check: ["desk|abstain|staff", "distinct|differ|disagree|conflict|two values|two times|more than one|majority|duplicate|outdated|stale"]
---
**What you'll be able to do after this lesson**

- Fix which label counts as positive before you count anything.
- Name the four cells of a confusion matrix: true positive, false positive, false negative and true negative.
- Count the cells from (reference, prediction) pairs with `Counter`, and check that they add up.
- Explain why a high overall accuracy can hide a router that never finds the rare case.
- Explain why reference labels must be assigned independently of the predictions.

**Recall · 2 minutes** In Lesson 129, sources B1 and B2 say Bay closes at `18:00` and source B3 says `17:00`. What does `reply` return, and why doesn't the majority value win?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a good score for the wrong reason

Meridian Library is considering a new FAQ router, and the director wants a fair comparison with the rules baseline before anything changes. The candidate predictions in this pack are **invented teaching fixtures**: no real model has been trained or measured.

Start with a warning. Imagine 95 location questions and five hours questions. A router sends everyone to the location page. How many routes are correct? How many hours questions reach the hours page? Write both numbers down before you read on.

The router is right 95 times out of 100, and it never helps a single visitor who asked about hours. One number hid two very different kinds of error. Today you'll separate those errors and build a **confusion matrix** by hand.

## 1 · Fix the meaning of positive

Use only questions that an independent reviewer has labeled **H** for hours or **L** for location. For this exercise every prediction is also H or L; the next two lessons add desk offers. Call H the **positive** class. That is a counting convention, not a judgment that hours questions matter more.

Draw a grid with the true labels down the side and the predicted labels across the top:

- An actual H predicted H is a **true positive** (TP).
- An actual L predicted H is a **false positive** (FP).
- An actual H predicted L is a **false negative** (FN).
- An actual L predicted L is a **true negative** (TN).

In each name, the word *positive* or *negative* describes the **prediction**, and *true* or *false* says whether the prediction matched the reference label.

**Predict.**

```quiz
H is positive. A location question is routed to the hours page. Which cell grows?
- True negative
- False negative
* False positive
```

```quiz
An hours question is routed to the location page. Which cell grows?
* False negative
- False positive
- True positive
```

## 2 · Count the four cells

Before you trace the code, put a tally in your grid for every pair. The first item of each pair is always the **reference** label, and the second is the **prediction**.

```python
from collections import Counter

pairs = [("H", "H"), ("L", "H"), ("H", "L"),
         ("L", "L"), ("L", "H"), ("H", "H")]
counts = Counter(pairs)
for actual in ("H", "L"):
    print(actual, counts[actual, "H"], counts[actual, "L"])
print(sum(counts.values()))
```

`Counter(pairs)` counts each distinct tuple. `counts[actual, "H"]` looks up the tuple `(actual, "H")`, and a pair that never occurred counts as `0` instead of raising `KeyError`. So each printed row is one row of your grid: the actual label, then how many were predicted H, then how many were predicted L.

The H row prints `H 2 1`: two hits and one miss. The L row prints `L 2 1`: two location questions wrongly sent to hours and one correct location route. The last line prints `6`, one count per pair. The **diagonal** (TP and TN) holds three correct decisions in six cases. The off-diagonal cells tell you the **direction** of each error, which overall accuracy throws away.

**Predict.**

```quiz
In the grid from this code, how many false positives are there?
- One
* Two
- Three
```

```quiz
Why does `counts["L", "L"]` give a number even if no such pair had occurred?
- `Counter` adds every possible pair when it is created
- The loop only asks for keys that exist
* A `Counter` returns `0` for a missing key instead of raising `KeyError`
```

## 3 · Diagnose: two ways a matrix misleads

**Swapped order.** Suppose a teammate builds the pairs as (prediction, reference) instead. Count the same six decisions that way. The diagonal does not change, so the number correct is still three. The off-diagonal counts trade places, though: every false positive is reported as a false negative and the reverse. Here the code's two false positives and one false negative would be reported as one false positive and two false negatives, a different story about the router with no error message. State the order of each pair once, and keep to it.

**Copied labels.** Suppose an evaluator sees the candidate's prediction before labeling a vague request, and simply copies it. Every copied case lands on the diagonal, so the reported score goes up without the router getting any better. To prevent that:

- label cases independently, before anyone sees the predictions,
- document ambiguous cases instead of quietly picking an answer,
- keep a separate set of cases for the final evaluation, used only after the rules are chosen.

**Predict.**

```quiz
If the pairs were stored as (prediction, reference), what would stay the same?
- The false positive count
* The number of correct decisions on the diagonal
- Nothing at all
```

```quiz
Why should reference labels be assigned before anyone views the predictions?
- So the matrix can be computed faster
- Because `Counter` needs the labels in a fixed order
* Seeing the proposed answer can sway the reviewer and inflate agreement
```

## 4 · Worked example: a checked matrix function

This function returns the cells in a fixed order, TP, FP, FN, TN, and refuses any label other than H or L. It runs on a week of nine fixture cases, an empty list and a list of misses only. Predict every line, then press **Show example output**.

```runbox
# Worked example: four cells, validated and reconciled
from collections import Counter

def matrix(pairs):
    for actual, predicted in pairs:
        if actual not in ("H", "L") or predicted not in ("H", "L"):
            raise ValueError(f"unexpected pair {actual!r}, {predicted!r}")
    counts = Counter(pairs)
    return (counts["H", "H"], counts["L", "H"],
            counts["H", "L"], counts["L", "L"])

week = [("H", "H"), ("L", "L"), ("L", "H"), ("H", "L"), ("L", "L"),
        ("L", "H"), ("L", "L"), ("H", "H"), ("L", "L")]
cells = matrix(week)
print("week", cells, sum(cells) == len(week))
print("correct", cells[0] + cells[3], "of", len(week))
print("empty", matrix([]))
print("misses only", matrix([("H", "L"), ("H", "L")]))
try:
    matrix([("H", "DESK")])
except ValueError as error:
    print("rejected:", error)
```

```output
week (2, 2, 1, 4) True
correct 6 of 9
empty (0, 0, 0, 0)
misses only (0, 0, 2, 0)
rejected: unexpected pair 'H', 'DESK'
```

The week has two hits, two location questions sent to hours, one missed hours question and four correct location routes. The four cells add up to the nine pairs, which is the reconciliation check: if they ever disagree, some pair was dropped or counted twice. The empty list gives four zeros instead of crashing. The list of misses fills only the FN cell. `DESK` is not a valid prediction yet, so the function raises `ValueError` instead of silently ignoring it.

Now reverse each pair in `week` so that the prediction comes first, and predict the new tuple before you run it. Which two cells swap?

## 5 · The confusion matrix on one card

**Predict.**

```quiz
A router labels all 100 cases correctly except for its five hours questions, which it sends to location. Which statement is accurate?
- Accuracy is 95%, so the router serves hours questions well
* Accuracy is 95%, yet it finds none of the hours questions
- Accuracy can't be computed without a desk option
```

| Actual | Predicted | Cell |
|---|---|---|
| H | H | true positive (TP) |
| L | H | false positive (FP) |
| H | L | false negative (FN) |
| L | L | true negative (TN) |
| any | any | TP + FP + FN + TN = number of valid pairs |

The rule for the day: **fix the positive class and the order of each pair before you count. Report all four cells, not just the diagonal, and label the cases before you see the predictions.**

**Independent practice** Write your own function that returns the four counts in the order TP, FP, FN, TN. Test an empty list and a list containing only one kind of error, such as two false positives. Check that the cells sum to the number of valid input pairs. Decide how to reject an unexpected label, and write one sentence explaining your choice.

## 6 · Exit ticket

In two or three sentences: **Return to the 100-question opening example. Write its four counts, TP, FP, FN and TN, and explain why overall accuracy alone is inadequate.** Save your answer to `submissions/lesson_130_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Counter objects](https://docs.python.org/3.12/library/collections.html#collections.Counter) in the `collections` documentation. Find the sentence explaining that a missing element counts as zero, and look at `total()`, which could replace `sum(counts.values())`. Pairs with Sections 2 and 4.

**Coming up:** HW-047, precision and recall, is due **{date:homework-HW-047}, 11:59 p.m. CT**. On {date:class-L131}, continue with [Lesson 131: check the denominators](class_131.html), which turns these cells into precision and recall.

Python 3.12 · Counter objects | https://docs.python.org/3.12/library/collections.html#collections.Counter
