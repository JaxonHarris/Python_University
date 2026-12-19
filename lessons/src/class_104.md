---
format: deep
prereq: Lesson 103 (good and eligible counts for a service indicator).
recall-answer: Both are **eligible**, so both count in the **denominator**. Neither is good: the late reply missed the 200-millisecond limit and the rejected request got no answer, so both are **bad** outcomes and stay out of the good count.
recall-check: ["bad|fail|not good|miss|not in the good|numerator", "denominator|eligible|count"]
---
**What you'll be able to do after this lesson**

- Convert "at least 99.5 percent good" into a whole number of allowed bad events.
- Compute the allowance with floor division, `total // 200`, and a signed balance.
- Decide whether a window meets the target with integer arithmetic instead of a rounded percentage.
- Tell meeting the target apart from having room for more failures.
- Explain why the reporting window must be chosen before the results are seen.

**Recall · 2 minutes** In Lesson 103, a correct reply arrives in 201 milliseconds and another request is rejected at the queue. How does each one affect the good count and the eligible count?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: is one failure allowed?

Compare one bad result in 199 requests with one in 200. Both success rates may display as 99.5 percent at one decimal place. Today you will decide precisely which windows meet the target and how much room remains for failures.

The exact rates are 198/199, about 99.497 percent, and 199/200, exactly 99.5 percent. Rounded to one decimal place, they look identical. Only one of them meets a target of at least 99.5 percent.

## 1 · Convert the objective to whole events

At least 99.5 percent good means at most 0.5 percent bad. That allowance is one event per 200 eligible requests. For a complete window containing n requests, the largest allowed number of bad events is n divided by 200, rounded down. A partial failure cannot occur in this event model.

In Python, `n // 200` is floor division: for two integers it returns the largest integer not greater than the true quotient. For the non-negative counts used here, that means "divide and drop the remainder", so `599 // 200` is `2` and `600 // 200` is `3`. The result is an `int`, so no floating-point value is involved.

Call that allowance the error budget. Subtract observed bad events to obtain a signed balance. A negative value measures the overrun. A zero balance meets the target exactly in terms of allowed whole failures. It leaves no spare failure at this fixed volume. For small samples even a perfect run may have zero allowance.

**Predict.**

```quiz
A complete window has 599 eligible requests. How many bad events does the 99.5 percent target allow?
* 2, because `599 // 200` is 2
- 3, because 599 is close to 600
- 2.995, because 0.5 percent of 599 is 2.995
```

```quiz
A complete window of 150 requests has no bad events. What is its balance?
* 0: it meets the target, with no spare failure
- 1: a perfect run always leaves room for one failure
- It cannot be computed, because 150 is less than 200
```

## 2 · Compare exact decisions

Predict which windows pass before looking at a rounded percentage. Assume valid counts and a nonempty window.

```python
for total, bad in [(199, 1), (200, 1), (400, 1), (400, 3)]:
    allowance = total // 200
    balance = allowance - bad
    meets = 200 * bad <= total
    print(total, bad, balance, meets)
```

The first window exceeds its allowance by one. The second uses its entire allowance. The third has one event left. The fourth exceeds its allowance by one. Multiplying both sides of the rate comparison by the positive denominator avoids a rounding decision.

Here is that step written out. The target `bad / total <= 0.005` is the same as `bad / total <= 1 / 200`. Multiplying both sides by `200 * total`, which is positive, gives `200 * bad <= total`. Both sides are integers, so Python compares them exactly. The four printed lines are `199 1 -1 False`, `200 1 0 True`, `400 1 1 True` and `400 3 -1 False`. For whole counts, `meets` is true exactly when `balance` is zero or more.

**Predict.**

```quiz
Why does the code test `200 * bad <= total` instead of comparing a rounded percentage with 99.5?
* It is the same comparison multiplied by a positive number, and it uses only exact integers
- It runs faster, but gives different answers near the boundary
- Python cannot divide two integers
```

```quiz
What does the line for `(400, 3)` print?
* `400 3 -1 False`
- `400 3 1 True`
- `400 3 -1 True`
```

## 3 · Keep the window fixed

Suppose yesterday had 100 requests with one failure and today had 100 with none. Calculate the daily decisions and then the pooled decision. These reports answer different questions. Combining days after seeing the results can hide a missed daily target. Choose the reporting window in advance.

Each day has an allowance of `100 // 200`, which is 0. Yesterday's balance is -1, a miss. Today's is 0, a pass with nothing spare. Pooled, the two days have 200 requests, an allowance of 1 and one failure, so the balance is 0 and the pooled report passes. Both calculations are correct. Picking whichever one looks better after the fact is the problem.

