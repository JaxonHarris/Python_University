---
format: deep
prereq: Lesson 117 (rollback compatibility), Lesson 015 (sets and membership) and Lesson 016 (totals by key).
recall-answer: The previous reader handled the receipt with the **extra `version` field** and printed `('R1', 'reserved')`, because it simply ignores keys it never looks up. The receipt that **renamed `result` to `outcome`** raised `KeyError`, so the loop printed `missing result`.
recall-check: ["version|extra|R1|first", "result|outcome|renam|missing|KeyError"]
---
**What you'll be able to do after this lesson**

- Tell a data inventory apart from a flow map, and name what each one records.
- Identify the immediate source of a copy, even when the data began somewhere earlier.
- Loop over `dict.items()` with keys that are `(source, destination)` tuples.
- Find every transfer that carries a chosen field, using field names only.
- Explain why an empty search result cannot prove that a field never leaves.

**Recall · 2 minutes** In Lesson 117, the simplified previous reader looked up `key` and `result` in two sample receipts. Which receipt could it still read, and what did the loop print for the other one?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: where did the token go?

Earlier in the course, a request token helped Meridian reconstruct an incident: every record of one request carried the same token, so the desk could line them up. The library now wants a daily report of branch demand. Would you expect the same token to appear in that report? Write down your guess before you read on.

Meridian is reviewing copies of its desk records before it considers an offline assistant. Today you'll trace one field through several copies, record which transfers carry it, and identify which transfers need an owner's review.

## 1 · Name the source and each destination

A **data inventory** describes what is held, where it is held, for what purpose and under whose responsibility. A **flow map** adds the movement between those locations. The two answer different questions: the inventory says "the snapshot holds tokens and the reporting lead owns it", while the flow map says "tokens reach the snapshot from the trace".

A desk can send the same observation to a receipt store, a diagnostic log and a reporting job. Each destination can create another copy. A report created from a log has a different **immediate source** from the log itself: the report's immediate source is the log, and the desk is an earlier source in the chain.

Draw an arrow for each transfer. Label it with the fields that actually cross the boundary, not the fields you hope cross it. For derived data, record the transformation. Turning an exact time into a day removes detail from the report, but the original timestamp is still in the source.

**Predict.**

```quiz
The desk writes to a diagnostic log, and a nightly job builds a report from that log. What is the report's immediate source?
- The desk, because the data began there
- The nightly job, because it has no data of its own
* The log: the desk is an earlier source in the chain
```

```quiz
The report turns each exact timestamp into a day. What happens to the exact timestamps in the log?
* Nothing
- They are reduced to days in the log as well
- They are deleted once the report is built
? They stay in the log, so the log still needs its own entry.
```

## 2 · Find the unexpected copy

In Python, a natural way to record a flow map is a dictionary. Each key is an ordered `(source, destination)` tuple, and each value is the set of field names sent on that arrow. Tuples work as keys because they are hashable; a list would not be allowed. The order inside the key matters: `("desk", "trace")` and `("trace", "desk")` are different arrows.

`flows.items()` gives one `(key, value)` pair per arrow, in the order the keys were inserted. Because each key is itself a pair, the loop header can unpack both levels at once: `for (source, target), fields in flows.items():`.

Predict which transfers carry a token, and in what order they print.

```python
flows = {
    ("desk", "trace"): {"token", "branch", "status"},
    ("trace", "report"): {"branch", "status"},
    ("trace", "snapshot"): {"token", "branch", "status"},
}
for (source, target), fields in flows.items():
    if "token" in fields:
        print(source, target)
```

The loop prints `desk trace`, then `trace snapshot`. The token moves from desk to trace and from trace to snapshot. Inspecting only the report would miss both. The loop reads field names without exposing individual values: no actual token appears anywhere in the code.

The map is evidence about **documented** transfers. An undocumented export, such as a manual copy someone made last month, could make it incomplete.

**Predict.**

```quiz
On the first pass of the loop, what are `source`, `target` and `fields`?
- `("desk", "trace")`, the set of fields, and nothing for `fields`
* `"desk"`, `"trace"` and the set `{"token", "branch", "status"}`
- `"desk"`, `"trace"` and the string `"token"`
```

