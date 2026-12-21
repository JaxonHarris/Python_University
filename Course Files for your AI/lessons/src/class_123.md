---
format: deep
prereq: Lesson 122 (calculating the review date), Lesson 118 (following a field through copies) and Lesson 121 (projecting a minimal report).
recall-answer: `date(2028, 2, 27) + timedelta(days=2)` is **February 29, 2028**, because 2028 is a leap year. The inclusive check **`today >= due`** is the first to print `True` on February 29 itself; a strict `today > due` would not be true until March 1, deferring the review by a day.
recall-check: ["29", ">=|greater than or equal|inclusive|on or after|equal"]
---
**What you'll be able to do after this lesson**

- Bound a claim to what a simulated inventory showed at one observation time.
- Distinguish a location that was checked and empty from one that was never checked.
- Count target matches per location with set intersection.
- Find expected locations with no observation, and observed locations nobody expected, with set difference.
- Explain why a restored snapshot needs a fresh check.

**Recall · 2 minutes** In Lesson 122, a record was created on `date(2028, 2, 27)` with a two-day period. What is the due date, and which comparison, `>` or `>=`, first returns `True` on that date?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: an empty primary store

The primary store no longer lists a reviewed record. A reporting cache and a snapshot also received copies. Recall from Lesson 118 how the flow map identifies those destinations: every arrow out of the source is a place a copy might still live.

Today you'll distinguish three outcomes for each location: **confirmed matches**, **checked with no match**, and **no evidence at all**.

## 1 · Bound the claim

Suppose an owner has separately approved a set of synthetic IDs for removal, and another team reports that removal is complete. We will inspect a **simulated inventory** of what each copy currently lists. This check changes nothing. It can establish only whether the supplied inventory still lists an ID at a given observation time. It does not show physical erasure, and it says nothing about a copy the inventory never mentions.

The observations arrive as a dictionary that maps each location name to the set of IDs it listed:

- An **empty set** for a location means it was checked and no IDs were listed.
- An **absent key** means we lack that check entirely.

Defaulting both to an empty set, for example with `observed.get(name, set())`, loses the most important distinction: an unchecked location would look exactly like a clean one. Record the expected scope, the set of locations that must be checked, **before** reading the results, so the results cannot quietly redefine what "complete" means.

**Predict.**

```quiz
The observation map has no key for `"cache"`. Can the cache's match count be reported as zero?
* No: there is no observation for the cache, so ask for evidence
- Yes: a missing key means no IDs were found
- Yes, if the primary store reported zero
```

```quiz
`observed["primary"]` is `set()`. What does that establish?
- The primary was never checked
* The primary was checked and listed none of the IDs at that observation time
- The records were physically erased from the primary
```

## 2 · Compare the sets

Predict the reported count for each copy, and identify which location needs a fresh observation.

```python
scope = {"primary", "cache", "snapshot"}
targets = {"R1", "R2"}
observed = {"primary": set(), "cache": {"R2", "R8"}}
for name in sorted(scope):
    if name not in observed:
        print(name, "unchecked")
    else:
        print(name, len(targets.intersection(observed[name])))
```

The output is `cache 1`, `primary 0`, `snapshot unchecked`. `sorted(scope)` gives the names in alphabetical order, so the printout is stable even though sets have no fixed order. The cache still lists one target, `R2`; its `R8` is not a target, so the intersection ignores it. The primary lists none. The snapshot is unchecked.

A single overall pass or fail would hide the need for two **different** follow-ups: the cache needs its match routed to the owner, and the snapshot needs a check at all. Report counts by location to the owner, without copying record details into a briefing.

**Predict.**

```quiz
What does `len(targets.intersection({"R2", "R8"}))` give, with `targets = {"R1", "R2"}`?
- `2`
- `3`
* `1`
```

```quiz
`targets & ["R2"]` raises `TypeError`, but `targets.intersection(["R2"])` works. Why?
* The `&` operator needs both operands to be sets
- Lists cannot hold strings that are also in a set
- `intersection` converts `targets` into a list first
? The method accepts any iterable.
```

## 3 · Rehearse a restoration

Imagine the snapshot is later restored into a reporting cache. Draw a checkpoint **before** the restored cache can be used. At that checkpoint, take the current approved list, compare it with the restored inventory, and route any matches back to the owner.

