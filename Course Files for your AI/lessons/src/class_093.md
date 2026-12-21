---
format: deep
prereq: Lesson 092 (injecting a branch reader), Lesson 091 (separating decisions from delivery) and Lesson 035 (repeatable tests).
recall-answer: The second request showed **`unknown`**: the mock **raised** `TimeoutError` on its second call, and `status` caught it. That call was still **recorded**, so `call_args_list` held all three calls, `call("Bay"), call("Hill"), call("Bay")`.
recall-check: ["unknown", "yes|record|still|included|count|three|3|call_args"]
---
**What you'll be able to do after this lesson**

- Work back from a visitor's decision to the smallest public reply that supports it.
- Write a public contract: exact fields, their types, allowed values and failure behaviour.
- Build a reply from approved fields, instead of copying a row and deleting what you don't want.
- Write a test that catches an extra key **and** a bad value, not just a missing key.
- Keep logs and error paths as narrow as the public reply.

**Recall · 2 minutes** In Lesson 092, a mock with `side_effect=[0, TimeoutError(), 2]` served the requests Bay, Hill and Bay. What did the Hill request show, and was that call recorded in `call_args_list`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a new field appears

A supplier adds a staff note to each branch record, such as `"inventory"` or `"staff at lunch"`. Nobody edits the public display. Could that note appear on tomorrow's public feed? Write *yes*, *no* or *it depends*, and say what it depends on.

It depends on **how the reply is built**. If the presenter copies the record and passes it on, the note goes out the moment it arrives. If the presenter builds a new reply from a fixed list of fields, the note can't get out, however much the source grows. Today you'll design that second kind of reply.

## 1 · Work back from the decision

A visitor deciding where to go needs two things: a **branch label** and an **availability signal**. Internal counts and staff remarks serve other people for other purposes, so they stay inside.

Write the **public contract** down:

- `branch`: a string, taken from a trusted branch directory, never from free text in the record.
- `state`: one value from a fixed vocabulary. In today's example that's `"open"` or `"closed"`.
- Exactly these two keys, nothing more.
- Failure behaviour: if the source value is invalid, raise an error so the caller can show a safe fallback.

A field with a safe **name** can still carry an inappropriate **value**: a `state` of `"open, staff at lunch"` has the right key and the wrong content. So a contract constrains values as well as names.

Two separate controls limit exposure. Asking the reader for fewer fields reduces how much data **enters** the service. Building a narrow reply reduces how much **leaves** it. Neither one covers the logs or the error path, so check those separately.

**Predict.**

```quiz
The presenter copies the whole row and then removes `note`. Tomorrow the supplier adds `audit_tag`. What happens?
- Nothing: `audit_tag` isn't a note, so the display ignores it
- The presenter raises `KeyError` on the unknown field
* `audit_tag` is copied into the public reply too
```

```quiz
Which reply breaks the contract even though its keys are exactly `branch` and `state`?
- `{"branch": "Bay", "state": "closed"}`
* `{"branch": "Bay", "state": "open, staff at lunch"}`
- `{"branch": "Hill", "state": "open"}`
```

## 2 · Predict the projection

Here the source supplies a validated Boolean. Predict the public keys after the supplier adds a field. Then decide what happens to the original record when the reply changes.

```python
def sign(label, row):
    flag = row["open"]
    if type(flag) is not bool:
        raise ValueError("invalid flag")
    return {"branch": label, "state": "open" if flag else "closed"}

raw = {"open": True, "note": "inventory"}
raw["internal"] = "shelf check"
reply = sign("Bay", raw)
print(sorted(reply), reply["state"])
reply["state"] = "pending"
print(raw["open"])
```

It prints `['branch', 'state'] open` and then `True`. The `internal` field never reaches the reply, because `sign` builds a **new** dictionary from two chosen values: a trusted label and a word picked by the flag. Whatever else the row holds is ignored. This is a **projection**: select the fields you need, rather than delete the ones you don't.

Changing `reply["state"]` changes only the new dictionary, so `raw["open"]` is still `True`. All the selected values here are immutable strings. Be careful if you ever include a mutable value: a new outer dictionary can still **share** a nested list. If `reply = {"hours": row["hours"]}`, then `reply["hours"].append(20)` changes `row["hours"]` as well, because both dictionaries refer to the same list.

The exact check `type(flag) is not bool` matters too: a source that sends `1` or `"yes"` is rejected, rather than turned into `"open"` by truthiness.

**Predict.**

```quiz
What does `sign("Bay", {"open": 1})` do?
- Returns `{"branch": "Bay", "state": "open"}`, because `1` is truthy
* Raises `ValueError("invalid flag")`: `type(1)` is `int`, not `bool`
- Returns `{"branch": "Bay", "state": "closed"}`
```

```quiz
`row = {"open": True, "hours": [9, 17]}` and `reply = {"hours": row["hours"]}`. After `reply["hours"].append(20)`, what is `row["hours"]`?
- `[9, 17]`: the reply is a new dictionary
- `[9, 17, 20, 20]`
* `[9, 17, 20]`: both dictionaries hold the same list
```

## 3 · Break a weak test

A colleague's test checks that the reply **contains** `branch` and `state`. In a paper copy of `sign`, add a third key, `"note": row["note"]`. The test still passes, because "contains" says nothing about **extra** keys. Comparing the entire dictionary to the expected reply catches it: `{"branch": "Bay", "state": "open", "note": "inventory"}` is not equal to `{"branch": "Bay", "state": "open"}`.

