---
format: deep
prereq: Lesson 097 (timing boundaries and an injected clock), plus `sorted`, list indexing and `max` from earlier packs.
recall-answer: The fake clock returned 7,000,000 and then 9,500,000, so `measure` reported **2,500,000 ns, or 2.5 ms**. That number says **nothing** about the speed of your computer: the test chose the ticks, so it checks only the arithmetic and the order of the calls.
recall-check: ["2\\.5|2,500,000|2_500_000|2500000|two and a half", "nothing|no evidence|no information|not|n't|only|logic|arithmetic|chose|fake|structure|order"]
---
**What you'll be able to do after this lesson**

- Compute a nearest-rank p95 by hand: rank, then zero-based index.
- Use `math.ceil` to round a fractional rank up.
- Predict when a p95 first reveals a slow request, and when it hides one.
- Explain how sample size alone can move p95 without changing the worst wait.
- Report p95 with the sample size, the maximum and a threshold count, and label an empty sample.

**Recall · 2 minutes** In Lesson 097, `measure` ran with a fake clock whose ticks were 7,000,000 and 9,500,000. What duration did it report, in milliseconds, and what does that result tell you about the speed of your computer?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: can a bad wait disappear?

In Lesson 097 you learned to collect one duration per attempt. Meridian now has a hundred of them and needs one honest summary of the slow end.

One visitor waits half a second. Ninety-nine others wait ten milliseconds each. Predict whether the 95th percentile must reveal the long wait. Today you will calculate a percentile by hand, test a boundary and state what the number omits.

## 1 · Choose a convention

Sort the durations from smallest to largest. For a nonempty sample of size n, our **nearest-rank p95** is the observation at position ceil(95 × n / 100), counting positions from one. The ceiling rounds up to the next integer when the product is fractional. Subtract one to obtain the Python index.

In Python, `math.ceil(x)` returns the smallest integer greater than or equal to `x`, as an `int`. So `ceil(19.95)` is `20` and `ceil(19.0)` is `19`. For 21 observations, 95 × 21 / 100 is 19.95, the rank is 20 and the index is 19.

At least 95 percent of observations are at or below that value. Ties can make this proportion larger. Other percentile conventions interpolate between values. State the convention whenever comparing reports.

Because of rounding and ties, p95 does not promise that exactly five percent of waits lie above it. Often fewer do, and sometimes none do.

**Predict.**

```quiz
Which zero-based index gives the nearest-rank p95 of 21 sorted observations?
* 19: 19.95 rounds up to position 20, and the index is one less
- 20, because 19.95 rounds up to 20
- 18, because 95 percent of 21 is about 19 and the index is one less
```

```quiz
A report says p95 is 40 ms. Must exactly five percent of the waits be above 40 ms?
* No: rounding and ties can leave fewer, even none, above it
- Yes, that is the definition of the 95th percentile
- Yes, but only for samples of exactly 100
```

## 2 · Move the boundary

For exactly 100 observations, the target is position 95. Predict when that position first contains a slow request.

```python
from math import ceil

for slow in (1, 5, 6):
    times = [500] * slow + [10] * (100 - slow)
    rank = ceil(95 * len(times) / 100)
    ordered = sorted(times)
    print(slow, ordered[rank - 1], max(times))
```

With one or five slow requests, position 95 still holds 10. With six slow requests, just 94 are fast and p95 jumps to 500. The maximum is 500 in all three samples. Reporting p95 alone would hide the single long wait. Reporting only the maximum would hide the change in frequency.

Trace the six-slow case by position. Sorting puts the 94 fast waits at positions 1 to 94 and the six slow waits at positions 95 to 100. Position 95, index 94, is the first slow one. With five slow waits, the fast ones fill positions 1 to 95, so p95 is the last fast wait.

**Predict.**

```quiz
A sample has 95 waits of 4 ms and five of 800 ms. What is the nearest-rank p95?
* 4 ms: position 95 is the last fast wait
- 800 ms, because five percent of the waits are slow
- About 43.8 ms, the mean of the sample
```

```quiz
In the 100-observation example, which summary changes when the slow count goes from five to six?
* p95 changes from 10 to 500; the maximum stays 500
- The maximum changes from 10 to 500; p95 stays 10
- Neither changes
```

