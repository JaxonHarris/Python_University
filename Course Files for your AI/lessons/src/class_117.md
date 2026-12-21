---
format: deep
prereq: Lesson 116 (comparing a candidate with a control), Lesson 109 (identifying a repeated command) and Lesson 111 (recovering after a lost reply).
recall-answer: Agreement only shows the two readers behave the **same**; they can share a defect, as both did at B. You also need **independent expected** results, calculated separately, to show the replies are correct.
recall-check: ["expect|independent|known|correct answer|separate", "defect|wrong|both|share|same"]
---
**What you'll be able to do after this lesson**

- Explain what a rollback changes and what it leaves in place.
- Replay old and new receipts through the previous reader before a trial begins.
- Tell an ignored extra field apart from a renamed field that breaks the reader.
- Fill in a writer-and-reader compatibility grid, in both directions.
- Treat an unreadable receipt as uncertainty, and keep it as evidence.

**Recall · 2 minutes** In Lesson 116, the control and the candidate agreed on every ID. Why was that not enough to call the candidate correct, and what extra evidence revealed the problem?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: restoring the previous reader

A candidate stores new receipts while it is active. The lead restores the previous reader. Recall from Lesson 109 how a repeated key protects a reservation: the stored receipt for that key lets a replayed command return the original result instead of reserving again. What happens if the restored reader cannot recognize a receipt the candidate wrote?

Today you will check rollback compatibility without deleting completed work, as a rehearsal before any trial begins.

## 1 · Preserve the meaning of old and new records

A software **rollback** changes which code handles future work. Data already committed can remain: the receipts the candidate saved are still in storage after the old code is back. So the previous reader needs to recover the original command identity and result from **any** receipt it might encounter, old or new.

Treat an unreadable receipt as **uncertainty**. Treating it as an absent key risks repeating a write: the reader would decide the command never ran, and reserve a second time.

One strategy is to introduce readers that understand both formats before changing writers. Keep writing a compatible shape while the previous reader remains a fallback. Retire older fields only after the required recovery path has been reviewed.

**Predict.**

```quiz
After a rollback, which receipts must the previous reader be able to read?
- Only receipts in the old format, because rollback removes the new ones
- None: rollback starts with an empty store
* Every receipt it might meet, including those the candidate wrote while it was active
```

```quiz
The restored reader cannot read the receipt for key R2. What is the safe treatment?
* Uncertainty: stop and investigate instead of running the command again
- Treat R2 as never seen, and reserve again
- Delete the receipt, so R2 looks new
```

## 2 · Replay two candidate receipts

This simplified previous reader expects a JSON object with a key and result. Which change can it tolerate? Assume valid JSON objects for this example.

```python
import json

def previous(text):
    receipt = json.loads(text)
    return receipt["key"], receipt["result"]

samples = ['{"key":"R1","result":"reserved","version":2}',
           '{"key":"R2","outcome":"unavailable"}']
for sample in samples:
    try:
        print(previous(sample))
    except KeyError as error:
        print("missing", error.args[0])
```

The first sample prints `('R1', 'reserved')`: `json.loads` turns the text into a dictionary, and the extra `version` field is ignored by this reader because nothing looks it up. The second prints `missing result`: a renamed result field breaks the lookup, and `error.args[0]` holds the key that was missing.

A stricter reader could reject extra fields too, so test the actual fallback contract rather than assuming it. And a successful parse by itself cannot show that a result still means the same thing.

**Predict.**

```quiz
What does the loop print for the first sample?
- `missing version`
* `('R1', 'reserved')`
- `('R1', 'reserved', 2)`
```

```quiz
Why does the second sample fail?
- `json.loads` cannot parse a value named `"unavailable"`
- The second sample has no `version` field
* The reader looks up `"result"`, but the candidate renamed it to `"outcome"`
```

## 3 · Check both directions

Draw a grid with the old and new writers down the side and the old and new readers across the top. Two cells matter most:

- **New writer, previous reader** is fallback after a new write: the rollback case.
- **Old writer, new reader** is the new reader opening an older receipt: the normal upgrade case.

Supply one example for each, including an `unavailable` outcome. That outcome should remain unavailable after restocking: the receipt records what happened to that command, so a replay returns `unavailable` even if a copy has since been returned to the shelf.