Now make a different mistake: put a staff remark **inside** `state`. A test that checks only the exact set of keys passes, because the keys are still exactly `branch` and `state`. To catch it, check the value too: either compare the whole reply with the expected one, or require `reply["state"] in {"open", "closed"}`.

Then review the whole path from a snapshot to a visitor, for success and for a timeout:

| Path | Sent to the display | Kept for diagnosis | Discarded |
|---|---|---|---|
| success | `branch`, `state` | nothing extra needed | note, internal fields |
| timeout | `branch`, `state: "unknown"` | branch code, error category, time | the raw row |

A manager asks for the **full record** on every error. Offer a smaller diagnostic signal instead: the branch code, the error type and the short reason. Be honest about the cost. That signal can't support an investigation that needs the raw value, such as finding out exactly what malformed text the supplier sent. That case needs a separate, approved process, not a habit of logging every row.

**Predict.**

```quiz
A reply has exactly the keys `branch` and `state`, with a staff note in `state`. Which additional check catches it?
- `set(reply) == {"branch", "state"}`
- `"state" in reply`
* `reply["state"] in {"open", "closed"}`
```

```quiz
The public reply is minimal, but every error logs the raw row. What exposure remains?
* The logs keep staff notes and internal fields that the reply leaves out
- None: visitors never see the logs, so nothing is exposed
- Only the branch label, which is public anyway
```

## 4 · Worked example: copy-and-remove versus build-from-approved

The first two lines compare a presenter that copies the row and removes `note` with today's `sign`, after the supplier adds `audit_tag`. The next four run four checks against a reply with a remark inside `state`. The last line shows a small diagnostic for a bad flag. Predict all seven lines, then press **Show example output**.

```runbox
# Worked example: copy-and-remove versus build-from-approved
STATES = {"open", "closed"}

def copy_minus_note(label, row):
    reply = dict(row)
    reply.pop("note", None)
    reply["branch"] = label
    return reply

def sign(label, row):
    flag = row["open"]
    if type(flag) is not bool:
        raise ValueError("invalid flag")
    return {"branch": label, "state": "open" if flag else "closed"}

raw = {"open": True, "note": "inventory", "audit_tag": "K-17"}
print(sorted(copy_minus_note("Bay", raw)))
print(sorted(sign("Bay", raw)))

bad = {"branch": "Bay", "state": "open, staff at lunch"}
print("branch" in bad and "state" in bad)           # required keys present
print(set(bad) == {"branch", "state"})              # exact key set
print(bad["state"] in STATES)                       # approved vocabulary
print(bad == {"branch": "Bay", "state": "open"})    # whole expected reply

def diagnose(code, error):
    # A small internal signal: no raw row, no staff note
    return {"branch": code, "error": type(error).__name__, "reason": str(error)}

try:
    sign("Hill", {"open": "yes", "note": "staff only"})
except ValueError as error:
    print(diagnose("Hill", error))
```

```output
['audit_tag', 'branch', 'open']
['branch', 'state']
True
True
False
False
{'branch': 'Hill', 'error': 'ValueError', 'reason': 'invalid flag'}
```

The copy-and-remove presenter leaks `audit_tag` and even the internal `open` flag: removing known fields can't protect you from fields that don't exist yet. `sign` sends exactly `branch` and `state`, whatever arrives.

Against the bad reply, the "required keys present" test and the exact-key-set test both print `True`, so they would pass. Only the vocabulary check and the whole-reply comparison print `False` and catch the staff remark.

The diagnostic carries the branch code, the error type and the reason, and nothing from the row: the staff note `"staff only"` is not in it.

Now add `"note": row["note"]` to the dictionary that `sign` returns, and predict which of the first two lines changes.

## 5 · Public replies on one card

**Predict.**

```quiz
Which test catches both an extra key and a bad value in the reply?
- `assertIn("state", reply)`
- `assertEqual(set(reply), {"branch", "state"})`
* `assertEqual(reply, {"branch": "Bay", "state": "open"})`
```

| Code or idea | What it does |
|---|---|
| `{"branch": label, "state": word}` | builds a reply from approved fields only |
| `dict(row)` then `pop("note")` | copies everything else, including future fields |
| `set(reply) == {...}` | checks key names, not values |
| `reply["state"] in STATES` | checks the value against a fixed vocabulary |
| `reply == expected` | checks keys and values together |
| a small diagnostic | branch code and error category, not the raw row |

The rule for the day: **build the public reply from an approved list of fields and values, test it whole, and keep the logs as narrow as the reply.**

**Independent practice** Write a `unittest` test class for `sign` with three tests: a source row with an unexpected field (the reply must equal the expected dictionary exactly), a flag of the wrong type such as `"yes"` (use `assertRaises(ValueError)`), and a closed branch. Then add a function `diagnose(code, error)` like the worked example's, and a test that its result contains no value from the source row.

## 6 · Exit ticket

In two or three sentences: **Write one test for an unexpected source field and one for a value of the wrong type. Say which risk remains even if both tests pass.** Save your answer to `submissions/lesson_093_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Dictionary operations](https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict) in the standard types reference. Find `dict(other)`, `pop(key, default)`, `key in d` and the sentence on when two dictionaries compare equal. Pairs with Sections 2 and 3.

**Coming up:** HW-034, the room display policy, is due **{date:homework-HW-034}, 11:59 p.m. CT**. The Pack 31 lab, a branch availability service, is on **{date:lab-Week-31}**, followed by the Pack 31 quiz on **{date:quiz-Week-31}**. Pack 32 starts on {date:class-L094} with [Lesson 094: recognize a feed version](../week_32/class_094.html).

Python 3.12 · Dictionary operations | https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict
