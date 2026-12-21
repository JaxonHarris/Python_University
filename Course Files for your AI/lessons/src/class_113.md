---
format: deep
prereq: Lesson 112 (outcome counts and the alert rule), plus earlier work with `sorted`, `lambda` and tuples.
recall-answer: The **new** reader has the larger failure fraction: four of 20 is twenty percent, against six of 100, or six percent, for the old reader. It **meets** the alert rule, because it has exactly 20 requests and `10 * 4 >= 20`.
recall-check: ["new", "yes|meet|fire|cross|true|alert"]
---
**What you'll be able to do after this lesson**

- Record the minimum fields that let you rebuild one lookup's path.
- Sort events by time and then sequence number with a tuple key.
- Filter by request token instead of by a time range.
- Keep confirmed observations apart from hypotheses about their cause.
- Explain why a start without a finish leaves the outcome uncertain.

**Recall · 2 minutes** In Lesson 112, the old reader had six failures in 100 lookups and the new reader four in 20. Which has the larger failure fraction, and does the new reader meet the alert rule of at least 20 requests and at least ten percent bad?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a tempting explanation

The new reader went live at minute 4. A timeout appeared at minute 5. Is that enough to blame the change? Write yes or no, and one reason, before you read on.

Yesterday's alert told the Meridian desk where to look, not why. Today you will order records, follow one lookup across components and identify an alternative explanation.

## 1 · Record the minimum evidence

An **event** is a single observation. Use a shared integer tick for this exercise, a sequence number from the recorder, a synthetic request token and an event name. So each event is a tuple `(tick, sequence, token, name)`.

Two components can handle the same request. The token connects their records. A deployment marker belongs to the timeline as a whole, not to any one request.

A recorder may receive events out of order. Sort by recorded event time, then use the sequence number to make ties reproducible. Real clocks may disagree. Even a consistent display order for tied events cannot establish which caused the other.

**Predict.**

```quiz
Two events have the same tick and different sequence numbers. What does sorting by both establish?
* A reproducible display order, but not which event caused the other
- That the lower sequence number caused the higher one
- The exact real time each event happened
```

```quiz
Which field lets you connect a reader's record to a desk's record of the same lookup?
* The synthetic request token
- The tick
- The event name
```

## 2 · Reconstruct one path

Predict the events that belong to A. Which event would be misattributed if you selected everything between A's start and finish?

```python
events = [(7, 4, "A", "timeout"), (5, 2, "B", "start"),
          (5, 1, "A", "start"), (6, 3, "B", "ok")]
ordered = sorted(events, key=lambda e: (e[0], e[1]))
print([e[2] for e in ordered])
print([(e[0], e[3]) for e in ordered if e[2] == "A"])
```

The key function returns the tuple `(tick, sequence)` for each event, and tuples compare item by item. Both starts happened at tick 5, so the sequence numbers decide: A's start, with sequence 1, comes before B's. `sorted` returns a new list and leaves `events` in its original order.

The order is A, B, B, A. Only the start at 5 and timeout at 7 belong to A. B's success in the middle shows that another request completed. It cannot establish that A succeeded. Keep the original records untouched so another person can repeat the reconstruction.

**Predict.**

```quiz
Why filter by token when events overlap?
* Another lookup can finish between A's start and finish, so a time range would mix requests
- Filtering by token sorts the events as well
- Tokens are always in time order
```

```quiz
After the sort, what does `events[0]` hold?
* `(7, 4, "A", "timeout")`, because `sorted` returns a new list
- `(5, 1, "A", "start")`
- `(5, 2, "B", "start")`
```

## 3 · Separate facts from hypotheses

Add a change marker at tick 4 and an increase in queue depth at 5. Draw two possible explanations for A's timeout. A new parser could be slow, or an unrelated burst could delay both versions. For each explanation choose a measurement that would help distinguish it from the other.

If the parser is slow, new-reader lookups should take longer than old-reader lookups under the same load. If a burst is to blame, queue depth and traffic should rise around the event, and old-reader lookups should slow down too. A **fact** is something recorded, such as "timeout for A at tick 7". A **hypothesis** is a proposed cause that still needs a check.

**Predict.**

```quiz
A reader change precedes a timeout. Which evidence could test a competing load explanation?
* Queue depth and traffic around the event, compared across both versions
- The order of the change marker and the timeout
- The number of events with token A
```

## 4 · Worked example: a timeline helper

This helper keeps only one token's events and sorts them by tick and sequence. The deployment marker uses the token `None`, because it belongs to no request. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: one request's timeline, and why a time range misleads
events = [(7, 4, "A", "timeout"), (5, 2, "B", "start"),
          (5, 1, "A", "start"), (6, 3, "B", "ok"),
          (4, 0, None, "deploy new reader")]

def timeline(events, token):
    rows = [e for e in events if e[2] == token]
    return sorted(rows, key=lambda e: (e[0], e[1]))

for row in timeline(events, "A"):
    print(row)
print(timeline(events, "C"))
ordered = sorted(events, key=lambda e: (e[0], e[1]))
print([e[2] for e in ordered if 5 <= e[0] <= 7])
print(events[0])
```

```output
(5, 1, 'A', 'start')
(7, 4, 'A', 'timeout')
[]
['A', 'B', 'B', 'A']
(7, 4, 'A', 'timeout')
```

A's timeline holds only its start and its timeout. A missing token gives an empty list, not an error. Selecting everything from tick 5 to tick 7 picks up both of B's events, which would wrongly mix another request into A's story. The last line shows the input list unchanged, so someone else can repeat the work. The deployment marker at tick 4 appears in no request's timeline; you place it on the shared timeline by hand.

Now change A's start sequence from 1 to 5 and predict the first line and the fourth line before you run it.

## 5 · Timelines on one card

**Predict.**

```quiz
Remove A's timeout. What can you say about A's outcome?
* It is uncertain: a start without a finish shows neither success nor failure
- A succeeded, because no failure was recorded
- A failed, because it has no `ok` event
```

| Step | What to remember |
|---|---|
| Event | `(tick, sequence, token, name)` |
| Order | `sorted(rows, key=lambda e: (e[0], e[1]))` |
| Ties | sequence makes the order reproducible, not causal |
| Select | filter by token, never by a time range |
| Inputs | leave them unchanged so others can repeat the work |
| Handoff | separate confirmed facts from hypotheses and their next checks |

The rule for the day: **follow one token in time and sequence order, and treat what came first as a lead to test, not a proven cause.**

**Independent practice** Write a timeline helper. Accept a list of tuples and a target token. Return the matching rows in time and sequence order. Test a missing token, two equal timestamps and an unrelated event. Then remove A's timeout. Explain why a start without a finish leaves the outcome uncertain.

## 6 · Exit ticket

In two sentences: **Write a handoff. Give one confirmed observation with its tick and one hypothesis with the next check it needs.** Save your answer to `submissions/lesson_113_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Key functions](https://docs.python.org/3.12/howto/sorting.html#key-functions) in the Sorting Techniques how-to. Find how a key function is called once per element, and read the later section on sort stability. Pairs with Sections 2 and 4.

**Coming up:** HW-041, reader outcome counts, is due **{date:homework-HW-041}, 11:59 p.m. CT**. On {date:class-L114}, continue with [Lesson 114: verify a mitigation](class_114.html).

Python 3.12 · Key functions | https://docs.python.org/3.12/howto/sorting.html#key-functions
