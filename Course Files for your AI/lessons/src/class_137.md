---
format: deep
prereq: Lesson 136 (give reviewers authority to intervene), Lesson 124 (define the routing boundary) and Lesson 111 (a ledger of repeated keys).
recall-answer: `pending.final` is still **`None`**: `_replace` returned a new record and left `pending` unchanged. `checked.original` keeps **H**, the router's first page, so staff can compare it with the reviewed outcome L.
recall-check: ["none|nothing|no final|unchanged|not changed|pending|empty", "\\bh\\b|hours"]
---
**What you'll be able to do after this lesson**

- Tell a state, where a case stands, from an event, something that happened.
- Write a review procedure as a transition table keyed by (state, event) pairs.
- Trace a history to its last valid state, and report where an invalid history broke.
- Tell a valid unfinished history from an invalid one.
- Add an escalation path without letting escalation count as a confirmation.

**Recall · 2 minutes** In Lesson 136, `checked = pending._replace(final="L", reason="topic_mismatch")` ran on a pending review of page H. What is `pending.final` afterward, and which page does `checked.original` keep?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: the case that closed itself

Meridian's event history for one case shows a review offer, immediately followed by a closed case. What evidence is missing? There's no request, no reviewer assigned and no decision. Lesson 136 said who may change a case; it didn't say what order things must happen in.

Today you'll turn the review procedure into explicit **transitions**, and reject any history that skips a required step.

## 1 · Distinguish events from states

A **state** describes where the case stands. An **event** records something that happened. For this exercise:

- A visitor can **request** review after an offer, so the case becomes queued.
- A queued case can be **assigned** to a reviewer.
- Only an assigned reviewer may record a **decision**.
- Once a decision exists, a separate event can mark that the **explanation** was shown, which closes the case.

A **transition table** maps the pair (current state, incoming event) to a next state. Missing pairs are errors: don't silently ignore them. The table tests **order** only. A real service would also have to check the actor's authority, so that only an assigned reviewer can decide, and handle repeated deliveries of the same event.

**Predict.**

```quiz
Which of these is an event rather than a state?
- `queued`
* `assign`
- `decided`
```

```quiz
An event history has the right names in a permitted order. What does it still fail to establish?
- That the case reached the queue
- That the events were stored
* That the actor who sent each event had the authority to send it
```

## 2 · Trace two histories

Predict the last valid state in each history, and both printed tuples. The simulation sends nothing and includes no real visitor details.

```python
moves = {
    ("offered", "request"): "queued",
    ("queued", "assign"): "assigned",
    ("assigned", "decide"): "decided",
    ("decided", "explain"): "closed",
}

def follow(events):
    state = "offered"
    for event in events:
        next_state = moves.get((state, event))
        if next_state is None:
            return "invalid", state
        state = next_state
    return "valid", state

print(follow(["request", "assign", "decide"]))
print(follow(["request", "explain"]))
```

The first history prints `('valid', 'decided')`: every step is in the table, and it stops at decided. The second prints `('invalid', 'queued')`. It tries to explain a decision while the case is still queued, so `moves.get` returns `None` and `follow` stops. Returning the **prior** state helps diagnose where the history broke.

A valid unfinished history is different from a broken one. `('valid', 'decided')` follows only permitted transitions but still awaits the explanation, so someone still owns that step. An invalid history contains a forbidden transition and needs investigation.

**Predict.**

```quiz
What does `follow([])` return?
* `('valid', 'offered')`
- `('invalid', 'offered')`
- `None`
```

```quiz
A case is queued. Can the next event be `explain` under this table?
- Yes, an explanation can be shown at any time
* No
- Only if the visitor asks twice
? The assignment and the decision are both missing.
```

## 3 · Add a path for uncertainty

Suppose the reviewer finds two active public notices with conflicting times. Add a transition from `assigned` to `escalated` with the event `escalate`. A service lead may resolve that conflict and record a decision, so add a path from `escalated` back to `decided` with a separate event, `lead_decide`.

What would be lost if the system silently treated escalation as a confirmation? The case would look finished, the conflicting notices would never reach the lead, and the record would claim a decision that nobody made. Escalation is an **open** state with an owner.

**Predict.**

```quiz
In the extended table, where can a case go from `escalated`?
- To `closed`, directly
- Back to `queued`
* To `decided`, through the lead's `lead_decide` event
```

```quiz
Why are recording a decision and showing an explanation separate events?
* A decision can exist before the visitor has been told
- So the table has more entries
- Because an explanation can replace a decision
? The record should show which step is still owed.
```

## 4 · Worked example: an escalation path and three strict tests

Here is the extended table, with six histories: empty, escalated, escalated then resolved, a reviewer deciding after escalation, a repeated request and a repeated explanation. Predict all six lines, then press **Show example output**.

```runbox
# Worked example: an escalation path and three strict tests
moves = {
    ("offered", "request"): "queued",
    ("queued", "assign"): "assigned",
    ("assigned", "decide"): "decided",
    ("assigned", "escalate"): "escalated",
    ("escalated", "lead_decide"): "decided",
    ("decided", "explain"): "closed",
}

def follow(events):
    state = "offered"
    for event in events:
        next_state = moves.get((state, event))
        if next_state is None:
            return "invalid", state
        state = next_state
    return "valid", state

histories = [
    [],
    ["request", "assign", "escalate"],
    ["request", "assign", "escalate", "lead_decide", "explain"],
    ["request", "assign", "escalate", "decide"],
    ["request", "request"],
    ["request", "assign", "decide", "explain", "explain"],
]
for events in histories:
    print(len(events), follow(events))
```

```output
0 ('valid', 'offered')
3 ('valid', 'escalated')
5 ('valid', 'closed')
4 ('invalid', 'escalated')
2 ('invalid', 'queued')
5 ('invalid', 'closed')
```

An empty history is valid: the case is still at `offered`. The escalated case is valid but unfinished, and its owner is the service lead. Once a case is escalated, a plain `decide` is rejected, because the table only accepts `lead_decide` there. That is an ordering rule, not an authority check: the table still can't tell who actually sent the event. This strict model also rejects both repeated events, a second `request` and a second `explain`.

Now add `("closed", "appeal"): "queued"` to the table, and predict the result of the last history with `"appeal"` added at the end.

## 5 · Transitions on one card

**Predict.**

```quiz
How does a valid unfinished history differ from an invalid one?
- An unfinished history is always shorter
* It follows permitted transitions but still awaits an action; an invalid one contains a forbidden transition
- They are the same: both stop before `closed`
```

| Term | Meaning in today's table |
|---|---|
| state | where the case stands: `offered`, `queued`, `assigned`, `escalated`, `decided`, `closed` |
| event | what happened: `request`, `assign`, `decide`, `escalate`, `lead_decide`, `explain` |
| `moves.get((state, event))` | the next state, or `None` for a forbidden pair |
| `('valid', state)` | every step permitted; the state may still need an owner |
| `('invalid', state)` | a forbidden step, reported with the last valid state |

The rule for the day: **write the procedure as allowed (state, event) pairs, reject every missing pair, and remember that a valid order still says nothing about who acted.**

**Independent practice** Write tests for an empty history, a request followed by another request, and a complete history followed by another explanation. Recall the ledger from Lesson 111, where a stored key let Meridian recognize a repeated request. Describe in a comment how stable event IDs could tell a repeated delivery of the same `explain` from a genuinely new appeal.

## 6 · Exit ticket

In two or three sentences: **Explain why recording a decision and showing an explanation are separate events. Give a valid unfinished state that still needs an owner, and name the owner.** Save your answer to `submissions/lesson_137_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Dictionary get](https://docs.python.org/3.12/library/stdtypes.html#dict.get) in the built-in types. Check what `get` returns for a missing key when no default is given. Pairs with Sections 2 and 4.

**Coming up:** HW-049, a review disposition function, is due **{date:homework-HW-049}, 11:59 p.m. CT**. On {date:class-L138}, continue with [Lesson 138: learn from reviewed cases](class_138.html).

Python 3.12 · Dictionary get | https://docs.python.org/3.12/library/stdtypes.html#dict.get
