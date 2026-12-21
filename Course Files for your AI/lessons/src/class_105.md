---
format: deep
prereq: Lesson 103 (good and eligible counts) and Lesson 104 (allowance and signed balance).
recall-answer: `600 // 200` allows **3** bad events. With three bad events the balance is 3 - 3 = **0**: the window meets the target, but no spare failure remains.
recall-check: ["\\b3\\b|three", "\\b0\\b|zero|no spare|none|nothing"]
---
**What you'll be able to do after this lesson**

- Reconcile an entry ledger with a result ledger using set difference in both directions.
- Detect duplicate IDs in a list before collapsing it to a set or dictionary.
- Tell an observed failure apart from a missing observation.
- Bound the number of failures when some outcomes are unknown.
- Apply a release policy that can hold a change even when the indicator passes.

**Recall · 2 minutes** In Lesson 104, how many bad events does the 99.5 percent target allow in a complete window of 600 requests? If the window contains three bad events, what is the balance, and what does it mean?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: the missing outcome

A counter at entry shows 200 requests. The result ledger contains 199 verified successes. Did the last visitor see a timeout, a correct sign or something else? Today you will separate missing evidence from a known bad result and make a release decision under an explicit policy.

## 1 · Reconcile before calculating

Two records serve different purposes. The entry ledger tells us which synthetic IDs were eligible. The result ledger tells us what happened. A recorded timeout is evidence of a bad outcome. An absent record gives no outcome. An explicit unknown response on the sign is itself an observed service failure.

Compare the ID sets. Check for missing and unexpected IDs in both directions. If a source arrives as a list, detect duplicates before collapsing it to a set or dictionary. Otherwise a repeated ID can hide a conflict. Equal counts alone do not prove agreement.

In Python, `expected - seen` gives the IDs that were expected but have no result, and `seen - expected` gives results nobody expected. A dictionary's `keys()` view supports the same set operators, so `expected - results.keys()` works without building a new set first. The comparison `expected == results.keys()` is true only when both contain exactly the same members.

**Predict.**

```quiz
The expected set is `{"A", "B"}` and the results cover `{"B", "C"}`. What is wrong?
- Nothing, because both sets have the same size
* A is missing and C is unexpected, even though both sets have two members
- Only C is wrong, because it is extra
```

```quiz
The sign displayed "status unknown" for request R9. How should R9 be recorded?
- As missing evidence
- As excluded from the window
* As an observed bad outcome
```

## 2 · Bound the uncertainty

Here the entry ledger is trusted and there are no unexpected IDs. A missing result could be good or bad. Predict the smallest and largest possible number of failures.

```python
expected = set(range(1, 201))
observed = {n: "ok" for n in range(1, 200)}
observed[7] = "timeout"
missing = expected - observed.keys()
known_bad = sum(s != "ok" for s in observed.values())
print(sorted(missing))
print(known_bad, known_bad + len(missing), len(expected) // 200)
```

ID 200 is missing. With one confirmed timeout the best case uses the whole allowance of one. The worst case has two failures and misses the objective. Recording the missing outcome as good would claim evidence we lack.

`sum` works here because each comparison `s != "ok"` is a `bool`, and `True` counts as 1. The program prints `[200]` and then `1 2 1`: one known failure, at most two failures, and an allowance of one. The two bounds lead to different conclusions, so the data cannot settle whether the target was met.

**Predict.**

```quiz
What is the best-case balance for this window?
* 0: one known failure against an allowance of one
- 1: the missing request is assumed good
- -1: the missing request is assumed bad
```

```quiz
Why not record the missing request as `"ok"` and move on?
- A missing request is always a timeout, so it should be recorded as bad
* That would claim an outcome nobody observed, and it changes a possible miss into a pass
- Missing requests are excluded from eligible counts
```

## 3 · Decide what to report

