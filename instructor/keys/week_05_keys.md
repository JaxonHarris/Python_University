# Pack 5 · Private instructor guide

Release only feedback appropriate to a submitted attempt. Use synthetic
records when demonstrating these examples. Keep individual skill evidence
separate from any late deduction under POLICIES.md.

## HW-008 · 20 points

```python
def preview(rows, extra):
    result = rows.copy()
    result.append(extra)
    return result


def branch_ids(rows, wanted):
    ids = []
    for book, site in rows:
        if site == wanted:
            ids.append(book)
    return ids


def distinct_count(ids):
    return len(set(ids))
```

The original retains three pairs. The preview has four. West yields R3,
R3, R6 in that order and two distinct IDs. An absent branch gives an empty
list and zero. A lone new scan at the chosen branch gives one. A repeated
scan increases the event count without increasing the distinct count.

Award 5 for a fresh outer list preserving all events, 5 for filtering
with correct unpacking and order, 4 for distinct counting, 3 for linking
the helpers and 1 for each of the three checks. Accept an equivalent safe
copy. Check for changes to the original after the function returns.

## Lab · 40 points

```python
def reconcile(rows, branch, expected_ids):
    visits = []
    seen = set()
    repeats = []
    for book, site in rows:
        if site != branch:
            continue
        visits.append(book)
        if book in seen:
            repeats.append(book)
        seen.add(book)
    return {
        "events": len(visits),
        "repeats": repeats,
        "matched": expected_ids & seen,
        "missing": expected_ids - seen,
        "unexpected": seen - expected_ids,
    }


def compare(log, expected, late_scan):
    snapshot = log.copy()
    working = log.copy()
    working.append(late_scan)
    print("Before", reconcile(snapshot, "North", expected))
    print("After", reconcile(working, "North", expected))
```

Before the late scan, North has five events. Repeats are P9 then Q1.
Matched IDs are P9 and P4. Missing are P2 and P5. Q1 is unexpected.
The sixth North scan moves P5 from missing to matched. The South record
never satisfies North's expectation. No other field changes except events.
Do not infer a cause from a duplicate. A repeated scan could be intentional.

Award 4 each for preserving the snapshot, selecting the branch, counting
events and reporting repeats in order. Award 4 per correct set, 4 for
labeled comparisons, 2 per edge case and 2 for a careful handoff.
Empty input leaves every expected ID missing. Three identical scans give
two repeat entries. A late South scan leaves the North report unchanged.

## Quiz · 20 points

1. `['P', 'Q']`. One list has two names. Append mutates it.
2. `['P'] ['Q']`. Assigning the new list to b leaves a unchanged.
3. `[['P', 'R'], ['Q']]`. The outer list was copied. The first nested list was shared, but replacing b's second slot did not replace a's slot.
4. x is a length-four string. y is a length-one tuple because of the comma.
5. ValueError from three values for two names. Accept `book, site, quantity = ("Z1", "North", 2)`.
6. Slot replacement raises TypeError. Append succeeds because the list itself is mutable.
7. `4 2`. The list records four events. The set contains T and S and adding S again has no effect.
8. Intersection B, expected-only A and C, seen-only D. Expected-only identifies missing books.
9. A set discards event order and repetitions. Traverse the original list and append each unseen ID to an output list before marking it seen.
10. Accept the function below. No East rows leave an empty set.

```python
def east_ids(rows):
    result = set()
    for book, site in rows:
        if site == "East":
            result.add(book)
    return result
```

## Recovery

Award 1 for each correct result and 1 for its explanation. Group Q1–3
as copying, Q4–6 as records and Q7–10 as set reasoning. Below 85% on a
skill, explain the missed operation, guide a new trace and retest on a
fresh example with the same rubric.

- Copying. Draw arrows to two bins. Compare replacing a bin with adding a
  book inside one. Retest with a list of reading groups.
- Records. Label the position of each field on a three-item scan. Retest
  with a two-item location record and a singleton.
- Sets. Draw two overlapping groups of expected and observed room IDs.
  Retest using one repeat, one absence and a new unexpected room.
