---
format: deep
prereq: Lesson 093 (limiting the public response), Lesson 091 (separating decisions from delivery) and Lesson 092 (injecting a branch reader).
recall-answer: The reply had exactly the keys **`branch`** and **`state`**, because `sign` built a new dictionary from approved fields and ignored `internal`. After `reply["state"] = "pending"`, `raw["open"]` still printed **`True`**: changing the new dictionary left the source record unchanged.
recall-check: ["branch", "state", "true|unchanged|still|not change|didn.?t change|same|untouched"]
---
**What you'll be able to do after this lesson**

- Write a versioned data contract: field names, allowed values, units and failure behaviour.
- Route each record by an explicit `version` tag, never by guessing from which fields are present.
- Reject a missing, Boolean, string or unknown tag with a clear error.
- Tell a **presence** check apart from a **value** check, and say why truthiness is wrong for counts.
- Explain why silently defaulting a missing tag to version 1 hides a producer error.

**Recall · 2 minutes** In Lesson 093, `sign("Bay", raw)` ran after the supplier added an `internal` field. Which keys did the reply have? After `reply["state"] = "pending"`, what did `raw["open"]` print?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: one branch, two readers

Recall the Pack 31 sign: with a free count of zero, it shows **full**. Now Meridian adds a new reader that sends two fields, `capacity` and `held`, instead of `free`. Feed that record to the old sign code, and `row["free"]` raises `KeyError`; feed it to code that tests `row.get("free")`, and the missing count comes back as `None`, which is falsy just like zero, so a branch with free desks shows *full*.

Today you'll route each record to the parser it was written for, and reject a record whose version you don't support, without guessing a count.

## 1 · Write down the agreement

A **contract** describes field names, allowed values, units and failure behaviour. Here are the two versions:

| Version | Fields | Meaning |
|---|---|---|
| 1 | `free` | free desks, directly |
| 2 | `capacity`, `held` | total desks and desks held, at the same instant |

A held desk consumes exactly one place. Both versions describe the same branch, and both exclude desks under repair from capacity.

The old reader supplies **untagged** rows. Have its trusted **adapter** attach `"version": 1` at the boundary, where you know for certain which reader produced the row. Inside the new, tagged stream, every row needs an explicit version, and a missing tag is an **error**.

Why not guess the format from the fields? During a transition, a producer may send **both** `free` and `capacity`. "It has `free`, so it's version 1" is then ambiguous, and might pick a stale `free` value. The tag is the only field whose job is to say which parser applies.

The same reasoning rules out a **default**. `row.get("version", 1)` on a version 2 row that lost its tag quietly sends it to the version 1 parser. If that row still carries an old `free` field, the parser reads it without complaint and the sign shows a wrong count. The producer's bug becomes invisible.

**Predict.**

```quiz
A producer sends both `free` and `capacity` in one record. Which field should select the parser?
- `free`, because version 1 is the older, trusted format
- `capacity`, because it's the newer field
* `version`, the explicit, validated tag
```

```quiz
A tagged stream loses `version` on one record. Why avoid `row.get("version", 1)`?
* It could send an incomplete version 2 row through the version 1 parser and hide the producer's error
- `get` raises `KeyError` when the key is missing
- Version 1 rows never need a tag, so there's no risk
```

## 2 · Separate routing and validation

Predict the required fields for each example. Does this helper prove that a count is valid?

```python
def required(row):
    version = row.get("version")
    if type(version) is not int:
        raise ValueError("missing or invalid tag")
    if version == 1:
        return ("free",)
    if version == 2:
        return ("capacity", "held")
    raise ValueError("unsupported version")

rows = [{"version": 1, "free": 0},
        {"version": 2, "capacity": 4}]
for row in rows:
    print([key for key in required(row) if key not in row])
```

It prints `[]` and then `['held']`. The first row is version 1 and has `free`, so nothing is missing. The second is version 2 with `capacity` but no `held`.

Notice what `required` does **not** do. It **routes**: it chooses which fields to require. The list comprehension checks **presence** only: is the key in the dictionary? A row like `{"version": 1, "free": None}` passes, because the key is present even though its value isn't a count. Checking **values** is a separate step.

Don't fix that by testing truthiness. `if row.get("free"):` treats `0` exactly like a missing field, because both `0` and `None` are falsy. But zero free desks is a valid, important fact: it means *full*.

**Predict.**

```quiz
What does the list comprehension print for `{"version": 1, "free": None}`?
- `['free']`, because `None` means missing
* `[]`: `free` is present, whatever its value
- It raises `ValueError`
```

```quiz
Why is `if row.get("free"):` insufficient for a required count?
- `get` raises `KeyError` for a missing field
* Zero and absence both fail a truth test, so a full branch looks like a missing count
- It accepts `0` but rejects `None`
```

## 3 · Trace the failure path

Trace three bad tags through `required`, and find the first line that fails for each:

