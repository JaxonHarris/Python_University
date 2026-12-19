---
format: deep
prereq: Lesson 128 (check scope and effective dates), Lesson 127 (retrieve candidate sources) and Lesson 126 (abstain and offer the desk).
recall-answer: Only **`next`** is eligible on June 10. Its start is **inclusive**, so it applies from June 10, while `old` ends on June 10 and its end is **exclusive**. The draft is inside the dates but isn't approved.
recall-check: ["next", "inclusive|exclusive|boundary|start|end"]
---
**What you'll be able to do after this lesson**

- Explain what makes a claim grounded, and why an ID beside a sentence isn't enough.
- Group eligible sources by value with `setdefault` and `dict.items()`.
- Return an agreed value with its supporting IDs in a stable order.
- Abstain on missing or conflicting evidence, and keep the two reasons apart.
- Audit a draft reply and remove every claim the evidence doesn't support.

**Recall · 2 minutes** In Lesson 128, `old` ends on June 10, `next` starts on June 10, and `draft` covers June 10 but isn't approved. Which ID is eligible on June 10, and why?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: the extra sentence

A public notice says Bay closes at six. An assistant drafting the reply adds that the return desk closes then too. Which part of the reply has evidence?

Only the first part. The notice says nothing about the return desk, so the second claim is unsupported, however plausible it sounds. Today you'll tie each claim to its source IDs, check eligible sources for disagreement and withhold additions that no source supports.

## 1 · Keep each claim checkable

A **grounded** reply makes only claims that the supplied evidence supports. A **source ID**, a citation, lets a reviewer find the record behind a claim. Placing an ID beside a sentence doesn't establish support on its own. A reviewer compares the claim's **subject**, **date** and **meaning** with the source.

For this exercise, keep the problem small:

- One request asks for one fact, such as Bay's closing time on one date.
- Every eligible record has already passed the scope and date checks from Lessons 127 and 128.
- Every value is standardized, such as `18:00`, so equal values compare equal.

If all eligible records agree, return that value and the supporting IDs. With **no** records, or with **several distinct** values, offer the desk. Don't take a majority vote: duplicate copies of one outdated notice could outvote a single correct one, and counting copies can't tell you which source has authority.

**Predict.**

```quiz
A reply says "Bay closes at 18:00 [B1]". What must a reviewer check?
- Only that B1 exists in the catalog
* That B1's subject, date and meaning match the claim
- That the reply cites at least two sources
```

```quiz
Three eligible records say 18:00 and one says 17:00. What does today's rule do?
- Returns 18:00, the majority value
- Returns 17:00, the most cautious value
* Offers the desk, because the eligible records disagree
```

## 2 · Group sources by value

The mapping below has already passed the scope and date checks. Predict the result when a third source disagrees.

```python
def reply(evidence):
    support = {}
    for key, value in evidence.items():
        support.setdefault(value, []).append(key)
    if len(support) != 1:
        return "DESK"
    value, keys = next(iter(support.items()))
    return value, sorted(keys)

print(reply({"B2": "18:00", "B1": "18:00"}))
print(reply({"B2": "18:00", "B1": "18:00", "B3": "17:00"}))
print(reply({}))
```

`support.setdefault(value, [])` returns the list for that value, creating an empty one the first time, and `append` adds the source ID. After the loop, `support` maps each distinct value to the IDs that state it, so `len(support)` counts **distinct values**, not sources.

The first pair agrees, so it prints `('18:00', ['B1', 'B2'])`: both IDs, in a stable order, even though `B2` came first in the input. The second input has two distinct times, so the router abstains with `DESK`. The empty input also produces `DESK`, because `len(support)` is 0. A reviewer needs a separate reason to tell missing evidence from a conflict, and this version doesn't give one yet.

**Predict.**

```quiz
What does `reply({"B1": "18:00", "B4": "18:00", "B5": "18:00"})` return?
- `DESK`, because there are three sources
- `('18:00', ['B1'])`
* `('18:00', ['B1', 'B4', 'B5'])`
```

```quiz
Why does the function call `sorted(keys)` instead of returning `keys` as collected?
* So the same evidence always gives the same output, whatever order the mapping arrived in
- Because lists can't be returned from a function
- Because sorting removes duplicate IDs
```

## 3 · Audit a proposed reply