Meridian's change policy requires a complete nonempty window and at least one unused failure before an elective release. Hold the change if either condition fails. A window can meet its objective yet fail the release policy. If records are incomplete, state the evidence gap and investigate the collection path before approving a change.

Try the example with no confirmed timeout. Even the worst case now meets the target. Does this establish completeness? Which decision still depends on the missing outcome?

Without the timeout, the bounds are zero and one failure, so the target is met either way. The window is still incomplete, so the release is held. Even after the record is found, the release still depends on it: a good result leaves one spare failure and allows the change, and a bad one leaves a balance of zero and holds it. A window with no eligible requests is a separate case: it has no denominator, so it cannot establish any fraction, good or bad.

**Predict.**

```quiz
A complete window has 800 requests and four bad events. Can an elective change proceed?
- Yes: the window meets the 99.5 percent target
- No: the window misses the target
* No: the target is met, but the balance is 0 and the policy needs at least one unused failure
```

## 4 · Worked example: a preflight check

This preflight runs before any rate is computed. It reports missing, unexpected and repeated IDs. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: reconcile entry IDs with result IDs before calculating
from collections import Counter

def preflight(expected, result_ids):
    repeats = sorted(i for i, n in Counter(result_ids).items() if n > 1)
    seen = set(result_ids)
    return sorted(expected - seen), sorted(seen - expected), repeats

expected = {"A", "B"}
print(preflight(expected, ["B", "C"]))
print(preflight(expected, ["A", "B", "B"]))
print(preflight(set(), []))
print(len(expected) == len(["B", "C"]))
```

```output
(['A'], ['C'], [])
([], [], ['B'])
([], [], [])
True
```

The first call finds the missing A and the unexpected C, even though the last line shows that the counts match. In the second call, `B` appears twice. The duplicate check counts the original list. A plain `set` would collapse the two entries without a trace, and a dictionary built from the list would keep only the last result for B. Two empty sets pass the reconciliation perfectly, which is why the check for no eligible requests has to be a separate step.

Now change the second call to `preflight(expected, ["A", "B", "B", "D"])`. Predict the result before you run it.

## 5 · Evidence on one card

**Predict.**

```quiz
`preflight(set(), [])` returns three empty lists. What does that window establish about the good fraction?
* Nothing
- The service was 100 percent good
- The service was 0 percent good
? With no eligible requests the denominator is zero, so the decision is deferred.
```

| Situation | What it is | What to do |
|---|---|---|
| recorded timeout or rejection | observed failure | count it as bad |
| explicit unknown sign | observed failure | count it as bad |
| expected ID with no record | missing evidence | report the gap, bound the outcome, hold |
| result for an unexpected ID | unexpected record | investigate before calculating |
| repeated ID in a list | possible conflict | detect it before making a set or dict |
| no eligible requests | no denominator | defer; no fraction exists |

The rule for the day: **reconcile both directions before you calculate, keep missing evidence separate from observed failures, and release only with a complete window and a spare failure.**

**Independent practice** Write a function that returns sorted lists of missing and unexpected IDs. Test equal-sized sets with different members and two empty sets. Add a separate check for no eligible requests. Name the minimum evidence to retain for a follow-up without saving a visitor's search.

## 6 · Exit ticket

In two or three sentences: **Give an example of an observed failure and a missing observation. Explain why the director might pause a release even with a passing service indicator.** Save your answer to `submissions/lesson_105_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Set types: set and frozenset](https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset) in the standard types. Find `difference`, the `-` operator and the note on how set comparisons such as `<=` and `==` behave. Pairs with Sections 1 and 4.

**Coming up:** HW-038, budget arithmetic, is due **{date:homework-HW-038}, 11:59 p.m. CT**. The Pack 35 lab, a Meridian readiness review, and the Pack 35 quiz are on **{date:lab-Week-35}**. Pack 36 starts on {date:class-L106} with [Lesson 106: choose when to retry](../week_36/class_106.html).

Python 3.12 · Set operations | https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset
