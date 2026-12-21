---
format: deep
prereq: Lesson 140 (risks, controls and owners), Lesson 139 (versions in an inventory) and Lesson 017 (comprehensions).
recall-answer: `no_review` had **no control**: nothing addressed a review option that visitors can't reach. `field_test` was mentioned but had **no owner** entry. Adding an owner closes only a documentation gap; it takes a test or an observation to show that the control **works**.
recall-check: ["no_review|review", "field_test|field", "evidence|test|observ|works|prove|show"]
---
**What you'll be able to do after this lesson**

- Explain what a release gate is, and who defines its mandatory checks.
- List what a reviewer needs from each evidence record: control, version tested, role, result and a way to inspect it.
- Sort evidence into failed, missing or mismatched, and supporting review, and keep every finding.
- Map failures and gaps to the outcomes stop, hold and review, in that order of priority.
- Explain why a passing gate prepares a proposal for a human decision instead of approving it.

**Recall · 2 minutes** In Lesson 140, which risk had no mapped control, and which control had no owner entry? Does assigning that owner show that the control works?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: the green report from last week

Last week's desk referral test passed on **release A**. The director is now considering **release B**. In Lesson 139 you saw that B changed the notices and the review rule, so the review queue is not the same system that passed. Lesson 140 gave each risk a control and each control an owner.

Today you'll check whether the evidence actually covers the proposed version, classify each finding as failed, missing, mismatched or supporting review, and decide who must act next.

## 1 · Require evidence for the proposed version

A **release gate** is a checkpoint before the scope of a trial can expand. The **policy owner** defines the mandatory checks in advance, so nobody picks the checks after seeing the results. For each check, a reviewer needs:

- the **control ID**, such as `scope` or `export`;
- the **version tested**, which here identifies the complete configuration, not just the model;
- the **responsible role**;
- the **result**, pass or fail;
- a way to **inspect** the underlying evidence.

Meridian's gate has three outcomes. A confirmed failure on the proposed version means **stop**. If a mandatory check lacks usable evidence, **hold** for follow-up. If every check passes, send the file for **human review**. Even then the director can decline, because of unresolved impact, staffing limits or uncertainty that the tests don't measure.

**Predict.**

```quiz
A mandatory test passed only on version A. Does it cover version B under this gate?
- Yes: the test name is the same
* No: B needs its own applicable evidence
- Yes, if the classifier weights did not change
```

```quiz
Every mandatory check passes on B. What happens next?
- The trial starts automatically
- The gate approves the trial for a fixed period
* The file goes to the director, who can still decline
```

## 2 · Reconcile the evidence

Assume one observation per control and only pass or fail results. Predict which concern takes priority. Keep all findings, even when one of them decides the outcome.

```python
required = {"scope", "review", "export"}
records = {"scope": ("B", "pass"), "review": ("A", "pass"),
           "export": ("B", "fail")}
current = {key: result for key, (version, result) in records.items()
           if version == "B" and key in required}
failed = sorted(k for k, result in current.items() if result == "fail")
missing = sorted(required - current.keys())
print(failed, missing)
print("stop" if failed else "hold" if missing else "review")
```

The first line prints `['export'] ['review']`, and the second prints `stop`. `records.items()` gives each key with its `(version, result)` pair, and the comprehension keeps only mandatory records for B. The export failure stops this proposal. The review record is **mismatched**: its result applies to A, so it drops out of `current` and leaves an **evidence gap** for B.

Both findings go in the report. The failure decides today's outcome, but the gap still needs an owner and a B test. Keep the prior report for A too: it may help the investigation. A failure on another version may still deserve attention, even though this simple rule classifies only current observations.

**Predict.**

```quiz
Change the records so `review` is `("B", "pass")` and `export` is `("A", "fail")`. What does the last line print?
* `hold`
- `stop`
- `review`
```

```quiz
One current control fails and another record is missing. What should the report show?
- Only the failure, since it decides the outcome
* Stop, with both findings listed
- Only the gap, since it needs the most work
```