A synthetic notice, B1, applies to Bay on June 21 and says the **main building** closes at 18:00. Review this draft sentence:

"Bay and Hill close at 18:00 every Monday."

Circle each expansion beyond the evidence. **Hill** is a second branch that B1 doesn't mention. **Every Monday** turns one date into a recurring rule. The sentence also drops the facility, so a reader could assume the return desk follows the same hours. Rewrite it for just the supported branch, date and facility, and attach the ID:

"On June 21, the Bay main building closes at 18:00. [B1]"

**Predict.**

```quiz
Which part of "Bay and Hill close at 18:00 every Monday" does B1 support?
- Hill's closing time
- The Monday schedule
* Bay's main building closing at 18:00 on June 21
```

```quiz
After the rewrite, what should the reply say about return desk hours?
- That they match the main building
* Nothing from B1: it has no evidence about the return desk
- That the return desk closes at 17:00
```

## 4 · Worked example: two questions, two checks

A visitor asks when the Bay building closes **and** when returns close. Filter evidence for each question separately, then check each mapping on its own. This version also returns a reason with `DESK`. Predict all three lines, then press **Show example output**.

```runbox
# Worked example: two questions, two separate checks
def check(evidence):
    support = {}
    for key, value in evidence.items():
        support.setdefault(value, []).append(key)
    if not support:
        return "DESK", "missing"
    if len(support) > 1:
        return "DESK", "conflict"
    value, keys = next(iter(support.items()))
    return value, sorted(keys)

building = {"B2": "18:00", "B1": "18:00"}
returns = {}
print("building:", check(building))
print("returns:", check(returns))
building["B3"] = "17:00"
print("building:", check(building))
```

```output
building: ('18:00', ['B1', 'B2'])
returns: ('DESK', 'missing')
building: ('DESK', 'conflict')
```

The building question has agreeing evidence, so it gets a value and both IDs. The returns question has no eligible evidence at all, so it gets `DESK` with the reason `missing`. Adding B3 with a different time turns the building answer into `DESK` with the reason `conflict`. Both cases offer the desk publicly, but staff need different follow-ups: **missing** means someone should publish a suitable source, and **conflict** means someone should resolve the disagreement between eligible records.

A combined reply makes the partial answer and the open question clear: "On June 21, the Bay main building closes at 18:00. We don't have a published time for the return desk, so please check with the library desk." It doesn't promise that staff have been contacted.

Now set `returns = {"R1": "17:30"}` before the first print, and predict the second line.

## 5 · Grounded replies on one card

**Predict.**

```quiz
Why keep `missing` and `conflict` as separate internal reasons?
- Visitors see a different message for each
- So the function can return a majority value for conflicts
* Each one needs a different fix: a new source, or a resolved disagreement
```

| Situation | Result | Internal reason |
|---|---|---|
| eligible records agree | the value and its sorted IDs | none needed |
| no eligible records | `DESK` | `missing`: a source is needed |
| eligible records disagree | `DESK` | `conflict`: the disagreement needs resolving |
| a claim goes beyond its source | remove it | the citation doesn't cover it |

The rule for the day: **say only what an eligible source supports, cite every supporting ID in a stable order, and offer the desk when evidence is missing or in conflict.**

**Independent practice** Write a function that accepts two independently filtered evidence mappings, one for building hours and one for returns, and calls your checker separately for each. Test agreement on the building and missing evidence on returns. Draft a response that makes the partial answer and the remaining question clear, without suggesting that staff have already been contacted.

## 6 · Exit ticket

In two or three sentences: **Name one reason to abstain despite several matching records. Describe one review you would add if a model later paraphrased the verified fact.** Save your answer to `submissions/lesson_129_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [`dict.items`](https://docs.python.org/3.12/library/stdtypes.html#dict.items) in the mapping types section. Read what a view object is, then look up `setdefault` a few entries below. Pairs with Sections 2 and 4.

**Coming up:** HW-046, effective source dates, is due **{date:homework-HW-046}, 11:59 p.m. CT**. The Pack 43 lab, the Meridian evidence desk, and the Pack 43 quiz are on **{date:lab-Week-43}**. Pack 44 starts on {date:class-L130} with [Lesson 130: build a confusion matrix](../week_44/class_130.html).

Python 3.12 · Dictionary items | https://docs.python.org/3.12/library/stdtypes.html#dict.items
