---
format: deep
prereq: Lesson 098 (nearest-rank p95), Lesson 097 (timing boundaries and failures), plus lists, `sum` and `len` from earlier packs.
recall-answer: With one 500 ms wait among 100, position 95 still holds a fast wait, so nearest-rank p95 reported **10 ms** and hid the slow one. It took **six** slow waits before position 95 held a 500 and p95 jumped to 500.
recall-check: ["\\b10\\b|\\bten\\b", "\\b6\\b|\\bsix\\b"]
---
**What you'll be able to do after this lesson**

- Explain how a change in the mix of cache hits and misses can move an overall mean.
- Compute a pooled mean from group counts and totals.
- Tell a pooled mean apart from an unweighted mean of group means.
- Explain why group p95 values cannot be averaged into a pooled p95.
- Design a replay that holds the workload fixed, and say when to withhold a recommendation.

**Recall · 2 minutes** In Lesson 098, a sample of 100 waits held one 500 ms wait and 99 waits of 10 ms. What did nearest-rank p95 report, and how many slow waits did it take before p95 became 500?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a faster average

In Lesson 098, p95 summarized the slow end of one sample. Today the trap is in the middle: an average that compares two different samples.

The new reader looks faster in the monthly report. During the same month, repeat visits to popular branches increased. Recall why a warmed cache can affect latency. Today you will separate the effect of a different request mix from changes in the reader itself.

## 1 · Choose the question

A **cache hit** reuses a stored result. A **miss** must do the underlying work. An overall mean weights each observation equally. A group with many observations therefore influences the result more than a smaller group. For describing a month, that weighting can be useful. To compare readers, replay the same workload and check correctness and failure counts.

The following toy samples assume every call succeeds. Group membership is fixed by the replay for this exercise. In a real design, a new cache can change which calls hit. Compare the same requests end to end as well as investigating group effects.

`statistics.mean` returns the sum of the data divided by the number of data points. It raises `StatisticsError` on empty data, so an empty sample needs your own decision before you call it.

**Predict.**

```quiz
A month with many more cache hits shows a lower overall mean. What does that alone prove about the new reader?
* Nothing yet
- That the new reader is faster
- That the cache is broken
? A larger share of cheap hits can lower the mean even if every call got slower.
```

```quiz
What does `statistics.mean([])` do?
- Returns 0
* Raises `StatisticsError`
- Returns `None`
```

## 2 · Rebuild a fair comparison

Predict the faster reader within each group. Then look at the combined numbers. All durations are in milliseconds.

```python
from statistics import mean

old = [10] * 5 + [90] * 5
new = [12] * 9 + [92]
replay_new = [12] * 5 + [92] * 5
print(mean(old), mean(new), mean(replay_new))
```

The old average is 50. The new month averages 20 because nine of ten calls are cheap. Replaying the candidate with five hits and five misses gives 52. Both kinds of operation actually take two milliseconds longer in the candidate. The original monthly figures answer a different question from the controlled comparison.

Within each group the old reader wins: 10 against 12 for hits and 90 against 92 for misses. Only the proportions differ between `old` and `new`, five hits in ten against nine in ten. `replay_new` restores the old mix, so the 50 and the 52 finally describe the same workload.

**Predict.**

```quiz
Which pair of numbers from the example compares the two readers on the same workload?
- 50 and 20, the two monthly means
- 20 and 52, the candidate's month and its replay
* 50 and 52, the old month and the candidate replay
```

```quiz
What would a fair replay hold fixed?
* The same branch sequence, with comparable cache conditions, through both readers
- The same overall mean
- The same month on the calendar
```

## 3 · Check the denominator

Make a table of count, total duration and mean for the two groups in the new month. Reconstruct the combined mean by dividing the sum of durations by the number of calls. Compare it with the unweighted mean of the two group means. For a combined p95, pool the observations and rank them again. Group percentiles alone discard much of the ordering information.

For example, if one branch averages 20 ms over nine requests and another averages 100 ms over one, the totals are 180 ms and 100 ms. The pooled mean is 280 / 10 = 28 ms. The unweighted mean of the two group means, 60 ms, treats one request as if it counted as much as nine.

