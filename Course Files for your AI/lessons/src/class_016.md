---
format: deep
prereq: Lesson 015 (sets, and keeping the original event list), Lesson 014 (unpacking `(branch, quantity)` pairs) and Lesson 009 (dictionaries, `.get()` and `in`).
recall-answer: A set keeps each value **once** and has no reliable order, so it throws away repeats and arrival order. Questions like "how many scans?" or "which came first?" need the original list of events.
recall-check: ["repeat|duplicat|twice|order|arriv|first|how many|count|events?"]
---
**What you'll be able to do after this lesson**

- Explain why a dictionary holds **one value per key**, and predict what a repeated key does.
- Tell a **missing key** apart from a key whose value is **zero**, with `in` and `.get()`.
- **Accumulate** a total per key with `totals[key] = totals.get(key, 0) + amount`, and trace it pass by pass.
- Choose between **counting records** (`+ 1`) and **summing quantities** (`+ amount`).
- Write a function that returns a new summary dictionary and leaves its input alone.

**Recall · 2 minutes** In Lesson 015, why did the desk keep the original list of scans even after building a set from it?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: which number did the manager ask for?

Pack 6 turns Meridian Library's raw records into a report a manager can use. All branches and numbers are **made up** for practice. Every day the branches send **batches of checkout slips**. Each batch is a pair: the branch name and the number of loans in it. North sends five slips in the morning and two in the afternoon. West sends three at noon.

The manager asks two questions that sound alike: *How many deliveries arrived?* and *How many loans did each branch report?* Write down your two predictions now. The first answer is a **count of records**; the second is a **sum of quantities per branch**. By the end of class you'll build both from the same list of pairs, using a dictionary keyed by branch.

Pack 3 introduced dictionaries as lookups: give a key, get its value. Today they become **accumulators**: a running total for each key that grows as the records arrive.

## 1 · What a key can hold

```python
latest = {"North": 5, "West": 3, "North": 2}
print(latest["North"])
print(len(latest))
print(latest.get("East", 0))
print("East" in latest)
```

A dictionary stores **one value per key** at a time. The dictionary as written mentions North twice, and the second entry **replaces** the first before any loop runs. So `latest["North"]` is `2`, the dictionary has `2` keys, and the five morning slips can't be recovered from it. A dictionary is a summary, not a log.

`.get("East", 0)` returns the default `0` because East is absent, and it **adds nothing**: the membership check `"East" in latest` is still `False`. Keep this distinction in mind all week. In a numeric summary, a branch that **reported zero** loans and a branch that **didn't report at all** can both print as `0`. Only `in` tells them apart.

**Predict.**

```quiz
`d = {"A": 1, "B": 2, "A": 9}`. What is `len(d)`?
- `3`
- `1`
* `2`
? The second `"A"` replaces the first value.
```

```quiz
`d = {"North": 2}`, then `x = d.get("East", 0)`. What is `"East" in d` now?
* `False`, because `.get` returns the default without adding a key
- `True`, because `.get` added East with the default
- An error, because East is missing
```

## 2 · Accumulate one batch at a time

```python
batches = [("North", 5), ("West", 3), ("North", 2)]
totals = {}
for branch, loans in batches:
    previous = totals.get(branch, 0)
    totals[branch] = previous + loans
    print(branch, previous, totals[branch])
```

Trace three columns on paper: `branch`, `previous` and the new total. On the first North row the dictionary is empty, so `previous` is `0` and North becomes `5`. West gets its own entry, `0` then `3`. When North reappears, the lookup recovers `5`, the addition gives `7`, and the assignment stores `7` for the next pass. The output is `North 0 5`, `West 0 3`, `North 5 7`.

Why `.get(branch, 0)` and not `totals[branch]`? The first time a branch appears, it isn't a key yet, and square brackets raise `KeyError`. The default `0` means "nothing counted so far", which is exactly right for a branch's first batch.

Here's a claim you can check at any point: **after every pass, each key holds the sum of the batches seen so far for that branch.** That's how you test a loop before it finishes. Now move `totals = {}` inside the loop on paper. Which row first shows the damage?

**Predict.**

```quiz
`totals = {}`, then `totals["Bay"] = totals["Bay"] + 1`. What happens?
- `totals` becomes `{'Bay': 1}`
* `KeyError`
- `totals` becomes `{'Bay': 0}`
? `"Bay"` isn't a key yet.
```

```quiz
In the loop above, `totals = {}` is moved inside the loop. What does `totals` hold at the end?
- `{'North': 7, 'West': 3}`
- `{'North': 5, 'West': 3}`
* `{'North': 2}`
? Each pass starts from an empty dictionary.
```

## 3 · Count instead of adding quantities

