---
format: deep
prereq: Lesson 061 (branches and release history), Lesson 016 (dictionaries and `.get()`) and Lesson 017 (comprehensions).
recall-answer: The helper that the fix calls lives in commit `C`, and the stable branch doesn't have it. The **helper must reach the release first**, as its own reviewed backport, before the fix is applied and tested. A clean cherry-pick of the fix alone can't prove the code runs.
recall-check: ["helper|depend|\\bC\\b|commit c|missing|first"]
---
**What you'll be able to do after this lesson**

- Tell a dependency, an assumption, a risk and a blocker apart, and say what to record for each.
- Compute an expected total for an option, and explain why an average can't guarantee a deadline.
- Use `all()` on a checklist without being fooled by an empty dictionary or a missing key.
- Show how a changed estimate can change a decision.
- Write a decision record that another maintainer can revisit, with updates for two audiences.

**Recall · 2 minutes** In Lesson 061, the stable release needs a fix whose helper is missing. What must happen first?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: two ways to ship the fix

The backport from Lesson 061 can be done two ways. A **direct** fix is quick but might need rework. A **staged** fix, which moves the helper first, takes longer but is less likely to go wrong. Meanwhile, the release also needs a backup and a successful restore test.

Today you'll separate the things that might go wrong from the things that already stop the release. Then you'll compare the two options with numbers and write a decision that another maintainer can revisit when the facts change.

## 1 · Name the uncertainty

Four words get mixed up in release meetings. Keep them apart:

- A **dependency** is something the work relies on, such as a tested converter or `C`'s helper.
- An **assumption** is something you provisionally believe, such as every branch using the same record layout. It needs evidence.
- A **risk** is an uncertain event with consequences: the direct fix *might* need eight hours of rework.
- A **blocker** already stops a required step: the restore test *has* failed.

For each item, record the **owner**, the **evidence**, the **likelihood** and **impact**, the **mitigation**, the **next check** and the **trigger for escalation**. Revisit the record as the evidence changes; an assumption that gets disproved can turn into a blocker overnight.

**Predict.**

```quiz
"Every branch uses the same record layout," and nobody has checked yet. What is it?
- A blocker: it stops the release now
* An assumption: it needs evidence
- A dependency: the release relies on it
```

```quiz
The mandatory restore test ran this morning and failed. What is it now?
- A risk with a low likelihood
- An assumption
* A blocker
```

## 2 · Compare two choices

Meridian estimates the time spent over one release. The direct fix costs one hour and has a one-in-four chance of eight extra hours of rework. The staged fix costs two hours and has a one-in-ten chance of five extra hours. Assume each option has at most one rework event. Predict each expected total, and identify the missing release condition.

```python
def expected_hours(planned, chance, rework):
    return planned + chance * rework
print(expected_hours(1, 0.25, 8))
print(expected_hours(2, 0.10, 5))
checks = {"backup": True, "restore test": False}
print(bool(checks) and all(checks.values()))
print([name for name, passed in checks.items() if not passed])
```

The **expected** total weighs the extra work by its chance: `1 + 0.25 * 8` is `3.0`, and `2 + 0.10 * 5` is `2.5`. Both print as floats, because multiplying by a float gives a float. On average the staged fix is cheaper. But an average can't guarantee a deadline: in a release where the rework happens, the direct fix takes nine hours, not three.

The third line prints `False`. `bool(checks)` is `True` because the dictionary isn't empty, and `all(checks.values())` is `False` because one value is `False`. The last line lists the checks that didn't pass: `['restore test']`. That's the missing condition. Meridian requires a successful restore test before **either** release, so its absence blocks the release even when an option looks attractive.

Why the `bool(checks)` guard? `all()` returns `True` for an empty iterable, because no element is false. Without the guard, a checklist with nothing in it would "pass." The guard isn't enough, though: a real checklist must also verify that every **required** key is present.

**Predict.**

```quiz
What does `all({}.values())` return?
* `True`
- `False`
- It raises `ValueError`
```

```quiz
`checks` is `{"backup": True}`, with the restore test never recorded. What does `bool(checks) and all(checks.values())` give?
- `False`, because the restore test is missing
* `True`, even though a required check is missing
- `None`
```

## 3 · Challenge the estimate

Change the direct option's probability to one in ten and recalculate: `1 + 0.10 * 8` is `1.8`, which now beats the staged fix's `2.5`. The preference flips, and nothing about the code changed; only one estimate did. That's why the decision record should say **which** estimate drove the choice.

Before you trust a one-in-ten estimate, look for evidence: how often similar fixes needed rework, whether the tests cover the failing route, and whether the person estimating has seen this code. Also count costs the formula ignores. If the fix is duplicated across two release branches, every future change to it has to be made twice, and the copies can drift apart.

