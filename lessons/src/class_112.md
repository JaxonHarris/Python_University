---
format: deep
prereq: Lesson 111 (receipts and lost replies), plus earlier work with `collections.Counter`, tuples as dictionary keys and `unittest`.
recall-answer: After a lost reply the transaction had already committed, so the lookup for R7 finds the **stored receipt** row, `('Elm', 'reserved')`. The worker compares the payload and **returns that original outcome** instead of processing the command again, so stock is not decremented a second time.
recall-check: ["receipt|stored|row|elm|reserved", "original|same|instead|not .*again|no .*again|without"]
---
**What you'll be able to do after this lesson**

- Choose a small, bounded set of metric labels and count the label combinations they allow.
- Explain why a unique request token belongs in a trace, not in a metric label.
- Compare two groups by failure fraction as well as failure count.
- Write an alert rule with whole-number comparisons and a minimum volume.
- Tell sparse evidence apart from a measured zero failure rate.

**Recall · 2 minutes** In Lesson 111, the reply for R7 was lost after the transaction committed. What does the receipt lookup return when the desk retries, and what should the worker do with it?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: the quieter alert

Bay reports six failed lookups this hour and Hill reports four. Which branch has the larger failure rate? You can't tell yet: six failures out of six thousand lookups is a very different hour from four failures out of eight. Before you read on, write down the one number you would ask each branch for.

Recall what belongs in the visitor indicator: one final outcome for each eligible lookup, counted the same way for every group. Meridian Library has just moved some traffic to a new availability reader. Today you will compare two groups fairly and identify when the evidence warrants investigation. Every event in this pack is synthetic; no service is contacted.

## 1 · Choose the labels

A **metric** summarizes many observations. Group by a small set of known labels such as reader version and outcome. **Cardinality** is the number of distinct label combinations. Two versions and three possible outcomes produce at most six combinations: each version can appear with `ok`, `timeout` or `rejected`.

Adding a unique request ID to every combination could create a separate time series for every request. The metric would grow without bound, and no single series would hold enough observations to summarize anything.

Use one final outcome per eligible lookup. Include rejections and timeouts, because a lookup that never produced a result still failed the visitor. Save a synthetic correlation ID for a separate diagnostic trace when needed; Lesson 113 uses one. Never put visitor searches into metric labels. They are private, and they are unbounded too.

An **alert** directs attention to a symptom. Its presence alone cannot tell you the cause.

**Predict.**

```quiz
Labels are reader version (`old`, `new`) and outcome (`ok`, `timeout`, `rejected`). How many distinct label combinations can occur?
* Six
- Five
- Three
```

```quiz
Why keep a unique request token out of the metric labels?
* Each request could create its own series, so the number of series would grow without bound
- Counter cannot store strings as part of a key
- A token would make the failure fraction larger
```

## 2 · Compare counts with rates

The following complete sample covers the same ten minutes for both versions. Predict which has the larger number of failures and which has the larger failure fraction.

```python
from collections import Counter

rows = [("old", "ok")] * 94 + [("old", "timeout")] * 6
rows += [("new", "ok")] * 16 + [("new", "rejected")] * 4
counts = Counter(rows)
for version in ("old", "new"):
    bad = counts[version, "timeout"] + counts[version, "rejected"]
    total = bad + counts[version, "ok"]
    print(version, bad, total, bad / total)
```

`Counter(rows)` counts each `(version, outcome)` tuple, and `counts[version, "timeout"]` looks up the tuple key `("old", "timeout")`. A key that never appeared, such as `("old", "rejected")`, gives `0` instead of raising `KeyError`. That is why `bad` can add both failure outcomes for each version.

The old reader has more failures but a smaller fraction, six percent against twenty percent. The new sample has only twenty requests, so a single additional failure in place of a success would move the rate by five percentage points. Check the traffic mix before drawing conclusions.

**Predict.**

```quiz
Which has the higher bad fraction, six of 120 or three of 30?
* Three of 30: ten percent against five percent
- Six of 120, because it has more failures
- They are equal
```

```quiz
In the sample above, what is `counts["old", "rejected"]`?
* `0`, because a Counter returns zero for a missing key
- A `KeyError`
- `None`
```

## 3 · Define an alert

