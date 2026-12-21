---
format: deep
prereq: Lesson 119 (matching fields to purposes), Lesson 112 (detecting a change in outcomes with `Counter`) and Lesson 015 (sets and membership).
recall-answer: `required - observed` gives the **missing** required fields, here `['visits']`. `observed - permitted` gives the **extra** fields beyond the approved boundary, here `['token']`. The left-hand set decides what can appear.
recall-check: ["missing|required - observed|visits", "extra|observed - permitted|token"]
---
**What you'll be able to do after this lesson**

- Explain how fields that look ordinary alone can become distinctive in combination.
- Count group sizes with `collections.Counter`, by one field and by a tuple of fields.
- Tell a singleton group in a sample apart from a single identified person.
- Count small groups and the rows inside them, and explain why the totals differ.
- Recommend coarser reporting without claiming that a small sample proves anonymity.

**Recall · 2 minutes** In Lesson 119, which set difference reported the fields a copy is missing, and which reported the fields it carries beyond its rule? Give the result of each for the staffing example.

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a distinctive combination

The staffing report from Lesson 119 omits names and tokens. It still includes branch and shift. If another copy contains those same fields, how many records might match a particular combination? Write down a guess before you read on.

Today you'll measure how distinct the combinations in a synthetic sample are, and explain the limits of that evidence to the reporting lead.

## 1 · Think in groups

**Linkage** uses shared information to associate records across copies. A field that appears ordinary alone can be distinctive in combination. If a separate source reveals that an event happened at a particular branch during one shift, a report containing both fields may narrow the possible matches.

A **singleton** is a group containing one row in the sample. It need not represent one unique person: a single visitor could contribute many events, and the sample may not cover everyone. A repeated combination can still reveal information when all rows in the group share a sensitive value. Use group counts to prompt review, not as a verdict.

`Counter` from `collections` is a dictionary subclass that counts hashable items. `Counter(rows)` counts each distinct tuple. `Counter(branch for branch, shift in rows)` counts the values a generator produces. Looking up a key that never appeared returns `0` instead of raising `KeyError`.

**Predict.**

```quiz
In a sample, exactly one row has the pair `("Bay", "PM")`. What does that show?
- Exactly one visitor ever used the Bay branch in the afternoon
* One event in this sample has that pair; it doesn't identify a person or cover the whole population
- The row is safe to publish, because nobody else shares it
```

```quiz
Two rows share a combination, and both have the same sensitive result. Can grouping alone rule out disclosure?
- Yes: a group of two is never a singleton
- Yes, as long as names were removed
* No: anyone who links a record to that group learns the shared result
```

## 2 · Measure the difference

Predict the smallest group size when grouping first by branch and then by the pair. Each tuple below is an invented event, with no identity attached.

```python
from collections import Counter

rows = [("Bay", "AM"), ("Bay", "PM"), ("Hill", "AM"), ("Hill", "AM")]
branches = Counter(branch for branch, shift in rows)
pairs = Counter(rows)
print(sorted(branches.values()))
print(sorted(pairs.values()))
print(sum(size == 1 for size in pairs.values()))
```

The output is `[2, 2]`, then `[1, 1, 2]`, then `2`. Each branch has two events. Splitting by shift creates two singleton groups at Bay and one pair at Hill. The last line works because `size == 1` is a boolean, and `True` counts as `1` in a sum. The output reports sizes only, never the combinations themselves.

Adding a field changed the potential for a distinctive match even though the four underlying observations stayed the same.

**Predict.**

```quiz
What does `pairs[("Hill", "AM")]` return?
* `2`
- `1`
- `("Hill", "AM")`
```

```quiz
What does `pairs[("Hill", "PM")]` return, given that no row has that pair?
- A `KeyError`
* `0`
- `None`
? A `Counter` reports missing items as zero.
```

## 3 · Test a proposed change

Remove shift from the report and repeat the counts: every group returns to size two. Which staffing question becomes harder? A manager can no longer see whether mornings need more desk staff than afternoons. That is a real operational cost, and the recommendation should say so.

