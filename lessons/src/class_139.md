---
format: deep
prereq: Lesson 138 (correction fractions and their denominators), Lesson 095 (frozen data classes and equality) and Lesson 015 (sets and membership).
recall-answer: Three of the six cases were **corrected**, one was confirmed, and two (pending and escalated) were unresolved. The fraction is **0.75**, three corrections out of the **four** cases with a decision. It describes only the reviewed cases that reached an outcome, not every lookup.
recall-check: ["0?\\.75|3 ?/ ?4|3 out of 4|three.{0,20}four|75", "decid|decision|confirm|four|unresolved|pending|escalat"]
---
**What you'll be able to do after this lesson**

- Describe an AI service by its purpose, affected people, permitted actions and exclusions before you describe its model.
- List every component on the route from input to review, each with a version and an owner.
- Compare two inventories by the union of their component names, so that additions and removals both show up.
- Explain why a service can change materially while its classifier stays the same.
- Draft a short inventory card that names a trigger for reassessment.

**Recall · 2 minutes** In Lesson 138, the latest statuses were corrected, confirmed, pending, corrected, escalated and corrected. What correction fraction did the report give, and which cases made up its denominator?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: which system did we test?

Last month Meridian Library tested a candidate FAQ classifier. This month's proposal has the same name, but two things around it have changed: the collection of public notices it draws answers from, and the rule for referring a visitor to the desk. In Lesson 094, an updated feed format could break a reader written for the old one. A tested system can be outdated in the same way: the evidence fits the old combination of parts, not the new one.

Today you'll write down exactly which parts make up the service, who owns each one, and which differences between the tested and proposed versions mean that earlier evidence needs another look.

## 1 · Start with the use, then trace the route

**Governance** assigns responsibility for decisions about a system throughout its life: who may approve it, who corrects it and what would trigger a new review. An inventory for governance starts with the **use**, not the model:

- **Purpose:** help visitors choose the right public information page.
- **Affected people:** visitors who ask questions, and desk staff who handle referrals.
- **Permitted actions:** suggest a page, or offer the desk.
- **Exclusions:** the service cannot change reservations or decide borrowing eligibility.
- **Decision makers:** the director owns the trial decision; the desk lead owns individual corrections.

Next, trace the route a request takes: menu input, classification, source lookup, display and review. Include the parts that are easy to forget, such as **diagnostic copies** of requests and the **fallback menu** that visitors see when automation abstains. Record a version and an owner for each component. A model identifier alone can't tell a reviewer which notices were available or which requests went to staff.

**Predict.**

```quiz
Why does the fallback menu belong in the inventory?
- It contains the classifier's weights
* It decides what visitors can do when automation abstains, so it changes the overall service
- Only components that use a model need an owner
```

```quiz
Which entry belongs on the exclusions line of Meridian's inventory?
- Suggest a public information page
- The director owns the trial decision
* Change a reservation or decide borrowing eligibility
```

## 2 · Compare two inventories

Each component is recorded as a frozen data class with a version and an owner. The proposal copies the tested inventory, then replaces two entries. Predict which names the last line prints. The version strings are invented labels.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Component:
    version: str
    owner: str

tested = {"router": Component("A", "engineering"),
          "notices": Component("7", "content"),
          "review": Component("2", "desk")}
proposed = dict(tested)
proposed["notices"] = Component("8", "content")
proposed["review"] = Component("3", "desk")
print(sorted(k for k in tested if tested[k] != proposed[k]))
```

It prints `['notices', 'review']`. A data class compares its fields, so two `Component` values with the same version and owner are equal, and `router` is not flagged. `dict(tested)` made a new dictionary, so replacing entries in `proposed` left `tested` alone.

What does that mean for the evidence? Results about the routing logic may still inform the decision. Claims about source validity and staff workload need checks on the **new combination**, because the notices and the referral rule both changed. One more caution: `frozen=True` stops code from changing an inventory entry after it's made. It does not enforce what the real service can access.

**Predict.**

```quiz
The classifier weights are unchanged, but the notices moved from version 7 to 8. Which check needs another look?
- None: the classifier was already tested
- Only the router's speed
* Whether replies are still supported by eligible sources
```

```quiz
What happens if code runs `tested["router"].owner = "desk"`?
- The owner changes in both inventories
* An error is raised, because the data class is frozen
- Nothing happens, silently
```

## 3 · Diagnose an omitted dependency

Engineering now proposes a **diagnostic export** that copies requests for troubleshooting. In a scratch copy, add `proposed["export"] = Component("1", "data")` to the second mapping only, and predict what the last line prints. The loop walks the names in `tested` only, so it never looks at `export`: the new component is silently missed.

Now try the other direction. Delete `review` from `proposed` with `del proposed["review"]` and run again. The loop reaches `review`, looks it up in `proposed`, and raises `KeyError`. A loop over the old names alone misses additions and can crash on removals.

The fix is to compare the **union** of names, `tested.keys() | proposed.keys()`, and to classify each name as added, removed or changed. For the export, also name its data owner and one field that should never be copied, such as a visitor's card number.

**Predict.**

```quiz
After adding `export` to `proposed` only, what does the original last line print?
- `['export', 'notices', 'review']`
* `['notices', 'review']`, missing the export
- A `KeyError` for `export`
```

```quiz
Which expression gives every component name from both inventories?
- `tested.keys() & proposed.keys()`
- `tested.keys() - proposed.keys()`
* `tested.keys() | proposed.keys()`
```

## 4 · Worked example: added, removed and changed

This helper walks the union of names and sorts each one into a list. The proposal adds the export, drops the fallback menu, updates the notices and moves the review queue to a new owner **without** a version change. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: compare inventories by the union of names
from dataclasses import dataclass

@dataclass(frozen=True)
class Component:
    version: str
    owner: str

def compare(old, new):
    names = old.keys() | new.keys()
    added = sorted(n for n in names if n not in old)
    removed = sorted(n for n in names if n not in new)
    changed = sorted(n for n in names
                     if n in old and n in new and old[n] != new[n])
    return added, removed, changed

tested = {"router": Component("A", "engineering"),
          "notices": Component("7", "content"),
          "review": Component("2", "desk"),
          "fallback": Component("1", "desk")}
proposed = {"router": Component("A", "engineering"),
            "notices": Component("8", "content"),
            "review": Component("2", "operations"),
            "export": Component("1", "data")}
added, removed, changed = compare(tested, proposed)
print("added:", added)
print("removed:", removed)
print("changed:", changed)
print(tested["review"] == proposed["review"])
```

```output
added: ['export']
removed: ['fallback']
changed: ['notices', 'review']
False
```

`review` counts as changed even though its version is still `2`: the owner field differs, and the data class compares every field. That matters for governance, because a new owner may have different staff, hours and training. The removed fallback menu matters too. Without it, a visitor whose question the classifier can't place may have nowhere to go.

Now give `router` a new owner as well, and predict the `changed` line before you run it.

## 5 · The governed system on one card

**Predict.**

```quiz
Which difference would the original loop from Section 2 miss entirely?
- A notices version change from 7 to 8
- An ownership transfer on `review`
* A component that exists only in the proposed inventory
```

| Inventory item | What it records |
|---|---|
| Purpose and exclusions | what the service may do, and what it must never do |
| Affected people | visitors and staff whose experience the service changes |
| Component, version, owner | each step on the route, including fallback and diagnostic copies |
| Union of names | additions and removals, not just changed entries |
| Reassessment trigger | the change that sends earlier evidence back for review |

The rule for the day: **evidence belongs to one exact combination of components. Compare inventories by the union of names, and treat a new version, a new owner or a new component as a reason to recheck the claims it affects.**

**Independent practice** Write your own helper that returns the sorted names of added, removed and changed components, without looking back at Section 4. Test one ownership transfer without a version change, one removal and one addition. Then draft a four-line inventory card for Meridian's proposal: the intended use, one prohibited use, the responsible decision maker and the trigger for reassessment.

## 6 · Exit ticket

In two or three sentences: **Explain why a classifier with unchanged weights can still be part of a materially changed service. Give one specific check that should be repeated.** Save your answer to `submissions/lesson_139_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [`dataclasses.dataclass`](https://docs.python.org/3.12/library/dataclasses.html#dataclasses.dataclass) in the Python 3.12 library reference. Find what the `eq` and `frozen` parameters do, and how the generated `__eq__` compares two instances. Pairs with Sections 2 and 4.

**Coming up:** HW-050, risk coverage, is due **{date:homework-HW-050}, 11:59 p.m. CT**. On {date:class-L140}, continue with [Lesson 140: connect risks to controls](class_140.html).

Python 3.12 · Data classes | https://docs.python.org/3.12/library/dataclasses.html#dataclasses.dataclass
