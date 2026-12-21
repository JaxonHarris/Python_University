---
format: deep
prereq: Lesson 100 (serve first, then admit; capacity, throughput and backlog), plus tuples, unpacking and `enumerate` from earlier packs.
recall-answer: The burst completes only two because **idle capacity cannot be saved**: the worker has nothing to serve at ticks 0 to 3, and the six requests join after that tick's service, so they can first be served at tick 4. Ticks 4 and 5 finish two. The peak backlog is **6** and four are still waiting at the end.
recall-check: ["6|six", "idle|unused|save|wast|expire|before|nothing|empty|can.?t|cannot|lost"]
---
**What you'll be able to do after this lesson**

- Use a `deque` with `append` and `popleft` as a first-in, first-out line.
- Store each request's label with its arrival tick, and compute its wait at completion.
- Keep requests that never finished visible, instead of inventing a wait for them.
- Show why a list of bare waits cannot prove FIFO order.
- Extend the trace to two workers without serving a request in its arrival tick.

**Recall · 2 minutes** In Lesson 100, the burst `[0, 0, 0, 6, 0, 0]` offers the same six requests as a steady stream of one per tick. Why does the burst complete only two requests in six ticks, and what is its peak backlog?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: who waited longest?

Recall the order of events in a tick: the worker serves first, then arrivals join. Two requests arrive together and a third arrives one tick later. A depth count tells us how many remain. How could we identify the oldest one?

Lesson 100 counted requests with integers, which is enough for depth and throughput but forgets **who** is waiting. Meridian's director also wants to know how long each completed request waited, and whether anyone was served out of turn. Today you will trace first-in, first-out service and calculate each completed wait.

## 1 · Preserve order and arrival time

A deque supports adding at the right with append and removing at the left with popleft. Together these operations implement a first-in, first-out line, often called FIFO. Store the request label and arrival tick together. Within one batch, use the order supplied. The labels below are synthetic tokens with no visitor information.

A `deque`, from the `collections` module, is built for this job. Adding or removing at either end is fast whatever the length. A plain list can imitate it with `pop(0)`, but every removal from the front shifts all the remaining items, which gets slower as the line grows.

At completion, subtract the arrival tick from the current tick. A request still waiting at the end of the observation has no known completion time. Keep it visible in the final depth. Do not give it a wait of zero, or of the time so far: either number would be an invention.

**Predict.**

```quiz
Arrivals are added with `line.append(item)`. Which call removes the oldest waiting request?
- `line.pop()`, because it removes the last item added
* `line.popleft()`, because the oldest item sits at the left
- `line.append()` again, which pushes the oldest out
```

```quiz
Why does each item in the line hold a pair such as `("A", 1)` instead of the label alone?
- A deque can only store tuples
- The tick keeps the labels in sorted order
* The arrival tick is needed at completion to compute the wait
```

## 2 · Follow the oldest token

Make columns for tick, departing label, wait, arrivals and ending queue. Predict the last line before tracing the example.

```python
from collections import deque

line = deque()
for tick, batch in enumerate(["", "A", "BC", "", "D"]):
    if line:
        label, joined = line.popleft()
        print(label, tick - joined)
    for label in batch:
        line.append((label, tick))
print(list(line))
```

A joins at tick 1 and completes at 2. B joins at 2 and completes at 3. C also joins at 2 and completes at 4, after two ticks. D enters at 4 and is still waiting. Another empty tick would let D finish. That extra tick would extend the observation window.

So the program prints `A 1`, `B 1` and `C 2`, then `[('D', 4)]`. Each string in the list of batches is one tick, and `for label in batch` walks its characters in the order supplied, so B joins ahead of C. The `if line:` test matters: `popleft` on an empty deque raises `IndexError`, and at tick 0 nothing is waiting.

**Predict.**

```quiz
In this example, how long does C wait?
* 2 ticks: it joins at tick 2 and completes at tick 4
- 1 tick, the same as B, because they arrived together
- 0 ticks, because it was in the same batch as B
```

```quiz
Why does D have no completed wait in the output?
- It was rejected because the line was full
* It joins at tick 4, the last tick, and a new arrival cannot be served in its arrival tick
- Its wait is 0, so nothing is printed
```

## 3 · Check a plausible mistake

Replace popleft with pop on paper. At which tick does the result first change? Compare wait lists with labels removed. A summary of bare durations can conceal who was served first. A test of FIFO must distinguish the tokens.

Work it through. At tick 2 only A is waiting, so `pop` and `popleft` agree. At tick 3 the line holds B then C, and `pop` takes C, the newest. At tick 4 B leaves after two ticks. The waits are 1, 1 and 2 in both versions, yet the departure order is A, C, B instead of A, B, C. A histogram of waits would pass this broken program.

**Predict.**

```quiz
With `pop` in place of `popleft`, what list of waits does the example produce, ignoring labels?
- `[1, 2, 1]`, which reveals the mistake
- `[1, 1]`, because C is never served
* `[1, 1, 2]`, the same as the correct program
```

## 4 · Worked example: waits for every completion

This version collects the completed waits in a list and reports who is still waiting. Predict every line, then press **Show example output**.

```runbox
# Worked example: FIFO service with a wait for every completion
from collections import deque

line = deque()
waits = []
for tick, batch in enumerate(["AB", "", "C", "D", ""]):
    if line:
        label, joined = line.popleft()
        waits.append(tick - joined)
        print(tick, "serve", label, "after", tick - joined)
    for label in batch:
        line.append((label, tick))
print("waits", waits, "still waiting", [label for label, _ in line])
```

```output
1 serve A after 1
2 serve B after 2
3 serve C after 1
4 serve D after 1
waits [1, 2, 1, 1] still waiting []
```

A and B arrive together at tick 0. A leaves at tick 1, and B, which arrived at the same moment, waits one tick longer because one worker can serve only one per tick. The empty batch at tick 1 lets the line catch up, so C and D each wait only the minimum of one tick. The final empty batch is what lets D finish: without it, D would be listed as still waiting and `waits` would hold three values.

Now change the first batch from `"AB"` to `"ABC"`, and predict every line before you run it. Which request is still waiting at the end?

## 5 · FIFO traces on one card

**Predict.**

```quiz
A second worker is added, so up to two older requests are served at the start of each tick. Can that second worker serve a request in the tick it arrives?
* No
- Yes, if the first worker is busy
- Yes, but only when the line was empty
? Both services happen before that tick's arrivals join.
```

| Code or idea | What it does |
|---|---|
| `deque()` | an empty line, fast at both ends |
| `line.append((label, tick))` | join at the right, remembering when |
| `line.popleft()` | remove the oldest request, from the left |
| `tick - joined` | the wait of a completed request |
| `list(line)` at the end | requests with no completion yet; no wait recorded |
| labels in a test | the only way to tell FIFO from another order |

The rule for the day: **Append at the right, popleft from the left, and carry the arrival tick with each label. Record a wait only when a request completes, and test the order by label, not by durations.**

**Independent practice** Change the example to serve at most two older requests per tick. Check the line before each removal. Try the batches AB, C and an empty string. Write assertions about both departure order and waits. Confirm that the second worker never takes a newly arriving request during its arrival tick.

## 6 · Exit ticket

In two or three sentences: **Explain why the last token has no measured completed wait. Give the next tick at which it could finish under the original one-worker rule.** Save your answer to `submissions/lesson_101_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [deque objects](https://docs.python.org/3.12/library/collections.html#collections.deque) in the `collections` module. Read the descriptions of `append`, `popleft` and `pop`, and the paragraph on bounded deques made with `maxlen`; Lesson 102 starts there. Pairs with Sections 1 and 3.

**Coming up:** HW-037, a backlog trace, is due **{date:homework-HW-037}, 11:59 p.m. CT**. On {date:class-L102}, continue with [Lesson 102: choose an overflow policy](class_102.html).

Python 3.12 · deque objects | https://docs.python.org/3.12/library/collections.html#collections.deque
