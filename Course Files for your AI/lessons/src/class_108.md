---
format: deep
prereq: Lesson 101 (tracing a waiting line), Lesson 106 (choosing when to retry) and Lesson 107 (sharing a deadline across attempts).
recall-answer: **50 ms** remain: 200 minus the 130 ms read minus the 20 ms pause. When the remaining time is zero, **no** new attempt starts, because there is no positive allowance to pass to the reader. A result that arrives exactly at the deadline still counts.
recall-check: ["\\b50\\b", "\\bno\\b|not|skip|never|can.?t|cannot"]
---
**What you'll be able to do after this lesson**

- Describe the three states of a circuit breaker: closed, open and half-open.
- Trace when the breaker opens, when its cooldown expires and when a probe is admitted.
- Reserve the single probe by changing state at admission, so a second arrival is skipped.
- Explain why a skipped arrival must not extend the cooldown.
- Use an `Enum` to name a fixed set of states and compare members with `is`.

**Recall · 2 minutes** In Lesson 107, a 200 ms budget spent 130 ms on a first read and 20 ms on a pause. How much remains for the second read? If the remaining time were exactly zero, could a new attempt start?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: stop adding pressure

During an outage at a Meridian branch, every visitor gets a second attempt. Recall the maximum load for 100 visitors from Lesson 106: if every first attempt times out, the reader faces 200 calls instead of 100. Each lookup decides on its own, so the hundredth lookup retries just as hopefully as the first.

How could one lookup learn from the failures of earlier lookups? Today you'll trace a **circuit breaker** across requests and verify that only one recovery probe is admitted.

## 1 · Remember the reader's condition

A circuit breaker controls whether a call may **start**. It keeps state between visitor requests:

- **Closed** allows normal traffic. In this exercise two consecutive unsuccessful lookups open the breaker. A success resets the streak.
- **Open** skips calls until a cooldown expires. A skipped visitor still receives no usable answer and belongs in the visitor indicator.
- **Half-open** is the state while one trial call is outstanding. The first arrival at or after expiry gets that trial call, the **probe**.

A successful probe closes the breaker and clears the streak. A failed probe opens it for a fresh cooldown measured from the failure. Probes get no retries. This is a local policy for one reader, not a shared one across many workers.

**Predict.**

```quiz
The breaker is closed. Three lookups in a row report failure, success, failure. Is the breaker open now?
* No: the success reset the streak, so only one failure is consecutive
- Yes: two of the three lookups failed
- Yes: any failure opens the breaker
```

```quiz
A visitor arrives while the breaker is open and the call is skipped. How does the visitor indicator count that request?
- It leaves the request out, because no call was made
* As a bad request: the visitor asked and got no usable answer
- As a good request, because the breaker protected the reader
```

## 2 · Reserve the trial

Start with an already open breaker. Two arrivals share the same timestamp. Predict whether both are allowed through before either reports its outcome.

```python
from enum import Enum

class State(Enum):
    CLOSED = 1
    OPEN = 2
    HALF_OPEN = 3

def admit(state, now, until):
    if state == State.OPEN and now >= until:
        return State.HALF_OPEN, "probe"
    if state == State.CLOSED:
        return state, "normal"
    return state, "skip"

state = State.OPEN
for now in (9, 10, 10):
    state, decision = admit(state, now, 10)
    print(now, decision)
```

`State` is an `Enum`: `State.OPEN` is a named member with value `2`, and there is exactly one `State.OPEN` object, so `==` and `is` both work for comparing members. The cooldown ends at tick 10.

The first request, at 9, is early: the breaker is open and `9 >= 10` is false, so it prints `9 skip`. The second, at 10, reaches the expiry, so `admit` returns `State.HALF_OPEN` and `"probe"`, and the loop stores the new state. The third sees the updated state, matches neither `if` and skips. The output is `9 skip`, `10 probe`, `10 skip`.

This sequential simulation assumes callers cannot read the old state simultaneously. Multiple workers would need coordination around the check and state change, such as a lock, so that two workers can't both see `OPEN` and both send a probe.

**Predict.**

```quiz
Why does the third arrival, also at tick 10, print `skip`?
- Tick 10 is still before the expiry
- `admit` admits only one request per tick
* The second arrival already changed the state to `HALF_OPEN`, reserving the probe
```

```quiz
If the loop called `admit(State.OPEN, now, 10)` each time instead of passing the stored `state`, what would the two arrivals at 10 print?
* `probe` both times
- `probe`, then `skip`
- `skip` both times
? Neither call sees the reservation.
```

## 3 · Trace the failure path

On paper the probe fails at time 12. Set the cooldown to five ticks. List the next decision for arrivals at 16 and 17. Explain why a skipped arrival should not extend the cooldown. Then answer: what would happen if arrivals occurred every tick and each skip restarted the timer?

**Predict.**

```quiz
A probe fails at tick 12 and the cooldown is five ticks. What happens to arrivals at 16 and 17?
- Both are skipped, because the failure added a second cooldown
* 16 is skipped and 17 becomes the probe
- 16 becomes the probe, because four ticks have passed
```

```quiz
The breaker opens at tick 4 for five ticks. An idle arrival at 8 is skipped. When is the earliest probe?
- Tick 13: the skip restarts the five ticks
- Tick 8: an idle reader may take the call
* Tick 9: the skip leaves the original expiry in place
```

## 4 · Worked example: does a skip restart the timer?

The breaker is open until tick 14, and a visitor arrives every tick from 10 to 16. `trace` runs the same arrivals under two rules: with `restart=False` a skip changes nothing, and with `restart=True` each skip pushes the expiry to five ticks after that skip. Predict both lines, then press **Show example output**.

```runbox
# Worked example: should a skipped arrival restart the cooldown?
from enum import Enum

class State(Enum):
    CLOSED = 1
    OPEN = 2
    HALF_OPEN = 3

def trace(arrivals, until, restart):
    state = State.OPEN
    labels = []
    for now in arrivals:
        if state is State.OPEN and now >= until:
            state = State.HALF_OPEN
            labels.append(f"{now}:probe")
        else:
            labels.append(f"{now}:skip")
            if state is State.OPEN and restart:
                until = now + 5
    print(state.name, until, " ".join(labels))

trace(range(10, 17), 14, restart=False)
trace(range(10, 17), 14, restart=True)
```

```output
HALF_OPEN 14 10:skip 11:skip 12:skip 13:skip 14:probe 15:skip 16:skip
OPEN 21 10:skip 11:skip 12:skip 13:skip 14:skip 15:skip 16:skip
```

With a fixed expiry, the arrival at 14 becomes the probe and the two later arrivals are skipped because the probe is outstanding. With restarts, every arrival lands before the newest expiry and pushes it out again, so the breaker stays open as long as visitors keep coming. Busy traffic would lock the reader out forever; that is why a skip must leave the expiry alone.

Now change both calls to `range(10, 17, 6)`, which gives arrivals at 10 and 16 only, and predict both lines before you run it.

## 5 · The breaker on one card

**Predict.**

```quiz
What prevents two arrivals in a row at the expiry from both becoming probes?
* The first admission changes the state to half-open
- The cooldown restarts after the first arrival
- Probes are retried until one succeeds
? The second sees the outstanding probe.
```

| State | Arrival | Outcome of the call |
|---|---|---|
| Closed | `normal` call | failure adds to the streak; two in a row open it; success resets the streak |
| Open, before expiry | `skip`; expiry unchanged | none, no call was made |
| Open, at or after expiry | `probe`; state becomes half-open | handled in the half-open row |
| Half-open | `skip` | success closes and clears; failure reopens for a fresh cooldown |

The rule for the day: **a breaker remembers the reader's condition across requests; skips never move the expiry, and the first arrival at expiry reserves the only probe.**

**Independent practice** Implement the outcome step. Write a function for a completed probe. Accept a success flag, finish tick and cooldown. Return the new state and the next eligible tick, using `None` when closed. Test both outcomes and a later second outage. Keep state outside the per-request function so the next arrival sees it.

## 6 · Exit ticket

In two or three sentences: **Explain the difference between a retry within a lookup and a probe after a pause. Give one reason that a single successful probe cannot establish sustained recovery.** Save your answer to `submissions/lesson_108_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`Enum`](https://docs.python.org/3.12/library/enum.html#enum.Enum) in the `enum` module. Find how a member's `name` and `value` are reached, and what makes members of one enumeration distinct objects. Pairs with Sections 2 and 4.

**Coming up:** HW-039, a second read, is due **{date:homework-HW-039}, 11:59 p.m. CT**. The Pack 36 lab, a Meridian recovery probe that simulates this breaker, and the Pack 36 quiz are on **{date:lab-Week-36}**. Pack 37 starts on {date:class-L109} with [Lesson 109: identify a repeated command](../week_37/class_109.html).

Python 3.12 · Enum members | https://docs.python.org/3.12/library/enum.html#enum.Enum