**Predict.**

```quiz
One branch averages 20 ms over nine requests and another averages 100 ms over one. What is the pooled mean?
- 60 ms, the average of 20 and 100
* 28 ms: 280 ms total over 10 requests
- 20 ms, because most requests are fast
```

```quiz
Can you get the pooled p95 by taking a weighted average of the group p95 values?
- Yes, if you weight by group size
- Yes, because p95 behaves like a mean
* No: the group summaries discard the ordering of the other observations, so pool them and rank again
```

## 4 · Worked example: rebuild the new month's mean

This program builds the table for the candidate's month and pools the calls. It compares that with the mean of the group means, then wraps the pooled mean in a function with an explicit answer for two empty lists. Predict every line, then press **Show example output**.

```runbox
# Worked example: rebuild the new month's mean from its groups
from statistics import mean

hits, misses = [12] * 9, [92]
for name, values in (("hit", hits), ("miss", misses)):
    print(name, len(values), sum(values), mean(values))

calls = hits + misses
print("pooled", sum(calls) / len(calls))
print("mean of means", mean([mean(hits), mean(misses)]))

def overall(hits, misses):
    calls = hits + misses
    if not calls:
        return None
    return sum(calls) / len(calls)

print(overall([12], [92] * 9), overall([], []))
```

```output
hit 9 108 12
miss 1 92 92
pooled 20.0
mean of means 52
84.0 None
```

The table rows give 108 ms over nine hits and 92 ms over one miss. The pooled mean is 200 / 10 = 20.0, matching the monthly figure from Section 2. It prints as `20.0` because `/` always returns a float, while `mean` returned the whole number 12 for whole-number data. The mean of the two group means is 52: by coincidence it equals the five-and-five replay here, because that replay gives each group equal weight.

`overall([12], [92] * 9)` reverses the proportions: one hit and nine misses give 840 / 10 = 84.0, with the same per-call costs. `overall([], [])` returns `None` instead of raising or pretending the wait was zero.

Now change the candidate's costs to `[9] * 9` and `[95]` and predict the pooled mean and the mean of means before you run it.

## 5 · Comparing workloads on one card

**Predict.**

```quiz
A replay drops failed requests from the candidate but not from the old reader. Why can that reverse the decision?
* The dropped requests may be the slowest ones, so the candidate's mean covers easier work
- Failures have no duration, so dropping them changes nothing
- Dropping requests always makes a mean larger
```

| Quantity | How to get it |
|---|---|
| group mean | group total / group count |
| pooled mean | sum of all durations / number of calls |
| mean of group means | ignores group sizes; differs unless the groups are equal |
| pooled p95 | pool the observations and rank again |
| fair comparison | same requests, comparable cache, failures counted |

The rule for the day: **An overall mean answers "how was the month?", not "which reader is faster?" Hold the workload fixed, keep failures in the count, and pool raw observations before you rank.**

**Independent practice** Write a function that takes hit and miss lists and returns the mean across all calls. Handle two empty lists explicitly. Test one hit with nine misses, then reverse the proportions. Draft two sentences distinguishing observed service quality from evidence about the reader. Name a condition under which you would withhold a recommendation.

## 6 · Exit ticket

In two or three sentences: **State what to hold fixed in the next replay. Explain why excluding failed requests could reverse your decision even with an identical input list.** Save your answer to `submissions/lesson_099_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`statistics.mean`](https://docs.python.org/3.12/library/statistics.html#statistics.mean), with a glance at `fmean` below it. Note what `mean` raises for empty data and how it treats outliers. Pairs with Sections 1 and 3.

**Coming up:** HW-036, time a reader call, is due **{date:homework-HW-036}, 11:59 p.m. CT**. The Pack 33 lab, a reader latency review, and the Pack 33 quiz are on **{date:lab-Week-33}**. Pack 34 starts on {date:class-L100} with [Lesson 100: compare demand with capacity](../week_34/class_100.html).

Python 3.12 · Arithmetic mean | https://docs.python.org/3.12/library/statistics.html#statistics.mean