```quiz
The report is checked and contains no token. What does that tell you about the snapshot?
- The snapshot is clean too, because both come from the trace
- The snapshot must be deleted, because the report already covers it
* Nothing: the snapshot is a separate copy with its own arrow, owner and retention
```

## 3 · Interview the owner

Add a snapshot owner and a reason for making the snapshot. Ask whether restoring the full trace is necessary, or whether summary counts would serve. A snapshot of an existing trace is still another copy: someone can open it, keep it longer than the trace, or restore it somewhere new, so it needs its own inventory entry.

Mark an unanswered question as **unresolved** instead of guessing. Describe one check against the export configuration that could verify what the arrow carries, such as reading the list of columns the snapshot job selects.

**Predict.**

```quiz
The snapshot owner hasn't answered why the full trace is needed. What should the inventory say?
* Unresolved, with the question and the owner to ask
- Approved, because the snapshot already exists
- Nothing, until the owner replies
```

## 4 · Worked example: everything that arrives

This loop builds a second dictionary from the flow map: for each destination, the union of every field that arrives on any arrow. `setdefault(target, set())` returns the set already stored for `target`, or stores and returns a new empty set the first time. Sets of strings print in an order that can change from one run to the next, so the example sorts them before printing. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: union of fields arriving at each destination
flows = {
    ("desk", "trace"): {"token", "branch", "status"},
    ("desk", "receipts"): {"token", "status"},
    ("trace", "report"): {"branch", "status"},
    ("trace", "snapshot"): {"token", "branch", "status"},
}

arriving = {}
for (source, target), fields in flows.items():
    arriving.setdefault(target, set()).update(fields)

for target, fields in sorted(arriving.items()):
    print(target, sorted(fields))
print(sorted(t for (s, t), f in flows.items() if "token" in f))
```

```output
receipts ['status', 'token']
report ['branch', 'status']
snapshot ['branch', 'status', 'token']
trace ['branch', 'status', 'token']
['receipts', 'snapshot', 'trace']
```

`sorted(arriving.items())` sorts the pairs by destination name, so the lines appear alphabetically, not in insertion order. Three destinations receive a token: the receipt store, the snapshot and the trace. The last line is a single list of those destination names, sorted. The receipt store would have been easy to miss if you had followed only the chain from the trace.

Now add a second arrow into the report, `("receipts", "report"): {"token"}`, and predict which lines change before you run it.

## 5 · Flow maps on one card

**Predict.**

```quiz
A search of the flow map finds no arrow into `"archive"`. What can you conclude?
- No data ever enters the archive
* Only that no documented transfer reaches it
- The archive is out of scope and needs no owner
? An undocumented export could still exist.
```

| Code or term | What it gives you |
|---|---|
| data inventory | what is held, where, for what purpose and who is responsible |
| flow map | the arrows between copies and the fields each arrow carries |
| `flows[("desk", "trace")]` | the set of field names on one arrow |
| `for (source, target), fields in flows.items():` | each arrow, unpacked into its ends and its fields |
| `arriving.setdefault(t, set()).update(f)` | adds an arrow's fields to everything that reaches `t` |
| `sorted(some_set)` | a list in a stable order, safe to print or compare |

The rule for the day: **follow the field, not the system. Every copy gets its own arrow, owner and purpose, and an empty search only describes the documented map.**

**Independent practice** Write a function that accepts the transfer mapping and a destination and returns a sorted list of its immediate sources. Add a second source feeding the report and check that both appear once. Test a destination with no documented source. Explain why an empty list alone cannot prove that no data enters that destination.

## 6 · Exit ticket

In two or three sentences: **Name a field, a source, two destinations and the owner you would ask about each transfer. State one distinction between a field inventory and a flow map.** Save your answer to `submissions/lesson_118_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [`dict.items()`](https://docs.python.org/3.12/library/stdtypes.html#dict.items) in the built-in types. Then read the dictionary view objects section just below it, including what iteration order a view guarantees. Pairs with Sections 2 and 4.

**Coming up:** HW-043, a copy inventory, is due **{date:homework-HW-043}, 11:59 p.m. CT**; its `destinations` function builds on today's loop. On {date:class-L119}, continue with [Lesson 119: match fields to purposes](class_119.html).

Python 3.12 · Dictionary items | https://docs.python.org/3.12/library/stdtypes.html#dict.items