- `True`: `type(True)` is `bool`, not `int`, so the first `if` raises `missing or invalid tag`. Without that exact check, `True == 1` is true in Python, and the row would be routed to version 1.
- `"2"`: a string, so the first `if` raises the same error.
- `3`: an `int`, so it passes the type check, matches neither 1 nor 2, and reaches `unsupported version`.

If a rejected record reaches the sign, show **unknown** through the existing public contract from Pack 31. Don't invent a count. Keep the reason for rejection available as a small internal category, such as `"missing or invalid tag"`, and avoid copying raw rows into diagnostics, just as in Lesson 093.

**Predict.**

```quiz
What does `required({"version": 3, "free": 1})` do?
- Returns `("free",)`, because the row has `free`
- Raises `missing or invalid tag`
* Raises `unsupported version`
```

```quiz
A record is rejected for a missing tag. What should the public sign show?
- `full`, the safest guess
* `unknown`, using the existing public contract
- The raw row, so staff can see the problem
```

## 4 · Worked example: presence checks and value checks

`complete` reuses `required` and returns `True` only when every required field is present; it lets `required`'s errors propagate. `valid_counts` adds a value check: each required field must be an exact nonnegative integer. `tag_old` is the old reader's adapter. Predict all eight lines, then press **Show example output**.

```runbox
# Worked example: presence checks, value checks and the tag rules
def required(row):
    version = row.get("version")
    if type(version) is not int:
        raise ValueError("missing or invalid tag")
    if version == 1:
        return ("free",)
    if version == 2:
        return ("capacity", "held")
    raise ValueError("unsupported version")

def complete(row):
    return all(key in row for key in required(row))

def valid_counts(row):
    return all(type(row.get(key)) is int and row[key] >= 0
               for key in required(row))

def tag_old(row):
    # Trusted adapter at the boundary of the old, untagged reader
    return {**row, "version": 1}

cases = [("extra", {"version": 1, "free": 2, "note": "x"}),
         ("absent", {"version": 2, "capacity": 4}),
         ("zero", {"version": 1, "free": 0}),
         ("None", {"version": 1, "free": None})]
for name, row in cases:
    print(name, complete(row), valid_counts(row))

for row in [{"version": True, "free": 1}, {"version": "2"}, {"version": 3}]:
    try:
        complete(row)
    except ValueError as error:
        print(repr(row["version"]), "->", error)

print(tag_old({"free": 2}), complete(tag_old({"free": 2})))
```

```output
extra True True
absent False False
zero True True
None True False
True -> missing or invalid tag
'2' -> missing or invalid tag
3 -> unsupported version
{'free': 2, 'version': 1} True
```

An extra field doesn't matter: both checks pass. An absent field fails both. Zero passes both, as it must. The interesting line is `None`: `complete` says `True` because the key is present, and only `valid_counts` says `False`. That's the result that changes when you add a value check.

The three bad tags fail where Section 3 predicted, and `complete` doesn't catch the errors: an invalid tag is a different problem from a missing count, so it propagates to the caller. Finally, the adapter tags an old row at the boundary, and the tagged row passes.

Now add `("negative", {"version": 2, "capacity": 4, "held": -1})` to `cases` and predict its line.

## 5 · Versions on one card

**Predict.**

```quiz
Which rule fits the old, untagged reader?
- Default every missing tag to 1, everywhere in the stream
- Guess the version from whichever fields are present
* Its trusted adapter attaches `version: 1` at the boundary
```

| Code or idea | What it does |
|---|---|
| `type(version) is not int` | rejects a missing tag, `True` and `"2"` |
| `if version == 1` / `== 2` | routes to the right required fields |
| `raise ValueError("unsupported version")` | refuses to guess about version 3 |
| `key not in row` | checks presence, not value |
| `type(row.get(key)) is int and row[key] >= 0` | checks the value too |
| `{**row, "version": 1}` | the old reader's adapter tags rows at the boundary |

The rule for the day: **route by an explicit, validated version tag; check presence and value as separate steps; and never default a missing tag inside a tagged stream.**

**Independent practice** Write a function `parse(row)` that calls `required`, checks each required value with the exact nonnegative integer test, and returns the free count: `row["free"]` for version 1 and `row["capacity"] - row["held"]` for version 2. Raise `ValueError` for any failure, including `held > capacity`. Test it with an extra field, an absent field, zero, `None` and a Boolean tag.

## 6 · Exit ticket

In two or three sentences: **State one rule for an old untagged source and one for a missing tag inside the new stream. Explain how silently defaulting to version 1 could hide a producer error.** Save your answer to `submissions/lesson_094_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Dictionary get](https://docs.python.org/3.12/library/stdtypes.html#dict.get) in the standard types reference. Note what `get` returns when the key is missing and no default is given, and compare it with `d[key]` and `key in d`. Pairs with Sections 1 and 2.

**Coming up:** HW-035, versioned shelf counts, is due **{date:homework-HW-035}, 11:59 p.m. CT**; its `slots` function routes by an exact integer `version`, as today. On {date:class-L095}, continue with [Lesson 095: normalize equivalent records](class_095.html).

Python 3.12 · Dictionary get | https://docs.python.org/3.12/library/stdtypes.html#dict.get
