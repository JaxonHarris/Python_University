---
format: deep
prereq: Lesson 106 (choosing when to retry), Lesson 108 (probing after a pause) and dictionary lookups with `in`.
recall-answer: The arrival at tick 9 is early and gets **skip**. The first arrival at tick 10 reserves the **probe** and moves the breaker to half-open. The second arrival at tick 10 sees the updated **half-open** state and also gets skip, so only one trial call starts.
recall-check: ["probe", "skip|half"]
---
**What you'll be able to do after this lesson**

- Define an idempotent command and explain why a repeated write is riskier than a repeated read.
- Decide when two messages should share an operation key and when they need different keys.
- Classify an incoming request as new, replayed or conflicting with one dictionary lookup.
- Keep a stored refusal stable even after the stock changes.
- Explain why comparing message bodies alone cannot tell a retry from a new request.

**Recall · 2 minutes** In Lesson 108, a breaker is open until tick 10. Arrivals come at ticks 9, 10 and 10, and none of them has reported an outcome yet. What decision does each arrival get, and why is the second arrival at tick 10 not allowed through?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a reply goes missing

A worker reserves a book for a visitor at the desk. The reply disappears before the desk receives it. The desk can't tell whether the reservation happened, so it sends the request again.

In the last pack, a second branch lookup was acceptable because a lookup only reads: repeating it changes nothing in the catalog. A reservation is a **write**. It takes one copy out of stock. If the worker blindly repeated it, one visitor could hold two copies, and the next visitor could find the shelf empty for no reason.

Meridian Library is moving from read-only lookups to synthetic reservation commands. Today you'll classify each incoming command as **new**, **replayed** or **conflicting**, and decide what the worker should do with each.

## 1 · Identify the intention

An operation is **idempotent** when repeating it has the same intended effect as applying it once. For a reservation, a second delivery of the same command should consume no additional stock. Meridian also wants the original result back on each replay, so the desk sees the same answer it would have seen the first time.

To recognize a repeat, the worker needs something that names the **intended action**, not just its details. Give each intended action a new **operation key** before the first send, and reuse that key on every retry of that action.

Two mistakes break this rule in opposite directions:

- Two independent requests can have identical details. Two visitors might both ask for Iris at the same branch. Generating a key from the book code alone would merge them, and the second visitor would silently receive the first visitor's result.
- Generating a new key on every attempt would let duplicates through, because each retry would look like brand-new work.

The worker stores the operation key, the fields that define the action and the result. In this small model the book code is the only such field. A match on the key with a different book is a **conflict**: the key already names another action. Reject it without changing the first record.

**Predict.**

```quiz
A desk loses the reply to its request for Iris and sends the request again. Which key should the retry carry?
* The same key as the first attempt, so the worker can recognize the repeat
- A fresh key, because it is a new attempt
- A key built from the book code, so every Iris request matches
```

```quiz
Two visitors deliberately reserve Iris at the same branch, one minute apart. Should their requests share a key?
* No: they are two intended actions, even though the details match
- Yes: identical details mean an identical command
- Only if the first request succeeded
```

## 2 · Trace a receipt lookup

This example only classifies incoming requests. It never touches stock. Predict all three printed lines, and whether the `receipts` dictionary changes.

```python
receipts = {"R1": ("Iris", "reserved")}

def inspect(key, book):
    if key not in receipts:
        return "new"
    original, outcome = receipts[key]
    if original != book:
        return "conflict"
    return outcome

for pair in [("R1", "Iris"), ("R2", "Iris"), ("R1", "Elm")]:
    print(inspect(*pair))
```

R1 and Iris recover the stored success, so the first line is `reserved`. R2 represents new work for the same book, so the second line is `new`. Reusing R1 for Elm conflicts, so the third line is `conflict`. No path writes to the ledger: `receipts` still holds one entry afterward.

Three details of the code matter. `key not in receipts` tests the dictionary's **keys**, not its values, and it does so without raising `KeyError` for a missing key. `inspect(*pair)` unpacks each tuple into the two arguments. The line `original, outcome = receipts[key]` runs only after the membership test, so it can't fail.

A `new` decision is permission for the next processing step in this single-worker model. With one worker handling commands in order, nothing else can insert R2 between the check and the write.

**Predict.**

```quiz
What would `inspect("R1", "Iris")` return if the stored receipt were `("Iris", "unavailable")`?
* `unavailable`: a replay returns whatever outcome was stored
- `reserved`, because the book matches
- `new`, because the first attempt failed
```

