---
format: deep
prereq: Lesson 097 (timing an operation with an integer clock), Lesson 103 (an inclusive time limit for a good request) and Lesson 106 (choosing when to retry).
recall-answer: One retry allows at most **two** reader calls: the first attempt plus the retry. A `ValueError` is not a timeout, so it is **not retried**: it escapes to the caller after one call.
recall-check: ["\\b(2|two)\\b", "escape|propagat|raise|caller|not retr|no retr|stop|once|one call"]
---
**What you'll be able to do after this lesson**

- Tell a per-attempt timeout from an overall deadline that covers every attempt and pause.
- Explain why elapsed time comes from a monotonic clock such as `time.monotonic_ns`.
- Compute the time remaining before each attempt, and skip an attempt when none is left.
- Apply both edges of the rule: no new start at the deadline, but a result exactly at the deadline counts.
- Plan a pause so that it does not silently use up the rest of the budget.

**Recall · 2 minutes** In Lesson 106, a lookup retries once, and only on `TimeoutError`. What is the most reader calls one visitor lookup can make, and what happens when the reader raises `ValueError`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: where did the time go?

Meridian wants an answer for each visitor within 200 milliseconds. The first read used 130 and the pause before the retry consumed 20. What time remains for the second read? Write the number before you read on.

Lesson 106 capped the number of calls but said nothing about time. A retry that finishes after the visitor's limit still produces a bad request in the Lesson 103 indicator. Today you'll account for the entire lookup and decide when a second attempt can still help.

## 1 · Set the deadline once

A **per-attempt timeout** limits one call. An **overall deadline** covers all calls, pauses and local work. Measure elapsed time with a monotonic clock: its readings never run backward, even when someone corrects the wall clock. Python's `time.monotonic_ns()` returns integer nanoseconds; only the difference between two readings means anything, because the starting point is undefined. For the paper simulation all times are integer milliseconds on one clock.

The rule has four steps:

1. Add the budget to the starting reading **once**: `deadline = start + budget`.
2. Before a call, subtract the current reading from the deadline. **Skip** a new call if the difference is zero or negative.
3. Pass the remaining allowance to an operation that can honor it.
4. Check the time again after the call returns. A result arriving exactly **at** the deadline qualifies here.

**Predict.**

```quiz
What does an overall deadline limit that a per-attempt timeout does not?
* The total time across every attempt, pause and bit of local work
- Only the length of the first call
- The number of retries
```

```quiz
Why measure elapsed time with `time.monotonic_ns()` instead of the wall-clock time?
* Its readings never run backward when the system clock is changed
- It always reports the correct time of day
- It returns milliseconds, which match the budget
```

## 2 · Check both edges

Predict which candidate attempts would run and which replies would count. The second number in each pair is the hypothetical completion reading.

```python
deadline = 1000 + 200
for now, finish in [(1150, 1200), (1150, 1201), (1200, 1200)]:
    remaining = deadline - now
    if remaining <= 0:
        print("skip")
        continue
    print(remaining, "usable" if finish <= deadline else "late")
```

The deadline is `1200`. Both starts at 1150 leave 50 milliseconds, so both print `50` first. The reply at 1200 is `usable`, because `finish <= deadline` includes the deadline itself, and the reply at 1201 is `late` by one millisecond. The last attempt would start at 1200 with nothing left, so it prints `skip`: there is no positive allowance to hand the reader.

Checking a clock **after** a blocking call can detect lateness but cannot interrupt that call. If the reader ignores its limit, the caller simply waits. The simulation assumes the reader cooperates with its timeout.

**Predict.**

```quiz
What does the second pair, `(1150, 1201)`, print?
* `50 late`
- `51 late`
- `skip`
```

```quiz
The third pair finishes at 1200, which is not after the deadline. Why does it print `skip`?
* The start leaves zero milliseconds, so no new attempt begins
- 1200 is later than the deadline
- The loop stops after two usable replies
```

## 3 · Budget the pause

A delay before a retry can reduce immediate pressure on the reader. If many clients retry at the same instant, though, they may create another burst. Varying the delay across clients, often called **jitter**, can spread demand. Use fixed delays here for repeatable tests.

