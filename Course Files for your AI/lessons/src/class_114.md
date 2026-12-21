---
format: deep
prereq: Lesson 112 (outcome counts and the alert rule), Lesson 113 (timelines by token), plus earlier work with generator expressions and `unittest`.
recall-answer: A time range from tick 5 to 7 also picks up **B's** start and success, events from **another request**. Filter by **token** instead, so A's timeline holds only its own start and timeout.
recall-check: ["token", "\\bB\\b|other|another|different|unrelated|mix"]
---
**What you'll be able to do after this lesson**

- Define what recovery means before you look at the results.
- Explain why `all` returns `True` for an empty iterable, and guard against it.
- Check that reporting windows are complete, consecutive and aligned with the change.
- Use whole-number comparisons for a two percent limit.
- Write an incident update that separates symptom relief from cause.

**Recall · 2 minutes** In Lesson 113, A started at tick 5 and timed out at tick 7, while B succeeded at tick 6. Why does selecting every event between A's start and finish mislead, and what should you filter by instead?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: silence after a change

A responder routes lookups back to the previous reader. The timeout alert stops. Is the service healthy again? Write one reason the answer could be no before you read on.

Recall how a missing observation differs from a good one: a quiet alert might mean good lookups, or it might mean no lookups were counted at all. Today you will verify that traffic returned, check two reporting windows and write a qualified update.

## 1 · Define recovery before looking

A **mitigation** is an action intended to reduce harm. It can help even while the underlying defect remains unknown. Record who owns the decision, what changed, when it changed and how to reverse it. In this paper incident the desk lead owns the response and the analyst checks results.

Meridian requires two consecutive complete five-minute windows immediately after the change. Each must contain at least 50 lookups with at most two percent bad outcomes. Verify completeness against the entry ledger first: a window is complete only when every entry has a final outcome. This temporary incident rule is separate from the longer-term service objective. A passing check supports continued observation.

Writing the rule down before the results arrive keeps you from choosing a rule that happens to match what you hoped to see.

**Predict.**

```quiz
One five-minute interval has 50 entries and 49 final outcomes with zero observed failures. Does it qualify?
- Yes: it has zero failures
- Yes: it has at least 50 entries
* No: one outcome is unaccounted for, so the interval is incomplete
```

```quiz
A window has 100 complete lookups and 2 bad outcomes. Does it meet the two percent limit?
* Yes: `100 * 2 <= 2 * 100`, exactly at the limit
- No: any bad outcome fails the window
- No: two percent must be strictly less
```

## 2 · Require positive evidence

Assume the inputs already represent consecutive complete windows in order. Each pair is total and bad. Predict what the built-in all returns on an empty iterable.

```python
def acceptable(pair):
    total, bad = pair
    return total >= 50 and 100 * bad <= 2 * total

for windows in [[], [(50, 1)], [(50, 1), (100, 2)], [(50, 0), (50, 2)]]:
    ok = all(acceptable(w) for w in windows)
    print(ok, len(windows) == 2 and ok)
```

With no windows the first test returns True because no element failed the predicate. The length check prevents both the empty sample and the single good interval from being called recovery. Two matching windows pass. Two failures in fifty exceed the limit even if the preceding interval was perfect.

`all` stops at the first false result and returns `True` only when nothing failed, so it says "no counterexample", not "enough evidence". The comparison `100 * bad <= 2 * total` is the two percent limit with no division: one bad in 50 passes, two in 50 do not.

**Predict.**

```quiz
Why can `all` on an empty window list mislead the responder?
- It raises `ValueError` on an empty list
* It returns `True` without testing a single report
- It returns `False`, hiding a real recovery
```

```quiz
What does `all(acceptable(w) for w in [(50, 3), (49, 0)])` return?
- `True`
- A `TypeError`
* `False`
```

## 3 · Check the gaps

