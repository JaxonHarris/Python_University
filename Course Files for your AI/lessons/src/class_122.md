---
format: deep
prereq: Lesson 121 (projecting a minimal report), Lesson 118 (following a field through copies) and Lesson 113 (building a timeline from events).
recall-answer: `True` is a **`bool`**, and `bool` is a subclass of `int`, so `isinstance(True, int)` is `True`. The check `type(count) is not int` compares the **exact type**, and `type(True)` is `bool`, so `staffing` raises `ValueError("visits")` instead of reporting one visit.
recall-check: ["bool|true", "type|subclass|exact|isinstance"]
---
**What you'll be able to do after this lesson**

- State a retention rule's purpose, starting event, period, action and owner.
- Compute a due date with `date + timedelta(days=n)`, counting the creation date as day zero.
- Choose `>=` for an inclusive boundary and explain the day lost with `>`.
- Cross month, leap-day and year boundaries without counting by hand.
- Explain why calendar days and elapsed hours are different rules, and why a copy keeps the original creation date.

**Recall · 2 minutes** In Lesson 121, `staffing` rejected `{"branch": "Bay", "visits": True}`. Why does `True` fail the check, even though `isinstance(True, int)` is `True`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: exactly seven days

A diagnostic record was created on June 1. A fictional Meridian rule schedules a review seven calendar days after creation. Which day first qualifies: June 7, June 8 or June 9? Write your answer down before you read on.

Lesson 121 kept the staffing report small, but the source rows still exist, and so do their copies. Today you'll implement an **inclusive** date boundary and test it across a change of month.

## 1 · Specify the start and end

A retention rule needs five parts: a **purpose**, a **starting event**, a **period**, an **action** and an **owner**. For this exercise the desk lead reviews diagnostic entries on or after their due date.

- The creation date is **day zero**. Day one is the next calendar day.
- A copied entry keeps its **original** creation date. Copying it later, or capturing it in a snapshot, does not restart this clock; otherwise every copy would quietly extend the period.
- Reaching the due date makes the record **due for review**. It does not decide or perform any action. The owner decides the appropriate action separately.

Use civil dates on the library's calendar. These inputs already represent local dates, and we are counting **calendar days**. In Python, a `date` minus a `date` gives a `timedelta`, and a `date` plus `timedelta(days=n)` gives the date `n` calendar days later, with month lengths and leap years handled for you.

A rule about exactly 168 elapsed hours would need a different representation: points in time, not calendar dates, with careful handling of clock changes. On the day Chicago springs forward, the local calendar day has only 23 hours, so "seven days" and "168 hours" can end at different local times. The rule must say which unit it means.

**Predict.**

```quiz
Creation is June 1 and day zero. When does a seven-day review first become due?
- June 7: June 1 is day one
* June 8: seven calendar days after June 1, and the boundary is inclusive
- June 9: the full seventh day must pass first
```

```quiz
A record created on June 1 is copied into a snapshot on June 5. Under today's rule, when is the snapshot's copy due for review?
- June 12: seven days after the snapshot
- Never: snapshots are outside the rule
* June 8: the copy keeps the original creation date
```

## 2 · Cross a calendar boundary

Predict the due date before running the code. The year 2028 includes February 29. Check which comparison first prints `True`.

```python
from datetime import date, timedelta

created = date(2028, 2, 27)
due = created + timedelta(days=2)
print(due)
for today in [date(2028, 2, 28), due, date(2028, 3, 1)]:
    print(today >= due)
```

The output is `2028-02-29`, then `False`, `True`, `True`. Day one is February 28 and day two is February 29. The comparison is false before the due date and true on and after it.

A strict greater-than check, `today > due`, would print `False` on February 29 itself and silently defer the first review by a day. In a rule that says "on or after", `>=` is the correct operator.

**Predict.**

```quiz
What does `date(2027, 2, 27) + timedelta(days=2)` give? 2027 is not a leap year.
* `2027-03-01`
- `2027-02-29`
- A `ValueError`, because February has no 29th
```

```quiz
With `today > due` instead of `today >= due`, what does the loop print?
- `False`, `True`, `True`, as before
* `False`, `False`, `True`
- `True`, `True`, `True`
? The due date itself no longer qualifies.
```

## 3 · Find the policy gaps

Compare two records created on the same date. One supports **incident diagnosis**; the other prevents **duplicate reservations**. Their useful lifetimes can differ. Removing a receipt too soon can allow an old command to be processed twice, so a short period is not automatically the safer one.