## 3 · Inspect the supporting record

A test report for the review control says **pass**. Read what it actually tested: every case is a visitor accepting the suggested page. No case has a visitor **challenging** a wrong route. So the report establishes that accepted routes are recorded, and nothing about challenges.

Specify the missing case and its expected transition: a visitor challenges the route, the case enters the review queue as pending, and the desk confirms or corrects it. Then record three things: the **evidence owner** who runs the test, an **independent reviewer** who didn't write it, and what new information would be a good reason to look at the result again, such as a change to the review rule.

In a scratch copy of Section 2, add a record `"speed": ("B", "fail")` and set every mandatory record to `("B", "pass")`. Predict the outcome, then delete `and key in required` and predict again.

**Predict.**

```quiz
With the `key in required` filter in place, what does the extra `speed` failure change?
- The outcome becomes `stop`
- The outcome becomes `hold`
* Nothing: the outcome is `review`
? `speed` is not mandatory.
```

## 4 · Worked example: the decision order

This helper turns the two findings into an outcome. It also refuses an empty checklist, because a policy with no mandatory checks would otherwise have no failures and no gaps, and would reach review by accident. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: four combinations and an empty checklist
def decide(required, failed, missing):
    if not required:
        raise ValueError("no mandatory checks")
    return "stop" if failed else "hold" if missing else "review"

required = {"scope", "review", "export"}
for failed in [set(), {"export"}]:
    for missing in [set(), {"review"}]:
        print(sorted(failed), sorted(missing), decide(required, failed, missing))
try:
    decide(set(), set(), set())
except ValueError as error:
    print("rejected:", error)
```

```output
[] [] review
[] ['review'] hold
['export'] [] stop
['export'] ['review'] stop
rejected: no mandatory checks
```

Failure takes priority over a gap, and a gap blocks review. The empty-checklist guard matters for the same reason as the empty set in Lesson 140: with nothing to check, "no failures and no gaps" is true by default. Notice also that `review` is the best outcome this function can return. There is no `approve`: authorization belongs to a person.

Now remove the `if not required` guard, and predict what `decide(set(), set(), set())` returns.

## 5 · The evidence gate on one card

**Predict.**

```quiz
All mandatory checks pass on B. Who can authorize the trial?
* The designated director
- The policy owner who wrote the checks
- The gate function, by returning `review`
```

| Finding | Meaning | Outcome |
|---|---|---|
| Failed | a valid current record shows a fail | stop |
| Missing or mismatched | no usable record for the proposed version | hold, unless something failed |
| All pass | every mandatory check has current, passing evidence | human review |
| Empty checklist | the policy defines no mandatory checks | reject the policy |

The rule for the day: **evidence counts only for the version that was tested. Failure beats a gap, a gap blocks review, every finding stays in the report, and a person, not the gate, authorizes a trial.**

**Independent practice** Write your own `decide` without looking back, then test all four combinations of empty and nonempty sets, plus the empty checklist. Next, extend the Section 2 records with a role for each check, and count a record as missing when its role differs from the policy's role. Explain in a comment why a passing result from the wrong role should not support the decision.

## 6 · Exit ticket

In two sentences: **Write a recommendation to the director that names the blocking finding, the additional evidence gap and the next responsible role. State who decides whether a later trial proceeds.** Save your answer to `submissions/lesson_141_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [`dict.items()`](https://docs.python.org/3.12/library/stdtypes.html#dict.items) in the Python 3.12 library reference, then the section on dictionary view objects just below it. Find which view operations behave like sets. Pairs with Section 2.

**Coming up:** HW-050, risk coverage, is due **{date:homework-HW-050}, 11:59 p.m. CT**. The Pack 47 lab, a Meridian evidence gate, and the Pack 47 quiz are on **{date:lab-Week-47}**. Pack 48 starts on {date:class-L142} with [Lesson 142: compare costs over one horizon](../week_48/class_142.html).

Python 3.12 · Dictionary items | https://docs.python.org/3.12/library/stdtypes.html#dict.items