## 3 · Small samples and ties

Find p95 for 19 observations. Repeat for 20. Write the positions before choosing the indices. Use one 500 and fill every other position with 10. Explain how adding a fast observation can change p95 without improving the worst wait. A sample percentile describes these observations. It offers no guarantee for tomorrow.

For 19 observations the product 95 × 19 / 100 is 18.05, so the rank rounds up to 19: the very last position. In a small sample, p95 and the maximum can be the same observation.

**Predict.**

```quiz
For 19 sorted observations, which position is the nearest-rank p95?
* 19, the largest observation, because 18.05 rounds up
- 18, because 18.05 rounds to the nearest whole number
- 17, after subtracting one for the index
```

## 4 · Worked example: p95 beside the maximum

This program computes p95 with a guard for an empty sample, counts waits strictly above 100 ms, and repeats the small-sample experiment for 19, 20 and 21 observations with one 500 among them. Predict every column, then press **Show example output**.

```runbox
# Worked example: nearest-rank p95 beside the maximum and a count
from math import ceil

def p95(times):
    if not times:
        return None
    ordered = sorted(times)
    rank = ceil(95 * len(ordered) / 100)
    return ordered[rank - 1]

def over(times, limit=100):
    return sum(1 for t in times if t > limit)

print("n rank index p95 max over")
for n in (19, 20, 21):
    times = [500] + [10] * (n - 1)
    rank = ceil(95 * n / 100)
    print(n, rank, rank - 1, p95(times), max(times), over(times))
print(over([99, 100, 101]), p95([]))
```

```output
n rank index p95 max over
19 19 18 500 500 1
20 19 18 10 500 1
21 20 19 10 500 1
1 None
```

With 19 observations the rank is the last position, so p95 is the 500. Adding one fast wait makes 20 observations: the rank becomes 19, and the 500 now sits at position 20, just past it. p95 falls to 10, yet the maximum and the count above 100 ms have not changed. The worst wait did not improve; the sample just got larger.

The last line tests the boundary of `over`: of 99, 100 and 101, only 101 is strictly above 100, so the count is 1. An empty sample returns `None`, not 0, so no one can read it as a zero wait.

Now change the slow wait from one to two, `times = [500, 500] + [10] * (n - 2)`, and predict the p95 column for 19, 20 and 21 before you run it.

## 5 · The slow end on one card

**Predict.**

```quiz
Which report best protects the director from both blind spots in Section 2?
* Sample size, p95, maximum and the count above a threshold, with the convention named
- p95 alone, because it ignores rare outliers
- The maximum alone, because it always shows the worst wait
```

| Step | Today's convention |
|---|---|
| sort | smallest to largest |
| rank | `ceil(95 * n / 100)`, counting from one |
| index | `rank - 1` |
| guarantee | at least 95 percent at or below p95 |
| not guaranteed | exactly five percent above it |
| empty sample | no p95: label it, do not report 0 |

The rule for the day: **p95 is one observation chosen by rank. Name the convention, and report it with the sample size, the maximum and a threshold count, because each alone can hide something.**

**Independent practice** Write a function counting waits strictly above 100 milliseconds. Test 99, 100 and 101 together. Pair that count with sample size, p95 and maximum for each worked dataset. Decide how to label an empty sample so it cannot be mistaken for a zero wait.

## 6 · Exit ticket

In two or three sentences: **A director says p95 of 10 means nobody waited more than 10 milliseconds. Give the smallest counterexample you can construct under today's convention.** Save your answer to `submissions/lesson_098_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 5 minutes): the entry for [`math.ceil`](https://docs.python.org/3.12/library/math.html#math.ceil), with `math.floor` beside it. Note what type each returns and how they treat negative numbers. Pairs with Sections 1 and 3.

**Coming up:** HW-036, time a reader call, is due **{date:homework-HW-036}, 11:59 p.m. CT**. On {date:class-L099}, finish the pack with [Lesson 099: compare the same workload](class_099.html).

Python 3.12 · ceil | https://docs.python.org/3.12/library/math.html#math.ceil