Suppose the desk investigates a group with at least twenty requests and at least ten percent failures. Write the comparison using integers: `total >= 20 and 10 * bad >= total`. Multiplying keeps the arithmetic exact, avoids dividing by zero when a group has no traffic and makes the boundary easy to read.

Try two failures in twenty: `20 >= 20` and `20 >= 20`, so the alert fires. Try two in nineteen: the fraction is above ten percent, but `19 >= 20` is false, so the alert stays quiet. The volume rule is there because two failures in nineteen lookups is weak evidence.

What should the operator see when a group has no observations? Distinguish sparse evidence from a measured zero failure rate. A group with `(0, 0)` has no rate at all; a group with `(0, 200)` measured zero failures. Report both numbers, not just the fraction, so the difference stays visible.

**Predict.**

```quiz
Two failures in nineteen lookups exceed ten percent. Does the lesson alert fire?
* No, because the rule also requires at least twenty requests
- Yes, because the fraction is above ten percent
- Yes, because any failure in a small group fires
```

```quiz
A version received no traffic this hour. What should the report show?
* `0` bad of `0` total and no alert, marked as no evidence rather than a zero rate
- A failure rate of 0 percent, which counts as healthy
- An alert, because the version may be down
```

## 4 · Worked example: one summary per version

This helper returns bad count, total and the alert decision for one version. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: counts and the alert rule for each version
from collections import Counter

def summary(rows, version):
    counts = Counter(rows)
    bad = counts[version, "timeout"] + counts[version, "rejected"]
    total = bad + counts[version, "ok"]
    alert = total >= 20 and 10 * bad >= total
    return bad, total, alert

rows = [("old", "ok")] * 94 + [("old", "timeout")] * 6
rows += [("new", "ok")] * 16 + [("new", "rejected")] * 4
for version in ("old", "new", "beta"):
    print(version, summary(rows, version))
print(len(Counter(rows)), "label combinations seen")
```

```output
old (6, 100, False)
new (4, 20, True)
beta (0, 0, False)
4 label combinations seen
```

Only the new reader crosses the threshold: four of twenty is exactly twenty percent, and its volume is exactly twenty. The old reader has more failures but only six percent. `beta` has no rows at all, so it reports `(0, 0, False)`: no evidence, not a healthy rate. Only four of the six possible combinations appeared, because no old lookup was rejected and no new lookup timed out.

Now remove one `("new", "ok")` row, so the new reader has 15 successes. Predict the `new` line before you run it. Then put that row back and add one `("old", "rejected")` row instead, and predict both the old line and the number of combinations.

## 5 · Outcome counts on one card

**Predict.**

```quiz
The new reader crosses the alert. What does that establish?
* A symptom worth investigating, not its cause
- That the new parser is defective
- That the old reader should be removed
```

| Idea | What to remember |
|---|---|
| Labels | small, known sets such as version and outcome |
| Cardinality | 2 versions × 3 outcomes = at most 6 combinations |
| Request token | goes in a separate trace, never a metric label |
| Fraction | `bad / total`, read together with `total` |
| Alert rule | `total >= 20 and 10 * bad >= total` |
| Empty group | `(0, 0)` is no evidence, not a zero rate |

The rule for the day: **count bounded labels, compare fractions with their totals, and treat an alert as a reason to investigate rather than a cause.**

**Independent practice** Write a function returning the failed and total counts for one version. Add a group containing only rejected requests and a version with no rows. Test both. Then describe one way that routing different kinds of traffic to the two readers could distort the comparison; for example, sending only short title lookups to the new reader.

## 6 · Exit ticket

In two or three sentences: **State which version crosses the example threshold and give one question to investigate before assigning a cause.** Save your answer to `submissions/lesson_112_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Counter objects](https://docs.python.org/3.12/library/collections.html#collections.Counter) in the `collections` documentation. Find what a Counter returns for a missing key, and what `most_common` does. Pairs with Sections 2 and 4.

**Coming up:** HW-041, reader outcome counts, is due **{date:homework-HW-041}, 11:59 p.m. CT**; its `counts` function builds on today's worked example. On {date:class-L113}, continue with [Lesson 113: build a timeline from events](class_113.html).

Python 3.12 · Counter objects | https://docs.python.org/3.12/library/collections.html#collections.Counter