**Predict.**

```quiz
Which writer and reader combination checks fallback after a new receipt was saved?
* New writer, previous reader
- Old writer, new reader
- Old writer, previous reader
```

```quiz
The previous reader parses a receipt and returns `("R4", "reserved")`, but the command's real outcome was `unavailable`. Is the receipt compatible?
- Yes: it parsed without an error
* No: the meaning of the result must survive, not just the syntax
- Yes, if the key matches
```

## 4 · Worked example: fill in the grid

The candidate reader understands both formats: it uses `outcome` when it is present, and falls back to `result`. The loop replays one old and one new receipt through both readers. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: old and new receipts through both readers
import json

def previous(text):
    receipt = json.loads(text)
    return receipt["key"], receipt["result"]

def candidate(text):
    receipt = json.loads(text)
    if "outcome" in receipt:
        return receipt["key"], receipt["outcome"]
    return receipt["key"], receipt["result"]

writers = {"old": '{"key":"R3","result":"unavailable"}',
           "new": '{"key":"R3","outcome":"unavailable","version":2}'}
readers = {"previous": previous, "candidate": candidate}
for writer, text in writers.items():
    for name, read in readers.items():
        try:
            got = read(text)
        except KeyError as error:
            got = "missing " + error.args[0]
        print(f"{writer} writer, {name} reader: {got}")
```

```output
old writer, previous reader: ('R3', 'unavailable')
old writer, candidate reader: ('R3', 'unavailable')
new writer, previous reader: missing result
new writer, candidate reader: ('R3', 'unavailable')
```

Three cells work. The broken one is exactly the rollback cell: a receipt written by the new writer cannot be read by the previous reader. A reader that understands both formats is not enough on its own; the **writer** must keep a shape the fallback can read. That rehearsal failure means stop before the trial begins, not delete the receipt.

Now change the new writer to store both fields, `"result":"unavailable"` and `"outcome":"unavailable"`, and predict all four lines.

## 5 · Rollback compatibility on one card

**Predict.**

```quiz
A stored receipt's text is `[]`. Which exception does `previous` raise?
- `KeyError`, because `"key"` is missing
- `json.JSONDecodeError`, because `[]` is not valid JSON
* `TypeError`: `json.loads` returns a list, and a list can't be indexed by `"key"`
```

| Situation | What the previous reader does | Decision |
|---|---|---|
| extra field, such as `version` | ignores it | compatible, if the result still means the same |
| renamed field, `result` to `outcome` | `KeyError` | stop: fallback is broken |
| valid but changed result | returns the wrong pair | stop: meaning was lost |
| malformed text | `json.JSONDecodeError` | stop, and keep the receipt as evidence |
| receipt it cannot read | none | uncertainty, never "absent" |

The rule for the day: **rollback reverts code, not data. Before a trial, replay every receipt shape through the fallback reader, and compare the pair it returns with an independent expectation.**

**Independent practice** Write a function that takes a receipt's text and an independently expected `(key, result)` pair and returns whether the previous reader recovers that exact pair. Return `False` for a missing field or malformed JSON, catching only the exceptions you expect. Test the added field, the renamed result and a valid but changed result. Then write two sentences to the release lead explaining why deleting the incompatible rows would destroy evidence.

## 6 · Exit ticket

In two or three sentences: **State what must remain true for a receipt after rollback. Give one safe next step when the rehearsal fails before the trial begins.** Save your answer to `submissions/lesson_117_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [`json.loads`](https://docs.python.org/3.12/library/json.html#json.loads) in the `json` documentation. Find which Python type a JSON object becomes, and which exception is raised when the text isn't valid JSON. Pairs with Sections 2 and 5.

**Coming up:** HW-042, the timeout rehearsal, is due **{date:homework-HW-042}, 11:59 p.m. CT**. The Pack 39 lab, a Meridian release review, and the Pack 39 quiz are on **{date:lab-Week-39}**. Pack 40 starts on {date:class-L118} with [Lesson 118: follow a field through copies](../week_40/class_118.html).

Python 3.12 · JSON decoding | https://docs.python.org/3.12/library/json.html#json.loads