```quiz
After the loop runs, how many entries does `receipts` hold?
* One: classifying a request never writes to the ledger
- Two: R2 was added as new work
- Three: one per request
```

## 3 · Keep a refusal stable

Suppose R3 originally asked for Elm and received `unavailable`, because no copies were on the shelf. The library later restocks Elm. Then a delayed copy of R3 arrives.

Sketch what happens if the worker checks current stock **before** consulting the receipt. It would find a copy, reserve it and answer `reserved`. The desk already told the visitor "unavailable", so now a copy is held for someone who walked away, and the same key has two different answers.

Consulting the receipt first keeps the answer stable: R3 is a replay, so it gets the stored `unavailable` and changes nothing. A refusal is an outcome too, and it belongs to the original command.

If a visitor deliberately wants another try after restocking, that is a **new intended action**. The desk should send it with a new key, such as R4.

**Predict.**

```quiz
A delayed copy of R3 arrives after Elm is restocked. What should the worker answer?
* `unavailable`, the stored outcome, with no change to stock
- `reserved`, because a copy is now available
- `conflict`, because the stock changed
```

## 4 · Worked example: classify first, then act

This worker combines the receipt lookup with the stock change. It consults the receipt first and touches stock only for new work. Predict all seven lines, then press **Show example output**.

```runbox
# Worked example: classify first, then act only on new work
stock = {"Iris": 1, "Elm": 0}
receipts = {}

def process(key, book):
    if key in receipts:
        original, outcome = receipts[key]
        if original != book:
            return "conflict"
        return outcome
    if stock[book] > 0:
        stock[book] -= 1
        outcome = "reserved"
    else:
        outcome = "unavailable"
    receipts[key] = (book, outcome)
    return outcome

for key, book in [("R1", "Iris"), ("R1", "Iris"), ("R2", "Iris"), ("R3", "Elm"), ("R1", "Elm")]:
    print(key, book, process(key, book))
stock["Elm"] = 2
print("R3 again:", process("R3", "Elm"))
print(stock, len(receipts))
```

```output
R1 Iris reserved
R1 Iris reserved
R2 Iris unavailable
R3 Elm unavailable
R1 Elm conflict
R3 again: unavailable
{'Iris': 0, 'Elm': 2} 3
```

The second R1 is a replay, so it returns `reserved` without taking another copy. R2 has the same details but a different key, so it is new work, and it finds Iris empty. R3 stores a refusal. Reusing R1 for Elm conflicts, and the conflict writes nothing. After restocking, the delayed R3 still returns `unavailable`, and both Elm copies stay on the shelf. Three receipts exist: R1, R2 and R3.

Now add `("R4", "Elm")` as one more call after the restock, and predict its answer, the final stock and the receipt count before you run it.

**Predict.**

```quiz
In the worked example, why did R2 get `unavailable` even though its details match R1?
* It has a different key, so it is new work, and R1 already took the only Iris copy
- It conflicts with R1
- The worker replays R1's outcome for any matching book
```

## 5 · Repeated commands on one card

| Incoming request | Decision | Effect on stock and receipts |
|---|---|---|
| key not stored | new | process once, then store book and outcome |
| key stored, same book | replay | return the stored outcome; change nothing |
| key stored, different book | conflict | reject; keep the first record unchanged |
| deliberate second try | new key | treated as new work |

The rule for the day: **one key names one intended action. Look up the receipt before you look at stock, and let every replay return the original outcome.**

**Independent practice** Write a classifier for stored triples of book, pickup branch and outcome. Reject a reused key when either the book or the branch differs. Test the same book at a second branch and a second key with identical details. Then describe how long old deliveries could still arrive, and why deleting receipts early matters: a delayed copy that finds no receipt would look like new work.

## 6 · Exit ticket

In two or three sentences: **Give a pair of messages that should share a key and another pair that should have distinct keys. Explain why comparing only the message bodies fails.** Save your answer to `submissions/lesson_109_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Mapping types, dict](https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict) in the standard types documentation. Find the entries for `key in d` and `d[key]`, and note which one raises `KeyError` for a missing key. Pairs with Sections 2 and 4.

**Coming up:** HW-040, replaying a ticket request, is due **{date:homework-HW-040}, 11:59 p.m. CT**; its `ticket` function builds on today's worked example. On {date:class-L110}, continue with [Lesson 110: commit related writes together](class_110.html).

Python 3.12 · Dictionary membership | https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict
