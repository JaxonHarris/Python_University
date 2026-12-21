---
format: deep
prereq: Lesson 130 (the confusion matrix), Lesson 126 (abstaining with a desk offer) and Lesson 129 (keeping claims tied to evidence).
recall-answer: With H as the positive class, a location question routed to hours adds a **false positive**, and an hours question routed to location adds a **false negative**. The word positive or negative describes the prediction.
recall-check: ["false positive|\\bfp\\b", "false negative|\\bfn\\b"]
---
**What you'll be able to do after this lesson**

- Compute precision and recall for H from the cells of a confusion matrix.
- Name the denominator of each measure, and the population it describes.
- Tell an undefined result, reported as `None`, apart from a measured zero.
- Report recall over automatic decisions and over all cases when the router can refer visitors to the desk.
- Explain how referring hard cases can raise a reported fraction while no extra visitor is helped.

**Recall · 2 minutes** In Lesson 130, H was the positive class. Which cell grows when a location question goes to the hours page, and which grows when an hours question goes to the location page?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: which group are we asking about?

The director has two questions about the proposed router. "When it sends someone to the hours page, is that usually right?" and "Of the visitors who asked about hours, how many got there?" Both questions start from the same hits, but they divide by different groups of visitors.

Today you'll compute **precision** and **recall** for H, recognize results that cannot be computed at all, and see how desk referrals change the population being measured. The predictions are still invented fixtures, not measurements of a real model.

## 1 · Choose the denominator

**Precision** asks what fraction of predicted H routes really needed hours. Divide true positives by all predicted positives: TP / (TP + FP).

**Recall** asks what fraction of actual H cases were routed to hours. Divide true positives by all actual positives: TP / (TP + FN).

The numerator is shared. The populations are different: precision looks at the **predicted** H column, and recall looks at the **actual** H row.

With no predicted H, precision has no denominator. With no actual H, recall has no denominator. Represent either undefined result as `None`, and report the underlying counts beside it. A measured fraction of **zero** is a different finding: there were opportunities, and none succeeded.

**Predict.**

```quiz
There are three true positives and two false positives. What is precision?
- 3/3, because every true positive counts
- 2/5, because two predictions were wrong
* 3/5, because five cases were predicted H
```

```quiz
Which count appears in the recall denominator but not in the precision denominator?
* False negatives
- True positives
- False positives
```

## 2 · Try both empty cases

Read the three input counts as true positives, false positives and false negatives. Predict which results are zero and which are missing.

```python
def ratio(part, total):
    return part / total if total else None

for tp, fp, fn in [(3, 1, 3), (0, 0, 2), (0, 2, 0), (0, 0, 0)]:
    print(ratio(tp, tp + fp), ratio(tp, tp + fn))
```

`ratio` uses a **conditional expression**: `part / total if total else None`. Python evaluates the condition `total` first. A zero total is false, so the expression gives `None` and the division never runs. That is why no `ZeroDivisionError` appears.

The first row prints `0.75 0.5`: precision 3/4 and recall 3/6. The second row prints `None 0.0`: there are no H predictions, so precision is undefined, and two real H cases were missed, so recall is a measured zero. The third prints `0.0 None`: two location questions went to hours although no hours questions were asked. The last prints `None None`: there are neither actual nor predicted H cases. The last three rows all have zero true positives, yet they are three different findings.

**Predict.**

```quiz
There are four actual H cases, all routed L, and no H predictions. Which measure is undefined?
- Recall: no hours question was found
* Precision: nothing was predicted H
- Both of them
```

```quiz
There are no actual H cases, but two L cases are routed H. What is precision?
- `None`, because there are no hours questions
- 1.0, because nothing was missed
* 0.0, because both predicted H routes are wrong
```

## 3 · Diagnose: add a desk option

Lesson 126's router can decline to choose and offer the desk. Suppose four true H cases yield two H, one L and one DESK. Among the three automatic decisions, the router finds two of three hours questions. Across all four true H cases, it automatically reaches the right page twice, two of four.

Both fractions are honest, but they answer different questions, so a report must name its population: "2 of 3 automatic hours decisions" or "2 of 4 hours questions." Keep the desk offer separate from a wrong page when you later estimate costs. A visitor who is offered the desk was not sent somewhere wrong, but was not helped automatically either.

Two quick slips to avoid: writing `return part / total` without the condition crashes on an empty group, and writing `... else 0` turns "no evidence" into "measured failure."

**Predict.**

```quiz
Four true H cases give two H, one L and one DESK. What is recall over the automatic decisions only?
* 2/3
- 2/4
- 3/4
```

```quiz
What is wrong with replacing `None` with `0` when a denominator is zero?
- Nothing, because zero and `None` print the same
* It reports a measured failure where there was nothing to measure
- It makes the division raise `ZeroDivisionError`
```

## 4 · Worked example: recall over two populations

`hours_reach` returns four values: the number of true H cases, the number routed H, recall over automatic decisions and recall over all cases. It compares three policies on the same five fixture cases, then a list with no H at all. Predict every line, then press **Show example output**.

```runbox
# Worked example: recall over automatic decisions and over all cases
def ratio(part, total):
    return part / total if total else None

def hours_reach(truth, routes):
    if len(truth) != len(routes):
        raise ValueError("lists must line up")
    actual_h = sum(t == "H" for t in truth)
    auto_h = sum(t == "H" and p != "DESK" for t, p in zip(truth, routes))
    hits = sum(t == "H" and p == "H" for t, p in zip(truth, routes))
    return actual_h, hits, ratio(hits, auto_h), ratio(hits, actual_h)

truth = ["H", "H", "H", "H", "L"]
policies = {
    "mixed": ["H", "H", "L", "DESK", "L"],
    "cautious": ["H", "H", "DESK", "DESK", "L"],
    "all desk": ["DESK"] * 5,
}
for name, routes in policies.items():
    print(name, hours_reach(truth, routes))
print("no H", hours_reach(["L", "L"], ["L", "DESK"]))
```

```output
mixed (4, 2, 0.6666666666666666, 0.5)
cautious (4, 2, 1.0, 0.5)
all desk (4, 0, None, 0.0)
no H (0, 0, None, None)
```

The mixed policy is today's example: 2 of 3 automatic, 2 of 4 overall. The cautious policy refers its one miss to the desk instead, and its automatic recall jumps to a perfect `1.0`. Yet both policies route exactly two hours visitors correctly, and the all-case recall stays at `0.5`. That is **selective reporting**: referring hard cases improves the reported fraction while no extra visitor gets automatic help. The all-desk policy has no automatic decisions, so automatic recall is `None`, while all-case recall is a measured `0.0`. With no H cases at all, both are `None`.

Now change the last route in `cautious` from `"L"` to `"H"`. Predict which of the four values change, and why recall can't see this mistake.

## 5 · Precision and recall on one card

**Predict.**

```quiz
A policy sends every case to the desk. Which report is honest?
- Automatic recall is perfect, because it made no mistakes
- Automatic recall is 0.0
* Automatic recall is undefined; recall over all hours cases is a measured 0.0
```

| Measure | Formula | Question it answers |
|---|---|---|
| precision for H | TP / (TP + FP) | When it routes to hours, how often is that right? |
| recall for H | TP / (TP + FN) | Of the hours questions, how many reached hours? |
| empty denominator | `None`, with the counts | There was nothing to measure |
| measured zero | `0.0` | There were chances, and none succeeded |
| with a desk option | name the population | automatic decisions only, or all cases? |

The rule for the day: **name the denominator before you divide. Report `None` for an empty group, keep a measured zero as zero, and say which population a fraction describes.**

**Independent practice** Write a function that takes a list of truth labels and a list of routes, which may include DESK. Return the count of true H cases and how many were routed H across all inputs, including referrals. Try an all-DESK policy and a case list with no H. Compare the results with the automatic-only matrix, and write two sentences on how referring hard cases could improve a reported fraction while fewer visitors receive automatic help.

## 6 · Exit ticket

In two or three sentences: **Give one confusion matrix (TP, FP, FN, TN) with undefined precision and measured zero recall. State the operational question that each metric answers.** Save your answer to `submissions/lesson_131_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Conditional expressions](https://docs.python.org/3.12/reference/expressions.html#conditional-expressions) in the Python language reference. Find the sentence saying which part is evaluated first, and connect it to why `ratio` never divides by zero. Pairs with Sections 2 and 4.

**Coming up:** HW-047, precision and recall, is due **{date:homework-HW-047}, 11:59 p.m. CT**; its `scores` function builds on today's `ratio`. On {date:class-L132}, finish the pack with [Lesson 132: compare costs and coverage](class_132.html).

Python 3.12 · Conditional expressions | https://docs.python.org/3.12/reference/expressions.html#conditional-expressions