Trace pauses of 0, 20 and 70 after a 130-millisecond first attempt on a 200-millisecond budget. For each pause, write the allowance passed to the second read. Identify any pause that consumes the entire remaining budget.

**Predict.**

```quiz
On the 200 ms budget, the first read used 130 ms and the pause used 20 ms. What allowance goes to the second read?
* 50 ms
- 70 ms
- 200 ms
```

```quiz
Why do some clients vary the length of the pause from one client to the next?
* So that their retries don't all hit the reader at the same instant
- So that each retry gets a fresh full budget
- So that the deadline moves later
```

## 4 · Worked example: one deadline, three lookups

`run` starts at 1000 and shares one deadline across all attempts. Each attempt gets the smaller of a per-call cap and the time left. `needs` lists how long the reader would take to answer each call. If the need exceeds the limit, the attempt times out after using its full limit, then the pause runs before the next attempt. Predict all three lines, then press **Show example output**.

```runbox
# Worked example: one deadline shared by every attempt and pause
def run(budget, cap, pause, needs):
    now = 1000
    deadline = now + budget
    for number, need in enumerate(needs, 1):
        remaining = deadline - now
        if remaining <= 0:
            return f"skip attempt {number} at {now}"
        limit = min(cap, remaining)
        if need <= limit:
            return f"answer at {now + need}"
        now += limit
        if number < len(needs):
            now += pause
    return f"no answer at {now}"

print(run(200, 130, 20, [500, 40]))
print(run(200, 130, 20, [500, 60]))
print(run(200, 130, 90, [500, 40]))
```

```output
answer at 1190
no answer at 1200
skip attempt 2 at 1220
```

In the first lookup, attempt 1 times out at 1130, the pause ends at 1150 and attempt 2 gets `min(130, 50)`, which is 50. It needs 40, so the answer arrives at 1190. In the second, attempt 2 needs 60 but only 50 remain, so it uses all 50 and ends at the deadline with no answer. In the third, the 90-millisecond pause runs past the deadline to 1220, so attempt 2 never starts.

Now change the cap from `130` to `100` in all three calls and predict all three lines before you run it. A smaller cap leaves more of the budget for the second attempt.

## 5 · Deadlines on one card

**Predict.**

```quiz
A 200 ms budget has spent 120 ms on a read and 25 ms on a pause. What remains?
* 55 ms
- 80 ms
- 175 ms
```

| Moment | Check | Result at the edge |
|---|---|---|
| Lookup starts | `deadline = start + budget`, once | the deadline never moves |
| Before a call | `remaining = deadline - now` | `remaining <= 0`: skip the call |
| Calling the reader | pass `min(cap, remaining)` | the reader must honor the limit |
| After the call | `finish <= deadline` | exactly at the deadline still counts |
| Before a pause | pause less than `remaining` | a pause can use up the budget |

The rule for the day: **set one deadline when the lookup starts, charge every attempt and pause to it, and never start a call with no time left.**

**Independent practice** Build a planner. Write a function taking a deadline, a current reading, a planned pause and a per-call cap. Return the smaller of the cap and the time left after the pause, with zero as the minimum. Test a pause exactly as long as the remaining budget. Explain why a real caller should recheck the clock after waiting.

## 6 · Exit ticket

In two or three sentences: **A team resets the entire budget after the first timeout. Give a two-attempt example that passes each call's limit and fails the visitor objective.** Save your answer to `submissions/lesson_107_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 5 minutes): the entry for [`time.monotonic_ns`](https://docs.python.org/3.12/library/time.html#time.monotonic_ns), and the entry for `time.monotonic` just above it. Find the sentence explaining why only the difference between two readings is valid. Pairs with Sections 1 and 2.

**Coming up:** HW-039, a second read, is due **{date:homework-HW-039}, 11:59 p.m. CT**; its time accounting is today's lesson. On {date:class-L108}, continue with [Lesson 108: probe after a pause](class_108.html).

Python 3.12 · monotonic_ns | https://docs.python.org/3.12/library/time.html#time.monotonic_ns