**Predict.**

```quiz
The policy names a daily window. Yesterday had 100 requests with one failure. Did yesterday meet the target?
* No: the allowance is 0, so the balance is -1
- Yes: pooled with today, the two days meet the target
- Yes: 99 percent rounds up to 99.5 percent
```

## 4 · Worked example: what rounding hides

This loop prints the rate the way a dashboard would, next to the exact decision. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: displayed percentage next to the exact decision
for total, bad in [(199, 1), (200, 1), (600, 2), (400, 3)]:
    shown = f"{(total - bad) / total:.1%}"
    balance = total // 200 - bad
    meets = 200 * bad <= total
    print(total, bad, shown, balance, meets)
```

```output
199 1 99.5% -1 False
200 1 99.5% 0 True
600 2 99.7% 1 True
400 3 99.2% -1 False
```

The first two lines display the same percentage but reach opposite decisions. The format specification `.1%` multiplies by 100 and rounds to one decimal place, and 99.497 rounds to 99.5. The decision comes from whole counts, so it does not depend on how the number is shown. The third window meets the target with one spare event. The fourth misses by one.

Now add `(800, 4)` and `(1000, 6)` to the list. Predict the displayed percentage, the balance and the decision for each before you run it.

## 5 · The error budget on one card

**Predict.**

```quiz
A complete window has 800 requests and four bad events. Which statement is accurate?
* It meets the target, and its balance is 0, so no spare failure remains
- It misses the target, because four failures is more than 0.5 percent
- It meets the target with four spare failures
```

| Code or term | Meaning for a 99.5 percent target |
|---|---|
| `total // 200` | allowance: the most bad events a complete window may contain |
| `total // 200 - bad` | signed balance: spare events if positive, overrun if negative |
| balance `0` | meets the target with nothing spare |
| `200 * bad <= total` | the exact pass test, with no rounding |
| `f"{rate:.1%}"` | display only; never the basis for the decision |

The rule for the day: **decide with whole counts first, then round only for display. A window that meets its target with a zero balance has no room left for risk.**

**Independent practice** Write a function for a different internal target of at least 98 percent good. Express its allowance using whole-number division. Test sizes 49, 50 and 100 with one bad event. Add guards for zero volume and for a bad count greater than the total. Explain why a zero denominator cannot prove success.

## 6 · Exit ticket

In two or three sentences: **Give a complete window that meets the objective with no spare failures. Describe the difference between meeting the target and having room for additional risk.** Save your answer to `submissions/lesson_104_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Binary arithmetic operations](https://docs.python.org/3.12/reference/expressions.html#binary-arithmetic-operations) in the language reference. Find the paragraph on `//`, the identity that links `//` and `%`, and what happens when the right operand is zero. Pairs with Sections 1 and 2.

**Coming up:** HW-038, budget arithmetic, is due **{date:homework-HW-038}, 11:59 p.m. CT**; its `budget` function builds on today's allowance and balance. On {date:class-L105}, finish the pack with [Lesson 105: decide with incomplete evidence](class_105.html).

Python 3.12 · Floor division | https://docs.python.org/3.12/reference/expressions.html#binary-arithmetic-operations