Yesterday's clean cache check cannot cover this newly restored copy. That observation described the cache's state at an earlier time. The restore replaced it with an older state, which can reintroduce records that had already been handled. Evidence describes the state that was observed, not the location's name.

**Predict.**

```quiz
Yesterday the cache had zero matches. Today a snapshot was restored into it. What should happen next?
- Nothing: the cache was already clean
* Check again: the earlier observation does not cover the restored state
- Delete the snapshot, because it is older
```

```quiz
The observations include a key `"export"` that is not in `scope`. What does `sorted(observed.keys() - scope)` give?
- An empty list, because extra keys are ignored
- A `TypeError`, because dictionary keys cannot be subtracted
* `['export']`: a location nobody expected, which someone should review
```

## 4 · Worked example: account for every expected location

`unchecked` returns the names of expected locations with no observation, and refuses an empty scope, which would otherwise make any check look complete. The script also reports unexpected locations, counts matches only where a check exists, and shows what the defaulting shortcut would claim. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: account for every expected location
def unchecked(scope, observed):
    if not scope:
        raise ValueError("empty scope")
    return sorted(set(scope) - observed.keys())

scope = {"primary", "cache", "snapshot"}
targets = {"R1", "R2"}
observed = {"primary": set(), "cache": {"R2", "R8"}, "export": {"R1"}}

print("unchecked:", unchecked(scope, observed))
print("unexpected:", sorted(observed.keys() - scope))
for name in sorted(scope & observed.keys()):
    print(name, len(targets & observed[name]))
print("defaulted snapshot:", len(targets & observed.get("snapshot", set())))
```

```output
unchecked: ['snapshot']
unexpected: ['export']
cache 1
primary 0
defaulted snapshot: 0
```

`observed.keys()` is a view that supports set operations, so `set(scope) - observed.keys()` finds the missing checks and `observed.keys() - scope` finds the surprises. The `export` entry lists a target, but it is outside the expected scope, so it is not counted with the others; it goes to the inventory's owner as a discrepancy, because the flow map may be missing an arrow. The last line is the trap: the default turned an unchecked snapshot into a confident-looking zero.

Now add `"snapshot": {"R1", "R3"}` to `observed`, and predict all five lines before you run it.

## 5 · Scoped checks on one card

**Predict.**

```quiz
Every location in `scope` has an observation, and every count is zero. What has been established?
* At those observation times, the supplied inventory listed no target in any expected location
- Every copy of the records has been physically erased
- No undocumented export of the records exists
```

| Situation | Code | What to report |
|---|---|---|
| checked, matches | `len(targets & observed[name]) > 0` | the count, routed to the owner |
| checked, no match | `observed[name] == set()` | zero, at that observation time |
| never checked | `name not in observed` | unchecked; request evidence |
| unexpected location | `observed.keys() - scope` | a discrepancy for the inventory owner |
| restored copy | a new state | a fresh check before use |

The rule for the day: **fix the scope first, keep "unchecked" separate from "zero", and claim only what the observed inventory showed at that time.**

**Independent practice** Write a function returning the names of expected locations with missing observations. Require a nonempty scope. Test an absent key and a present empty set separately, and show that only the absent key is reported. Add an unexpected location to the observations, and decide in a comment who should review that discrepancy in the inventory. Leave `scope` and `observed` unchanged.

## 6 · Exit ticket

In two or three sentences: **Write one sentence describing exactly what a complete zero-match check establishes. Give one example of something still outside that evidence, such as an undocumented export.** Save your answer to `submissions/lesson_123_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Set intersection](https://docs.python.org/3.12/library/stdtypes.html#frozenset.intersection) in the built-in types documentation. Read the note on why the method versions, such as `intersection()`, accept any iterable while the operators need sets, then find `difference()` nearby. Pairs with Sections 2 and 4.

**Coming up:** HW-044, the staffing projection, is due **{date:homework-HW-044}, 11:59 p.m. CT**. The Pack 41 lab, a Meridian retention review, and the Pack 41 quiz are on **{date:lab-Week-41}**. Pack 42 starts on {date:class-L124} with [Lesson 124: define the routing boundary](../week_42/class_124.html).

Python 3.12 · Set intersection | https://docs.python.org/3.12/library/stdtypes.html#frozenset.intersection
