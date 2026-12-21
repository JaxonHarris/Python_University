---
format: deep
prereq: Lesson 139 (the governed system and its inventory), Lesson 015 (sets and membership) and Lesson 017 (comprehensions).
recall-answer: The **notices** and **review** entries changed while the router stayed the same. Evidence about the **routing** logic may still inform the decision, but claims about source validity and staff workload need new checks on the new combination of components.
recall-check: ["notice|review|source", "rout|classif|router"]
---
**What you'll be able to do after this lesson**

- Describe a risk as a chain: a condition, a failure and a consequence for a person.
- Classify a control as preventive, detective or corrective.
- Give each control an owner, a trigger, a checkable expectation and a record of the result.
- Use set differences to find risks without controls and controls without owners.
- Explain why an assigned owner is not evidence that a control works.

**Recall · 2 minutes** In Lesson 139, the proposed inventory kept the router but changed two other entries. Which entries changed, and which earlier evidence could still inform the decision?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a Hill notice for a Bay question

A visitor asks when the Bay branch opens on Saturday. The reply shows a notice about Hill's Saturday hours. Both notices share the topic "hours", but only one matches the branch and the date. In Lesson 139 the inventory said **what** the service is made of. Today you'll ask **what could go wrong** with it, and what would catch the mistake.

You'll connect a concrete harm to a control, assign an owner to that control and define evidence that the control actually works.

## 1 · Risks as chains, controls as actions

Write a risk as a chain of three parts:

- **Condition:** the source lookup matches on topic alone.
- **Failure:** a visitor sees another branch's hours.
- **Consequence:** the visitor makes a wasted trip.

A **control** is an action intended to reduce the likelihood or the impact of that failure. Controls come in three kinds:

- A **preventive** control acts before harm: check branch and date before a notice is displayed.
- A **detective** control finds a failure that already happened: periodically compare sampled replies with approved notices.
- A **corrective** control repairs the damage: the desk replaces a wrong route and escalates the source conflict.

Give each control an **owner**, a **trigger**, a **checkable expectation** and a **record** of the result. Even with good controls, some harm stays possible. That remainder is **residual risk**: an approved notice could itself contain a mistake, and a scope check can't catch it.

**Predict.**

```quiz
What type of control checks the branch before a notice is displayed?
- Detective
- Corrective
* Preventive
```

```quiz
A weekly sample finds a wrong answer that visitors already saw. What kind of control found it?
* Detective
- Preventive
- Corrective
```

## 2 · Find gaps in the map

For this rehearsal, every listed risk needs at least one mapped control. Predict which risk lacks coverage and which control reference lacks a known owner entry.

```python
risks = {"wrong_branch", "extra_fields", "no_review"}
links = {"wrong_branch": {"scope_test"}, "extra_fields": {"field_test"}}
owners = {"scope_test": "content"}
covered = {r for r, controls in links.items() if controls}
mentioned = {c for controls in links.values() for c in controls}
print(sorted(risks - covered))
print(sorted(mentioned - owners.keys()))
```

The first line prints `['no_review']`: no control addresses a review option that visitors can't reach. The second prints `['field_test']`: the field test is mentioned in `links` but has no entry in `owners`. `owners.keys()` behaves like a set, so the difference works directly.

Assigning a role to `field_test` would close a **documentation** gap. It still takes evidence to establish that the field test detects an unwanted copy. An owner is the person who must act; a passing test or observation shows that the expected behavior happens.

**Predict.**

```quiz
What would `sorted(risks - covered)` print if `links` also had `"no_review": set()`?
- `[]`
* `['no_review']`
- `['no_review', 'wrong_branch']`
```

```quiz
`owners["field_test"] = "data"` is added. What has that established?
- That the field test blocks extra fields
- That no visitor data can leave the service
* Who is responsible for the field test, and nothing about whether it works
```

## 3 · Turn a promise into a check

"We protect visitor data" is a promise, not a check. A checkable version names a behavior: **only approved fields leave the service in the reporting export**. Then a test supplies an extra field that must not leave, and verifies the result.

