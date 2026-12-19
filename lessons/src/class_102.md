---
format: deep
prereq: Lesson 100 (the ledger of arrivals, completions and depth) and Lesson 101 (FIFO service with `deque`, `append` and `popleft`).
recall-answer: **`popleft`** serves the oldest request, because arrivals are appended at the right and the oldest sits at the left. D joined at tick 4, the **last** tick of the trace, and a new arrival cannot be served in its arrival tick, so it was **still waiting** when the observation ended and has no known completion time.
recall-check: ["popleft", "last|end|still|wait|no (more )?tick|not (finish|complet|served)|never|joined at (tick )?4|tick 5"]
---
**What you'll be able to do after this lesson**

- Apply an explicit policy at a full line: admit in order, reject the excess and record it.
- Explain why `deque(maxlen=...)` is the wrong tool for that policy.
- Count events with `Counter`, which reports zero for a missing count.
- Reconcile initial depth and arrivals with completions, rejections and ending depth.
- Weigh a larger line against a smaller one using both loss and wait.

**Recall · 2 minutes** In Lesson 101, arrivals were added with `append`. Which deque method served the oldest request, and why did token D have no completed wait at the end of the trace?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a crowded line

Meridian has room for two waiting requests. Three arrive while the line is empty, just after service. Which two stay? Lessons 100 and 101 assumed unlimited room, so every request eventually completed or stayed visible in the line. A real branch has a limit, and something must happen at it.

Today you will implement an explicit rejection policy, reconcile counts and decide how much waiting space to offer.

## 1 · Decide what happens at the limit

Admit in arrival order until there is no space. Reject each additional request and record the event. Keep admitted work in order. So in the scenario, the first two arrivals stay and the third is rejected, with a record that says so.

A deque with maxlen behaves differently when full. Appending at the right automatically removes an item at the left. That would evict the oldest waiting request without a rejection notice for the newcomer. The oldest request, the one that has waited longest, is exactly the one our policy protects, and the deque discards it without raising an error or returning anything.

More waiting room can reduce rejections during a short burst. It cannot make a worker faster. With a continuing excess of arrivals, a finite line must eventually turn work away under this policy.

**Predict.**

```quiz
A line with room for two is empty after service, and A, B and C arrive in that order. Under today's policy, what happens?
* A and B are admitted; C is rejected and the rejection is recorded
- B and C are admitted, because the newest requests are kept
- All three are admitted and the line holds three
```

```quiz
`line = deque(["A", "B"], maxlen=2)`, then `line.append("C")`. What is `list(line)`?
* `['B', 'C']`: A, the oldest, is silently evicted
- `['A', 'B']`: the append is ignored
- An `IndexError` is raised because the line is full
```

## 2 · Account for every request

One earlier request occupies a place after the service step. Predict how many newcomers the following admission step accepts. Counter provides zero for a missing count.

```python
from collections import Counter, deque

line = deque(["A"])
events = Counter()
for token in "BCD":
    if len(line) < 2:
        line.append(token)
        events["admitted"] += 1
    else:
        events["rejected"] += 1
print(list(line))
print(events["admitted"], events["rejected"], events["completed"])
```

B takes the remaining place. C and D are rejected. The event counts are one admitted, two rejected and zero completed during admission. The starting token explains why the ending depth is two despite only one new admission.

`Counter` is a dictionary subclass built for counting. Reading a missing key such as `events["completed"]` returns `0` instead of raising `KeyError`, and `+= 1` works on a key that has never been set. Reading a missing key does not add it to the counter.

**Predict.**

```quiz
In this example, what does `events["completed"]` print, and why?
* `0`: a `Counter` reports zero for a key that was never counted
- Nothing: the line raises `KeyError`
- `1`, because A is in the line
```

```quiz
A line starts with one request, receives seven arrivals, completes four and rejects two. What is the ending depth?
* 2, because 1 + 7 = 4 + 2 + ending depth
- 3, because 7 - 4 = 3
- 1, because 7 - 4 - 2 = 1
```

## 3 · Compare two limits

Start empty with batches ABC followed by three empty ticks. Serve one before arrivals. Trace limits of one and three. For each limit, record rejected tokens and completed waits. A report of average completed wait alone rewards the smaller line for excluding two requests. Which outcome would a rejected visitor want reported?

With a limit of one, A is admitted at tick 0 and B and C are rejected. A completes at tick 1 after one tick, so the average completed wait is 1. With a limit of three, all three are admitted, and they complete at ticks 1, 2 and 3 with waits 1, 2 and 3, an average of 2. The smaller line looks twice as fast while serving a third of the visitors. Report rejections and waits side by side.

**Predict.**

```quiz
Why can the average completed wait favor the smaller line unfairly?
* Rejected requests never complete, so their loss is missing from the average
- A smaller line makes the worker faster
- The average includes rejected requests as zero waits
```

## 4 · Worked example: eviction versus an explicit policy

The first three lines show what `maxlen` does. The function `run` applies today's policy with one worker and checks the reconciliation on every run. Predict all three printed lines, then press **Show example output**.

```runbox
# Worked example: silent eviction versus an explicit rejection policy
from collections import Counter, deque

full = deque(["A", "B"], maxlen=2)
full.append("C")
print("maxlen keeps", list(full))

def run(batches, limit):
    line = deque()
    events = Counter()
    for batch in batches:
        if line:
            line.popleft()
            events["completed"] += 1
        for token in batch:
            if len(line) < limit:
                line.append(token)
            else:
                events["rejected"] += 1
    arrivals = sum(len(batch) for batch in batches)
    assert arrivals == events["completed"] + events["rejected"] + len(line)
    return events["completed"], events["rejected"], len(line)

for limit in (1, 2):
    print(limit, run(["AB", "CD", "", ""], limit))
```

```output
maxlen keeps ['B', 'C']
1 (2, 2, 0)
2 (3, 1, 0)
```

The bounded deque keeps B and C and drops A with no trace at all. `run` never relies on `maxlen`: it checks `len(line) < limit` before every append and counts each rejection. With a limit of one, B is rejected at tick 0 and D at tick 1, because C took the place A had just freed. With a limit of two, only D is rejected. Both runs pass the `assert`: four arrivals equal completions plus rejections plus the empty ending line.

Now change the limits to `(0, 3)` and predict both tuples before you run it. What does a limit of zero mean for every arrival?

## 5 · Overflow policy on one card

**Predict.**

```quiz
A trace passes the check `initial + arrivals == completed + rejected + ending`. Does that prove the departures were FIFO?
* No: the check counts requests but says nothing about their order
- Yes: any order violation would break the equality
- Yes, as long as the ending depth is zero
```

| Code or idea | What it does |
|---|---|
| `if len(line) < limit:` | check space before admitting |
| `events["rejected"] += 1` | record the excess explicitly |
| `deque(maxlen=n)` | evicts the oldest on a full append; not a rejection policy |
| `Counter()[key]` | `0` for a missing key, no `KeyError` |
| initial + arrivals = completed + rejected + ending | every request accounted for |
| larger line | fewer rejections, longer waits, same worker speed |

The rule for the day: **Check for space before you append, and record every rejection. A full report shows completions, rejections, waits and what is still waiting; a balanced count does not prove FIFO.**

**Independent practice** Write a function testing whether initial depth plus total arrivals equals completed plus rejected plus ending depth. Give it one valid trace and another with a missing rejection. Explain why the same equality can still hold when departures violate FIFO. Suggest a separate test for that defect.

## 6 · Exit ticket

In two or three sentences: **Give a manager one benefit and one cost of a larger line. State which observation would persuade you to investigate worker capacity instead.** Save your answer to `submissions/lesson_102_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Counter objects](https://docs.python.org/3.12/library/collections.html#collections.Counter) in the `collections` module. Find the sentence on what a missing element returns, and try `most_common` on a small example. Pairs with Sections 2 and 4.

**Coming up:** HW-037, the backlog trace, is due **{date:homework-HW-037}, 11:59 p.m. CT**. The Pack 34 lab, Meridian queue limits, and the Pack 34 quiz are on **{date:lab-Week-34}**. Pack 35 starts on {date:class-L103} with [Lesson 103: count the right requests](../week_35/class_103.html).

Python 3.12 · Counter objects | https://docs.python.org/3.12/library/collections.html#collections.Counter