Suppose the change happened at minute 10. The next two reports span minutes 10 through 15 and 20 through 25, with endpoints excluded on the right. Mark the missing interval: minutes 15 through 20 were never reported. Explain why the number of reports alone is insufficient; two reports can still leave a gap, or repeat the same window twice.

Decide what to tell the lead if entry counts also disagree with final outcome counts. The honest answer is that recovery is not yet shown: some lookups have no recorded result, and any of them could be a failure.

**Predict.**

```quiz
The change is at minute 10. Which window starts are aligned?
* `10` and `15`
- `10` and `20`
- `15` and `20`
```

## 4 · Worked example: a recovery check

This version adds the start minute and the entry count to each window, so one function can check count, alignment, completeness and the limit. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: count, alignment, completeness and the two percent limit
def acceptable(window):
    start, entries, outcomes, bad = window
    return entries == outcomes and entries >= 50 and 100 * bad <= 2 * entries

def recovered(change, windows):
    starts = [w[0] for w in windows]
    return (len(windows) == 2 and starts == [change, change + 5]
            and all(acceptable(w) for w in windows))

cases = {
    "none": [],
    "good": [(10, 50, 50, 1), (15, 100, 100, 2)],
    "gap": [(10, 50, 50, 1), (20, 100, 100, 2)],
    "duplicate": [(10, 50, 50, 1), (10, 50, 50, 1)],
    "incomplete": [(10, 50, 49, 0), (15, 50, 50, 0)],
}
for name, windows in cases.items():
    print(name, all(acceptable(w) for w in windows), recovered(10, windows))
```

```output
none True False
good True True
gap True False
duplicate True False
incomplete False False
```

The middle column is `all` alone; the last is the full check. `all` passes the empty list, the gap and the duplicate, because each window it sees is fine. Only the full check notices that there are no windows, that minutes 15 to 20 are missing or that the same window was reported twice. The incomplete window fails both, because one entry has no outcome. Only `good` qualifies.

Now change the second window in `good` to `(15, 100, 100, 3)` and predict its line before you run it.

## 5 · Recovery on one card

**Predict.**

```quiz
Two windows pass after the old reader returns. Has the new parser been proved responsible?
- Yes: the problem stopped when the parser was removed
* No: recovery supports the mitigation, but another change such as lower demand could explain it
- Yes: two passing windows are the course's proof of cause
```

| Check | What to remember |
|---|---|
| Rule first | two consecutive complete windows, each at least 50 lookups and at most 2 percent bad |
| Complete | entries equal final outcomes |
| Limit | `100 * bad <= 2 * entries` |
| `all([])` | `True`, so also check `len(windows) == 2` |
| Aligned | starts are `change` and `change + 5` |
| Update | impact, action, evidence still needed, owner and next check |

The rule for the day: **demand positive, complete and aligned evidence for recovery, and remember that relief from a symptom does not name its cause.**

**Independent practice** Write a function that accepts a change tick and two window start ticks and checks alignment in five-minute steps. Test a gap and a duplicate. Then draft three short sentences covering visitor impact, action taken and evidence still needed. Name an owner and the next check time. Keep search terms and individual tokens out of the update.

## 6 · Exit ticket

In two or three sentences: **Give one reason a passing check might be temporary. State which evidence you would request before declaring a root cause.** Save your answer to `submissions/lesson_114_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [all](https://docs.python.org/3.12/library/functions.html#all) in the built-in functions. Read the equivalent code it gives and find the line that explains the result for an empty iterable. Pairs with Sections 2 and 4.

**Coming up:** HW-041, reader outcome counts, is due **{date:homework-HW-041}, 11:59 p.m. CT**. The Pack 38 lab, a Meridian incident timeline, and the Pack 38 quiz are on **{date:lab-Week-38}**; before the lab, explain why a quiet alert alone cannot prove that service recovered. Pack 39 starts on {date:class-L115} with [Lesson 115: inject a controlled failure](../week_39/class_115.html).

Python 3.12 · all | https://docs.python.org/3.12/library/functions.html#all