Here is one way to write it. The approved fields are `APPROVED = {"topic", "branch", "route"}`, and the export keeps only those keys: `{k: request[k] for k in sorted(APPROVED) if k in request}`. The test request also carries an invented `"card_token": "T-0000"`. Two checks follow: `set(row) <= APPROVED` asks whether every exported key is approved, and `"card_token" in row` asks whether the token leaked. Predict both values before you read on.

The first is `True` and the second is `False`: `<=` between sets is a subset test, and the token was supplied but did not leave. In a scratch file, write the export and both checks, and run them to confirm. A test like this gives a reviewer something to inspect. The control record should still say three things: **who** inspects failures (the data owner), **what** the reviewer sees (the test's name, input and result) and **when** a failure must stop any expansion of the trial (whenever it fails on the proposed version).

**Predict.**

```quiz
In your scratch file, add `"card_token"` to `APPROVED`. What do the two checks print?
* `True True`
- `True False`
- `False True`
```

## 4 · Worked example: at least one, or all?

The homework asks which risks have **no** linked control with an assigned owner. A role counts as assigned only when its stripped string is not empty. This example checks three sets of controls with `any` and `all`, so you can compare the two rules. Predict all three lines, then press **Show example output**.

```runbox
# Worked example: any versus all, including an empty set of controls
owners = {"scope_test": "content", "date_test": "  ", "field_test": ""}
for controls in [{"scope_test", "date_test"}, {"date_test", "field_test"}, set()]:
    flags = [bool(owners.get(c, "").strip()) for c in sorted(controls)]
    print(sorted(controls), flags, any(flags), all(flags))
```

```output
['date_test', 'scope_test'] [False, True] True False
['date_test', 'field_test'] [False, False] False False
[] [] False True
```

The first risk has two controls and one valid owner, so `any` says it's covered under today's rule, while `all` says it isn't. The blank `"  "` owner strips to an empty string and counts as unassigned. The last line is the trap: `all` of an **empty** list is `True`, because no element fails. If every listed control were mandatory, a risk with no controls at all would pass an `all` check by accident. An "every control" rule needs a separate check for an empty set.

Now add `"date_test": "desk"` to `owners`, and predict the first line again.

## 5 · Risks and controls on one card

**Predict.**

```quiz
A notice passed every scope check, but the time printed on it is wrong. What does this illustrate?
- A missing preventive control
* Residual risk
- A control without an owner
? Correct scope can't guarantee accurate source content.
```

| Term | Meaning in Meridian's map |
|---|---|
| Risk chain | condition, failure, consequence: topic-only lookup, wrong branch, wasted trip |
| Preventive control | blocks the failure before display: branch and date check |
| Detective control | finds a failure afterwards: sampled reply comparison |
| Corrective control | repairs it: the desk replaces the route and escalates |
| Owner | the role that acts on the control's results; not proof it works |
| Residual risk | harm still possible after the controls, such as a wrong approved notice |

The rule for the day: **every risk needs a control, every control needs an owner, and every owner needs evidence. A set difference finds the first two gaps; only a test or an observation closes the third.**

**Independent practice** Write a function that returns the sorted risks whose mapped controls all lack an assigned owner. Test an empty set of controls, a control with a blank owner, a control missing from `owners`, and a risk with two controls and one valid owner. Then write a second version for a policy where every listed control is mandatory, and explain in a comment why the empty set needs its own check.

## 6 · Exit ticket

In two or three sentences: **Give one risk, a named owner role, a specific test for its control and one uncertainty that remains after that test passes.** Save your answer to `submissions/lesson_140_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Set types, `set` and `frozenset`](https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset) in the Python 3.12 library reference. Find the operators for difference, union and subset, and the note on which methods accept any iterable. Pairs with Sections 2 and 3.

**Coming up:** HW-050, risk coverage, is due **{date:homework-HW-050}, 11:59 p.m. CT**; its `uncovered` function builds on today's practice. On {date:class-L141}, finish the pack with [Lesson 141: check evidence before a decision](class_141.html).

Python 3.12 · Set differences | https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset
