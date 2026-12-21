---
format: deep
prereq: Lesson 095 (normalizing equivalent records), Lesson 094 (recognizing a feed version) and Lesson 093 (limiting the public response).
recall-answer: It printed **`True False`**. The generated `__eq__` compares the `free` fields, 2 and 2, so `a == b` is `True`; but `a` and `b` were created separately, so they are **different objects** and `a is b` is `False`.
recall-check: ["true|equal", "false|not (the )?same|different|distinct|not identical|separate"]
---
**What you'll be able to do after this lesson**

- Describe a shadow comparison: the current path serves the public, the candidate is only compared.
- Pair observations by a unique snapshot ID, not by branch name or by position.
- Use `zip(..., strict=True)` to detect a feed that ends early, and say what it still can't check.
- Index observations in a dictionary with a duplicate check, and compare key sets before values.
- Decide whether to switch, using an independent expected result and a named recovery path.

**Recall · 2 minutes** In Lesson 095, `a = direct(2)` and `b = from_holds(6, 4)`. What did `print(a == b, a is b)` show, and why?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: two green signs

For the same Bay snapshot, the old feed reports **one** free desk and the candidate reports **nine**. Both signs say *space*. Which comparison from Lesson 095 finds the disagreement? Comparing the normalized counts: `Snapshot(1) == Snapshot(9)` is `False`, even though the labels match.

Today you'll pair up observations from the two feeds, detect incomplete evidence, and decide whether Meridian should switch.

## 1 · Compare like with like

In a **shadow comparison**, the current path still supplies the public result. The candidate computes its result only for comparison, and never updates the sign. In this lesson you **replay** synthetic inputs, so nothing live is involved. A live shadow path would need its own review: it costs computing time, it reads real data, and it might write somewhere by accident.

Each **snapshot ID** here uniquely identifies one branch at one observation time. Compare normalized counts only when the IDs match. The branch name by itself is too weak: a second visit to Bay an hour later can legitimately show a different count, and pairing it with the first visit would report a false disagreement.

Agree on what **stops** the change before you look at any results: for example, "any missing snapshot or any changed count blocks the switch". Deciding afterwards invites explaining away the evidence you don't like.

**Predict.**

```quiz
Why pair observations by snapshot ID rather than by branch name?
* Two visits to the same branch can have different counts
- Branch names might be misspelled
- IDs sort faster than names
? The name doesn't identify one observation.
```

```quiz
During a shadow comparison, which path updates the public sign?
- The candidate, so its errors are visible
* The current path; the candidate's result is only compared
- Both, alternately
```

## 2 · Inspect an ordered replay

Both lists below are ordered by snapshot ID. Predict which pairs the loop examines and what evidence survives if the candidate stops early.

```python
old = [("A", 2), ("B", 0), ("C", 4)]
candidate = [("A", 2), ("B", 1)]
differences = []
try:
    for left, right in zip(old, candidate, strict=True):
        if left[0] != right[0]:
            raise ValueError("different snapshots")
        if left[1] != right[1]:
            differences.append(left[0])
except ValueError:
    print("incomplete comparison")
print(differences)
```

It prints `incomplete comparison` and then `['B']`. The loop examines A (equal) and B (old 0, candidate 1), so B goes into `differences`. When the loop asks for a third pair, the candidate list has run out. With `strict=True`, `zip` raises `ValueError` (its message is `zip() argument 2 is shorter than argument 1`), and the `except` reports the comparison as incomplete. The partial list `['B']` survives, but a partial list can't establish readiness: nobody compared C.

Ordinary `zip` would silently stop after B, and C would be omitted without any sign. `strict` needs Python 3.10 or later.

Even `strict=True` checks only **lengths**. It pairs items by **position**, so two equal-length lists in different orders would pair A with C. That's why the loop also compares `left[0]` with `right[0]` and raises `different snapshots` when the IDs don't match.

**Predict.**

```quiz
Without `strict=True`, what would the code above print?
- `incomplete comparison` and then `['B']`
- `['B', 'C']`
* Only `['B']`
? Plain `zip` stops quietly at the shorter list.
```

```quiz
Two feeds have equal lengths but reversed order. Does `strict=True` match observations by ID?
* No: it pairs by position and checks only length, so check IDs or index by ID
- Yes: `strict` sorts both inputs first
- Yes: `strict` raises if the IDs differ
```

## 3 · Design an order-independent check

Now imagine receiving the same three snapshots in **reverse** order. Instead of pairing by position, build two dictionaries keyed by ID. Two dictionaries are equal when they have the same keys with the same values, whatever the insertion order. Before comparing values, compare the **sets of keys**: a key in only one dictionary means a missing snapshot, which is a different problem from a changed count.

Watch for **duplicates**. Building a dictionary by repeated assignment keeps only the **last** value for a key: `dict([("A", 2), ("A", 5)])` is `{'A': 5}`. Two observations labelled A become one, and the first one disappears without a trace. So check `if snap_id in table` before each insert, and raise if it's already there.

**Predict.**

```quiz
How could two observations for ID A become one during indexing?
- `dict` raises `KeyError` on the second A
* Assigning to the same key replaces the previous value
- The two values are added together
```

## 4 · Worked example: index, compare, then check against expectation

`index` builds a dictionary from `(id, free)` pairs and rejects duplicates. `ready` returns `True` only for equal, nonempty mappings. `report` lists missing IDs and changed counts. Predict all eight lines, then press **Show example output**.

```runbox
# Worked example: index by ID, compare by key, check against expectation
def index(pairs):
    table = {}
    for snap_id, free in pairs:
        if snap_id in table:
            raise ValueError(f"duplicate snapshot {snap_id}")
        table[snap_id] = free
    return table

def ready(old, new):
    return bool(old) and old == new

def report(old, new):
    missing = sorted(old.keys() ^ new.keys())
    changed = sorted(k for k in old.keys() & new.keys() if old[k] != new[k])
    return missing, changed

old = index([("A", 2), ("B", 0), ("C", 4)])
new = index([("C", 4), ("B", 0), ("A", 2)])        # same snapshots, reversed
print(ready(old, new), list(old) == list(new))

print(dict([("A", 2), ("A", 5)]))
try:
    index([("A", 2), ("A", 5)])
except ValueError as error:
    print(error)

for candidate in [{"A": 2, "B": 0}, {"A": 2, "B": 1, "C": 4}, {}]:
    print(ready(old, candidate), report(old, candidate))
print(ready({}, {}))

# Worked out by hand from capacity and held, independently of both converters
expected = {"A": 2, "B": 0, "C": 3}
print(ready(old, new), report(expected, new))
```

```output
True False
{'A': 5}
duplicate snapshot A
False (['C'], [])
False ([], ['B'])
False (['A', 'B', 'C'], [])
False
True ([], ['C'])
```

The reversed feed matches: `ready` is `True`, even though the insertion orders differ. Plain `dict` keeps only `A: 5`, while `index` refuses the duplicate.

The three candidates fail for three different reasons, and `report` says which: C is **missing**, B has a **changed** count, and an empty candidate is missing everything. Two empty feeds are equal, but `ready` still says `False`, because no evidence is not good evidence.

The last line is the important one. The two feeds agree completely, so `ready` is `True`. But for C, the hand-calculated expectation says 3, and both feeds say 4. Perhaps both converters counted a desk under repair. Agreement between two feeds shows they're consistent with each other, not that either is right. An **independently calculated** expected result checks the underlying meaning.

If you do switch, write down the recovery path: *the previous reader stays deployable, and the sign switches back to it if, for example, a daily replay shows any missing snapshot or changed count.*

Now change the candidate's C count to 3 in `new` and predict the first and last lines.

## 5 · Comparing feeds on one card

**Predict.**

```quiz
All replay counts agree between the two feeds. Why keep an independent expected result?
- To make the replay run faster
- Because equal dictionaries might still have different orders
* Both converters could share a mistaken assumption
? Agreement doesn't prove correctness.
```

| Code or idea | What it checks |
|---|---|
| `zip(old, new, strict=True)` | equal lengths; pairs by position only |
| `left[0] != right[0]` | the pair refers to the same snapshot |
| `if snap_id in table: raise` | no duplicate IDs are lost |
| `old.keys() ^ new.keys()` | IDs present on only one side |
| `bool(old) and old == new` | equal and nonempty |
| `expected` | the meaning, independently of both feeds |

The rule for the day: **pair observations by unique ID, treat missing or duplicate evidence as a stop, and check agreement against an independent expectation before you switch, with a way back.**

**Independent practice** Write `decide(old_pairs, new_pairs, expected)` that indexes both feeds, returns `"switch"` only when both mappings are nonempty and equal to each other and to `expected`, and otherwise returns `"hold"` together with the `report`. Test a missing ID, a changed count, two empty inputs, a duplicate and a case where both feeds agree on the wrong count. Finish with one comment naming the previous reader as the recovery path and a condition for switching back.

## 6 · Exit ticket

In two or three sentences: **Explain how one missing snapshot and one mismatched count affect your recommendation. Name one question even a perfect comparison leaves unanswered.** Save your answer to `submissions/lesson_096_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [zip and strict mode](https://docs.python.org/3.12/library/functions.html#zip) in the built-in functions. Find what happens to leftover items without `strict`, and what `strict=True` raises. Pairs with Sections 2 and 4.

**Coming up:** HW-035, versioned shelf counts, is due **{date:homework-HW-035}, 11:59 p.m. CT**. The Pack 32 lab, a desk feed migration, is on **{date:lab-Week-32}**, followed by the Pack 32 quiz on **{date:quiz-Week-32}**. Pack 33 starts on {date:class-L097} with [Lesson 097: define the timed operation](../week_33/class_097.html).

Python 3.12 · zip and strict mode | https://docs.python.org/3.12/library/functions.html#zip