**Predict.**

```quiz
The direct fix's chance drops to `0.10`. What is its expected total now, and which option is cheaper on average?
- `3.0`; the staged fix is still cheaper
- `1.8`; the staged fix is still cheaper
* `1.8`; the direct fix is cheaper
```

```quiz
Which estimate, if it changed, could flip the choice between the two options?
* The direct fix's chance of rework
- The name of the release engineer
- Whether `checks` is a dictionary or a list
```

## 4 · Worked example: a checklist that can't pass by accident

This version reports a worst case next to each average, and replaces the one-line check with `blockers`, which names every required check that is missing or not exactly `True`. Predict all seven lines, then press **Show example output**.

```runbox
# Worked example: expected hours, then a checklist that can't pass by accident
def expected_hours(planned, chance, rework):
    return planned + chance * rework

options = {"direct": (1, 0.25, 8), "staged": (2, 0.10, 5)}
for name, (planned, chance, rework) in options.items():
    print(name, expected_hours(planned, chance, rework), "worst", planned + rework)

REQUIRED = {"backup", "restore test"}

def blockers(checks):
    missing = sorted(REQUIRED - checks.keys())
    failed = sorted(name for name, passed in checks.items() if passed is not True)
    return missing + failed

cases = [
    {},
    {"backup": True},
    {"backup": True, "restore test": False},
    {"backup": True, "restore test": 1},
    {"backup": True, "restore test": True},
]
for checks in cases:
    print(all(checks.values()), blockers(checks))
```

```output
direct 3.0 worst 9
staged 2.5 worst 7
True ['backup', 'restore test']
True ['restore test']
False ['restore test']
True ['restore test']
True []
```

Compare the two columns. `all()` says `True` for four of the five cases, but only the last one is really ready. The empty dictionary and the half-filled one pass `all()` because the missing checks are simply not there to be false. `REQUIRED - checks.keys()` catches them: a dictionary's keys view supports set operations. The fourth case records `1` instead of `True`; `all()` accepts it because `1` is truthy, while `passed is not True` insists on the actual value `True`.

Now add `"license": True` to `REQUIRED`, and predict which cases gain a blocker.

## 5 · Decisions on one card

**Predict.**

```quiz
Why does `blockers` compare `REQUIRED` with `checks.keys()` instead of relying on `all(checks.values())`?
- `all()` is slower on dictionaries
* `all()` can't see a check that was never recorded
- `checks.keys()` sorts the names
```

| Term | Meaning | Today's example |
|---|---|---|
| dependency | the work relies on it | `C`'s helper |
| assumption | believed, not yet shown | every branch uses one record layout |
| risk | might happen, with a cost | eight hours of rework, chance 0.25 |
| blocker | already stops a required step | the failed restore test |
| expected total | `planned + chance * rework` | 3.0 and 2.5 hours, not a guarantee |
| `all(...)` | `True` when nothing is false, even when empty | pair it with a required-key check |

The rule for the day: **an estimate ranks the options, but a failed required check blocks all of them. Check that required evidence is present, not just that nothing recorded is false.**

**Write a decision record.** Give it a date and an owner. State the goal, the alternatives, the key assumption, the estimates, the decision, its consequence and a review trigger, such as "revisit if the rework chance is re-estimated." Assign the restore test to the release engineer. If it still fails at the deadline, escalate to the release lead. Then write two short updates: give maintainers the failing check and the next diagnostic, and give desk staff the service impact and the time of the next update.

**Independent practice** Extend `blockers` so it also reports, separately, any recorded check that isn't in `REQUIRED`. Test it on the five cases above and on a checklist with an extra `"notes": True`. Then explain why the decision record should keep the rejected alternative's costs, and the reason it was rejected, even after the release ships.

## 6 · Exit ticket

In two or three sentences: **Which fact blocks the release right now? Which estimate could change the implementation choice? Explain why recording the rejected alternative helps the next maintainer.** Save your answer to `submissions/lesson_062_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`all`](https://docs.python.org/3/library/functions.html#all) in the built-in functions. Read the equivalent loop shown there, and find the line that makes an empty iterable return `True`. Then read the entry for `any`, a little further down, and predict what `any({}.values())` returns. Pairs with Sections 2 and 4.

**Coming up:** HW-024, the backport review, is due **{date:homework-HW-024}, 11:59 p.m. CT**; its release and escalation notes use today's record. On {date:class-L063}, continue with [Lesson 063: reviewing AI-assisted changes](class_063.html).

Python Built-in Functions · all | https://docs.python.org/3/library/functions.html#all