Ask each owner three questions: which event starts the clock, which unit the period uses, and what evidence is needed before changing the period. Write the answers down as part of the rule, not as comments in someone's code.

**Predict.**

```quiz
Today is a record's due date. What does that establish?
- The record must be deleted today
- The record has already been reviewed
* The record is due for review
? The owner still decides what, if anything, to do.
```

```quiz
What does `date(2028, 3, 1) - date(2028, 2, 27)` give?
* `timedelta(days=3)`
- `timedelta(days=2)`
- The integer `3`
```

## 4 · Worked example: a dry-run review check

`review_due` takes an original creation date, a nonnegative integer period and an evaluation date, and returns a Boolean. It refuses a negative period, a Boolean period and a creation date after the evaluation date. It reads its inputs and changes nothing. Predict all nine lines, then press **Show example output**.

```runbox
# Worked example: a dry-run review check across boundaries
from datetime import date, timedelta

def review_due(created, period, today):
    if type(period) is not int or period < 0:
        raise ValueError("period")
    if created > today:
        raise ValueError("created after today")
    return today >= created + timedelta(days=period)

created = date(2027, 6, 1)
due = created + timedelta(days=7)
print("due", due)
for today in [date(2027, 6, 7), due, date(2027, 6, 9)]:
    print(today, review_due(created, 7, today), today > due)
print("year end", review_due(date(2027, 12, 28), 7, date(2028, 1, 4)))
print("zero days", review_due(created, 0, created))
for args in [(created, -1, due), (date(2027, 6, 9), 7, due)]:
    try:
        review_due(*args)
    except ValueError as err:
        print("refused:", err)
```

```output
due 2027-06-08
2027-06-07 False False
2027-06-08 True False
2027-06-09 True True
year end True
zero days True
refused: period
refused: created after today
```

The three middle lines answer today's opening question: June 8 is the first day `review_due` returns `True`, while the strict `>` column lags one day behind. A record created on December 28 is due on January 4 of the next year, and `timedelta` crosses the year without help. A zero-day period is due on the creation date itself. The last two lines show the guards: a negative period, and a creation date after the evaluation date, are refused instead of producing a misleading `False`.

Now add a copy made on June 5 from the June 1 record. Predict what `review_due(date(2027, 6, 5), 7, due)` returns, and explain why passing the copy date instead of the original creation date breaks the rule.

## 5 · Review dates on one card

**Predict.**

```quiz
Why does `review_due` check `type(period) is not int` instead of `isinstance(period, int)`?
- Because `isinstance` does not work with integers
* So that `True` and `False` are refused, since `bool` is a subclass of `int`
- So that `7.0` is accepted
```

| Piece | Code or rule | Why it matters |
|---|---|---|
| day zero | the creation date itself | day one is the next calendar day |
| due date | `created + timedelta(days=period)` | months, leap days and years handled for you |
| inclusive boundary | `today >= due` | `>` defers the first review by a day |
| copies | keep the original creation date | a copy cannot extend the period |
| units | calendar days or elapsed hours, stated | clock changes make them differ |
| due | schedules a review | the owner decides any action separately |

The rule for the day: **count from the original creation date as day zero, compare with `>=`, and treat a due date as a reason to review, not as proof that anything was done.**

**Independent practice** Write your own `review_due` without looking at the worked example. Test a zero-day period, a month boundary, February 29 in 2028, a negative period and a creation date in the future. Then test a copy created a week later than its source, passing the source's creation date, and confirm that the copy is due on the same day. Leave every input unchanged, and print only Booleans and dates.

## 6 · Exit ticket

In two or three sentences: **Give a date pair that distinguishes inclusive from exclusive review. Explain why reaching a review date alone does not demonstrate that any action was completed.** Save your answer to `submissions/lesson_122_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [timedelta objects](https://docs.python.org/3.12/library/datetime.html#timedelta-objects) in the `datetime` documentation. Find the three units a `timedelta` stores internally and how arguments such as `weeks` or `hours` are converted into them, then scan the table of supported operations. Pairs with Sections 1 and 4.

**Coming up:** HW-044, the staffing projection, is due **{date:homework-HW-044}, 11:59 p.m. CT**. On {date:class-L123}, finish the pack with [Lesson 123: verify the scope of a check](class_123.html).

Python 3.12 · timedelta objects | https://docs.python.org/3.12/library/datetime.html#timedelta-objects