Would this change also reduce the detail in a snapshot created yesterday? No. Changing the report's code affects future reports only; the older copy still holds both fields, so record a separate action for it. Avoid describing a small sample as proof of anonymity: a different sample, or a larger one, could split groups differently.

**Predict.**

```quiz
The report drops shift from today onward. What happens to yesterday's snapshot that included shift?
- It loses shift as well, because it came from the same job
- It no longer counts as a copy
* Nothing: it still holds shift and needs its own review
```

## 4 · Worked example: three views of one sample

This sample has a third field, a broad day band. The loop groups the same six rows three ways, by choosing which columns go into each key, and prints the number of groups, their sorted sizes and the singletons. `f"{name:12}"` pads the name to 12 characters so the columns line up. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: the same rows, grouped by more and more fields
from collections import Counter

rows = [
    ("Bay", "AM", "Mon"), ("Bay", "AM", "Tue"), ("Bay", "PM", "Mon"),
    ("Hill", "AM", "Mon"), ("Hill", "AM", "Mon"), ("Hill", "PM", "Tue"),
]
views = {"branch": (0,), "branch+shift": (0, 1), "all three": (0, 1, 2)}
for name, columns in views.items():
    groups = Counter(tuple(row[c] for c in columns) for row in rows)
    sizes = sorted(groups.values())
    print(f"{name:12} groups={len(groups)} sizes={sizes} singletons={sizes.count(1)}")

shifts = Counter(row[1] for row in rows)
print(shifts.most_common(1), shifts["Night"])
```

```output
branch       groups=2 sizes=[3, 3] singletons=0
branch+shift groups=4 sizes=[1, 1, 2, 2] singletons=2
all three    groups=5 sizes=[1, 1, 1, 1, 2] singletons=4
[('AM', 4)] 0
```

The six rows never change, yet each added field splits the groups further: zero singletons, then two, then four. With all three fields, only the two identical Hill rows still share a group. `most_common(1)` returns a list holding the most frequent item and its count, and `shifts["Night"]` is `0` because no row has that shift.

Now append one more row, `("Bay", "PM", "Mon")`, and predict all four lines before you run it.

## 5 · Distinctive combinations on one card

**Predict.**

```quiz
Groups have sizes 1, 2 and 4. With a threshold of three, how many groups and how many rows are below it?
* 2 groups holding 3 rows
- 2 groups holding 2 rows
- 3 groups holding 7 rows
```

| Code or term | What it gives you |
|---|---|
| `Counter(rows)` | the number of times each distinct tuple appears |
| `Counter(b for b, s in rows)` | counts by branch alone |
| `counts[key]` | the count, or `0` for a key that never appeared |
| `sorted(counts.values())` | group sizes only, without the combinations |
| `sum(size == 1 for size in counts.values())` | the number of singleton groups |
| singleton | one row in this sample, not a verified person |

The rule for the day: **every field you add can split a group. Report sizes, not combinations, and treat a clean sample as a prompt for review, not proof.**

**Independent practice** Write a function that counts rows in groups smaller than three. Try group sizes one, two and four. Count the groups first, then the rows in those groups, and explain why the totals differ. Return counts only, without the combinations themselves. Try an empty sample and describe what you can infer from it.

## 6 · Exit ticket

In two or three sentences: **Give one operational cost of coarser reporting and one reason for reviewing other copies even when no singleton appears in this sample.** Save your answer to `submissions/lesson_120_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [`Counter` objects](https://docs.python.org/3.12/library/collections.html#collections.Counter) in the `collections` module. Find what a missing key returns, what `most_common` does with ties, and the methods that let a `Counter` subtract or total its counts. Pairs with Sections 1, 2 and 4.

**Coming up:** HW-043, the copy inventory, is due **{date:homework-HW-043}, 11:59 p.m. CT**. The Pack 40 lab, a Meridian field review that combines purpose rules with small-group counts, and the Pack 40 quiz are on **{date:lab-Week-40}**. Pack 41 starts on {date:class-L121} with [Lesson 121: project a minimal report](../week_41/class_121.html).

Python 3.12 · Counter objects | https://docs.python.org/3.12/library/collections.html#collections.Counter
