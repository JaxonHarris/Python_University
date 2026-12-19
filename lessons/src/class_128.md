---
format: deep
prereq: Lesson 127 (retrieve candidate sources), Lesson 122 (calculating dates with `datetime`) and Lesson 126 (abstain and offer the desk).
recall-answer: S3 covered every required tag, so it was the right branch and topic, but **coverage only makes it a candidate**. Before it can support a public answer, it still needs the **approval** and **date** checks: a draft or an out-of-date notice can match the same tags.
recall-check: ["approv|draft|public", "date|effective|valid|current|expire|when"]
---
**What you'll be able to do after this lesson**

- Describe a validity interval with an inclusive start and an exclusive end.
- Decide whether a record applies on a requested date with `start <= day < end`.
- Explain why a newer publication date can't replace an effective-date check.
- Exclude drafts even when their dates and tags match.
- Test the four boundary dates that catch an off-by-one end.

**Recall · 2 minutes** In Lesson 127, S3 covered both `branch=Bay` and `topic=closing`. Why was it still only a candidate, and what had to be checked before it could support a public answer?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: which schedule applies?

Two notices match Bay's closing time. One is still a **draft**. The other is approved, but it takes effect **next week**. Both cover the tags from Lesson 127, which is exactly why tag coverage was only a candidate check: it says nothing about whether a record is public or whether it applies today.

Today you'll check public approval and the exact date on which a record applies, so the desk shows the schedule that is in force on the visitor's day.

## 1 · Specify a validity interval

Meridian gives each public fact a stable source ID, a branch, a topic, an approval flag, a **first active date** and a **first inactive date**.

- The start is **inclusive**: the record applies on its start date.
- The end is **exclusive**: the end date is the first day the record no longer applies.
- A record that starts June 1 and ends June 10 covers June 1 through June 9.
- The next version can start on June 10, with no gap and no overlap.

In Python, `start <= day < end` says all of that in one chained comparison. `date` objects compare by calendar order, so June 9 is less than June 10.

Use the **requested local date**, the day the visitor is asking about. A notice published today can describe next month, so choosing the newest publication would ignore the difference between when a notice was **issued** and when its rule **applies**. Reject or flag an interval whose end is no later than its start: it covers no days at all, and it usually means a typo.

**Predict.**

```quiz
A record starts June 1 and ends June 10. What is the last day it applies?
- June 10
- June 1
* June 9
- June 11
```

```quiz
A notice was published yesterday and starts next month. Does it apply today?
- Yes, because it is the newest notice
* No, today is before its start date
- Yes, if it is approved
```

## 2 · Trace a transition

Assume all three records match the correct branch and topic. Predict which ID is eligible on June 10.

```python
from datetime import date

day = date(2027, 6, 10)
records = [
    ("old", True, date(2027, 6, 1), day),
    ("next", True, day, date(2027, 7, 1)),
    ("draft", False, day, date(2027, 7, 1)),
]
for key, approved, start, end in records:
    print(key, approved and start <= day < end)
```

The loop prints `old False`, `next True` and `draft False`. The old record is **inactive at the boundary**: its end is June 10, and `day < end` fails when the two are equal. The next record becomes active immediately, because its start is June 10 and `start <= day` holds when they are equal. The draft is inside the date range, but `approved` is `False`, so `and` stops there.

A search result can be recent and still be unsuitable for public use. Approval is a separate condition from dates and tags, and a record has to pass every one of them.

**Predict.**

```quiz
In the trace, which single change would make `old` print `True` on June 10?
- Set `approved` to `True`
* Move its end to June 11
- Move its start to June 10
```

```quiz
Why does `draft` print `False` even though June 10 is inside its dates?
- Its end is before its start
- Its start is exclusive
* It is not approved for public use
```

## 3 · Investigate an overlap

In a scratch copy, move the old end to `date(2027, 6, 11)`. Trace the loop again: on June 10 both `old` and `next` print `True`. Both approved records apply on June 10, and only on that day.