```python
batches = [("West", 0), ("North", 4), ("West", 6)]
deliveries = {}
for branch, loans in batches:
    deliveries[branch] = deliveries.get(branch, 0) + 1
for branch, count in deliveries.items():
    print(branch, count)
```

Same loop shape, one change: the increment is **`+ 1` per record**, not `+ loans`. West reported twice, even though one of its deliveries contained zero loans, so West's count is `2` and North's is `1`. The output is `West 2` then `North 1`.

`.items()` gives each key with its current value, and the `for` line unpacks the pair, as in Lesson 014. Dictionaries keep **insertion order**: a key stays where it was first added. Updating West a second time does not move it behind North.

Change the program to print the total loans per branch instead (`+ loans`). West then shows `6`. A clerk could see **two deliveries** and **six loans** for West on the same report, and both numbers are right; they answer different questions.

**Predict.**

```quiz
With the batches above, what is `deliveries["West"]` after the loop?
* `2`, one per record
- `6`, the loans added together
- `1`, because the zero batch doesn't count
```

```quiz
West is updated on the first and third passes. Where does West appear when you loop over `deliveries.items()`?
- Last, because it was updated most recently
* First, because a key keeps the position where it was first inserted
- In a random position
```

## 4 · Worked example: the loan summary

Here are both summaries as functions, run on a day where East sent a batch with zero loans and South sent nothing. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: the Meridian loan summary
def branch_totals(batches):
    totals = {}
    for branch, loans in batches:
        totals[branch] = totals.get(branch, 0) + loans
    return totals

def delivery_counts(batches):
    counts = {}
    for branch, loans in batches:
        counts[branch] = counts.get(branch, 0) + 1
    return counts

batches = [("North", 5), ("West", 3), ("North", 2), ("East", 0)]
totals = branch_totals(batches)
print(totals)
print(delivery_counts(batches))

grand = 0
for branch, loans in batches:
    grand = grand + loans
check = 0
for total in totals.values():
    check = check + total
print(grand, check)
print("East" in totals, totals["East"])
print("South" in totals, totals.get("South", 0))
```

```output
{'North': 7, 'West': 3, 'East': 0}
{'North': 2, 'West': 1, 'East': 1}
10 10
True 0
False 0
```

Walk through it. Each function builds a **new** dictionary inside itself and returns it, so calling it twice starts clean both times, and `batches` is never changed. The totals and the counts come from the same records and answer different questions: North had 7 loans in 2 deliveries.

The third line is a **cross-check**: adding the raw quantities and adding the dictionary's values must agree, because every batch went into exactly one branch's total. If they ever differ, a record was lost or counted twice. The last two lines are the zero-versus-missing distinction from Section 1. East is in the dictionary with a real `0`; South is absent, and `.get` only *displays* a `0`.

Now break it. Move `totals = {}` above the `def` line, outside the function, and call `branch_totals(batches)` twice. The second call adds onto the first call's totals, and North reports 14.

## 5 · Rules for the wall

| You want | Write | Note |
|---|---|---|
| total per key | `d[k] = d.get(k, 0) + amount` | first appearance starts from 0 |
| count of records per key | `d[k] = d.get(k, 0) + 1` | counts a zero batch too |
| did this key report? | `k in d` | `.get` with a default can't tell you |
| look up a key that must exist | `d[k]` | `KeyError` is a useful alarm |
| keys with their values | `for k, v in d.items():` | insertion order |
| start every summary clean | create `{}` inside the function | never share one across calls |

The rule of thumb for the pack: **a list remembers every event; a dictionary keyed by branch remembers one running answer per branch.**

**Independent practice** Write `branch_totals(batches)` from memory, without looking at Section 4. Check it on an empty list, on a branch that reports only a zero, and on two non-adjacent rows for the same branch. Predict each dictionary first. Then add the raw quantities in one loop and the dictionary values in another. When must those two numbers agree, and what would it mean if they didn't?

## 6 · Exit ticket

In two or three sentences: **Explain how counting batches differs from summing loans, using one branch from today as an example. Describe a situation in which showing zero for a missing branch might mislead a supervisor.** Save your answer to `submissions/lesson_016_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): from the Python tutorial, **5.5 Dictionaries** at [docs.python.org/3/tutorial/datastructures.html](https://docs.python.org/3/tutorial/datastructures.html#dictionaries). Note what happens when you store a value under a key that is already in use. Pairs with Sections 1 and 2.

**Coming up:** HW-009 (busy branches) is due **{date:homework-HW-009}, 11:59 p.m. CT**; its first task is today's `branch_totals`. On {date:class-L017}, continue with [Lesson 017: list and dictionary comprehensions](class_017.html).

Python Tutorial · Dictionaries | https://docs.python.org/3/tutorial/datastructures.html#dictionaries