Suppose their closing times differ, say 18:00 and 17:00. The code can't tell which schedule is right, and it shouldn't pick one. The branch's schedule owner, such as the branch manager who approves notices, is responsible for resolving it. In the meantime the desk should **offer the library desk for confirmation** instead of showing either time.

Keep the **internal** reason, such as `overlap: old and next both active on 2027-06-10`, separate from the **public** message, such as "Please check with the library desk for today's closing time." The visitor doesn't need source IDs, and staff do.

**Predict.**

```quiz
The old end moves to June 11, and the two closing times differ. What should the public message do?
- Show the newer notice's time
- Show both times and let the visitor choose
* Offer the library desk for confirmation, without naming internal IDs
```

```quiz
What does the overlap look like with the end moved to June 11?
* June 10 is covered by both approved records
- June 10 is covered by neither record
- Every day from June 1 to June 30 is covered twice
```

## 4 · Worked example: four boundary dates

This function returns every eligible ID for a date, sorted, and rejects a reversed interval. It runs each test date twice, once on the list and once on the reversed list, so you can see whether the draft's position matters. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: eligible IDs on four test dates
from datetime import date

def eligible(records, day):
    keys = []
    for key, approved, start, end in records:
        if end <= start:
            raise ValueError(f"{key}: end must be after start")
        if approved and start <= day < end:
            keys.append(key)
    return sorted(keys)

first = date(2027, 6, 1)
switch = date(2027, 6, 10)
last = date(2027, 7, 1)
records = [
    ("draft", False, first, last),
    ("old", True, first, switch),
    ("next", True, switch, last),
]
for day in [date(2027, 5, 31), first, switch, last]:
    print(day, eligible(records, day), eligible(records[::-1], day))
try:
    eligible([("typo", True, switch, first)], switch)
except ValueError as error:
    print("rejected:", error)
```

```output
2027-05-31 [] []
2027-06-01 ['old'] ['old']
2027-06-10 ['next'] ['next']
2027-07-01 [] []
rejected: typo: end must be after start
```

The day before the first record gives no IDs. June 1 is the first day of `old`. On the transition day only `next` applies, and on `last`, the shared end date, nothing applies, because that end is exclusive. The draft covers the whole month, but it never appears, and the reversed list gives the same answers, so its position can't affect the result. The `typo` record ends before it starts, and `eligible` raises `ValueError` instead of quietly treating it as inactive.

Now change the comparison to `start <= day <= end`, and predict which of the four test dates catch the mistake.

## 5 · Dates on one card

**Predict.**

```quiz
Which test date catches an end that was accidentally made inclusive?
- The day before the first record
- The first record's start date
* The shared end date, July 1, which should give no IDs
```

| Check | What it means |
|---|---|
| `approved` | the record may be shown to the public |
| `start <= day` | the record has begun: the start is inclusive |
| `day < end` | the record hasn't ended: the end is exclusive |
| `end <= start` | an empty or reversed interval: reject it |
| publication date | when a notice was issued, not when it applies |

The rule for the day: **a record is eligible only when it is approved and `start <= day < end` holds for the requested date. Test the day before, the first day, the transition and the end.**

**Independent practice** Write a function that returns all eligible IDs for a date from records of the form `(key, approved, start, end)`. Test the day before the first record, the first day, the transition and the final end date. Add an extra draft with an attractive but incorrect value, place it first and then last, and verify that its position can't affect the eligible set.

## 6 · Exit ticket

In two or three sentences: **Explain why a publication year can't substitute for a validity interval. Give one test that catches an accidentally inclusive end date.** Save your answer to `submissions/lesson_128_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [date objects](https://docs.python.org/3.12/library/datetime.html#date-objects) in the `datetime` module. Read how `date` objects are built and the supported operations table, especially how two dates compare. Pairs with Sections 1 and 4.

**Coming up:** HW-046, effective source dates, is due **{date:homework-HW-046}, 11:59 p.m. CT**; its `active` function builds on today's practice. On {date:class-L129}, continue with [Lesson 129: keep claims tied to evidence](class_129.html).

Python 3.12 · Date objects | https://docs.python.org/3.12/library/datetime.html#date-objects
