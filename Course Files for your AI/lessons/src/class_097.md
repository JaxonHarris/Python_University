---
format: deep
prereq: Lesson 096 (paired comparisons and incomplete evidence), plus functions as arguments, `iter` and `next`, and `try`/`except` from earlier packs.
recall-answer: With `strict=True`, `zip` raises **`ValueError`** as soon as one list runs out before the other, so the loop stops and prints `incomplete comparison`. The list of differences holds only what was checked before the failure, so it cannot show readiness: snapshot C was **never compared**, and ordinary `zip` would have skipped it silently.
recall-check: ["valueerror|error|raise|exception|fail|stop", "never|miss|incomplete|omit|drop|skip|partial|unchecked|silent|not (all|every|compared|checked)"]
---
**What you'll be able to do after this lesson**

- Define latency by naming a start event and a stop event.
- Explain what `perf_counter_ns` returns and why only differences between its readings mean anything.
- Pass a fake clock into a timing function to test its arithmetic and call order.
- Convert nanoseconds to milliseconds without losing the fraction.
- Count attempts, successes and timeouts separately so a failing reader cannot look fast.

**Recall · 2 minutes** In Lesson 096, the candidate list stopped after snapshot B. What did `zip(old, candidate, strict=True)` do when the loop asked for another pair, and why could the partial list of differences not establish that the candidate was ready?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: what took 40 milliseconds?

In Lesson 096, two readers agreed on every snapshot they both reported. Agreement on results is only the first question. Meridian's director now wants to know which reader is faster.

Two readers give the same free count for each branch. One team times a lookup and the other times a lookup plus drawing the sign. Can the director use these numbers to select a reader? Today you will specify a measurement boundary and verify it with a clock you control.

## 1 · Define a repeatable observation

**Latency** is elapsed time from a chosen start event to a chosen stop event. For reader latency, prepare the branch code, read the clock, call the reader once, then read the clock again immediately after it returns. Formatting, setup and logging stay outside. For a visitor's wait, the start and stop would be different: the wait might start when the visitor looks at the sign and end when a new count appears.

Python's `perf_counter_ns` returns an integer count in nanoseconds from a performance clock. Its starting point is undefined, so a single reading means nothing. Only differences have meaning here. Elapsed time includes time spent waiting, such as a pause for the network or a `sleep`. Reporting nanoseconds does not guarantee nanosecond accuracy. A short interval can include substantial clock and function call overhead.

Units matter as soon as you report a number. There are 1,000,000 nanoseconds in a millisecond, so divide a nanosecond difference by `1_000_000` to get milliseconds. Use `/`, not `//`, so you keep the fraction.

**Predict.**

```quiz
One team's timer covers the lookup and the other's covers the lookup plus drawing the sign. What can a comparison of their numbers tell the director about lookup speed?
- That the faster number belongs to the faster reader
* Nothing reliable
- The lookup speed, after subtracting a few milliseconds for drawing
? The two timers measure different operations.
```

```quiz
A clock difference is 750000 nanoseconds. How many milliseconds is that?
- 750 milliseconds
- 0 milliseconds, because there is less than one full millisecond
* 0.75 milliseconds: 750000 divided by 1,000,000
```

## 2 · Substitute a predictable clock

Predict both values in the tuple. Trace the two clock calls and the single operation between them.

```python
from time import perf_counter_ns

def measure(operation, clock=perf_counter_ns):
    start = clock()
    value = operation()
    stop = clock()
    return value, stop - start

ticks = iter([7_000_000, 9_500_000])
value, duration = measure(lambda: "full", ticks.__next__)
print(value, duration, duration / 1_000_000)
```

The operation returns `full`. The elapsed interval is 2,500,000 nanoseconds or 2.5 milliseconds. The fake clock tests arithmetic and call structure. The example supplies no evidence about the speed of your computer.

Look at how the fake clock gets in. `measure` takes a `clock` parameter whose default is the real `perf_counter_ns`. The call passes `ticks.__next__` instead, a bound method that returns the next number from the iterator each time it is called. The first call returns 7,000,000 and the second returns 9,500,000, so `stop - start` is exactly 2,500,000. Passing a function in this way, instead of hard-coding it, is what makes the timing logic testable with known numbers.

**Predict.**

```quiz
In the example, which tick does `measure` store as `start`?
* 7,000,000, the first value the fake clock returns
- 9,500,000, the last value
- The current reading of `perf_counter_ns`
```

```quiz
Can the injected ticks tell you how fast the real reader is on your computer?
- Yes, because 2.5 ms is a realistic duration
* No: the durations are chosen by the test, so they check only the timing logic
- Yes, as long as the lambda returns the right value
```

## 3 · Control the comparison

Use the same branch sequence, machine and timing boundaries for both readers. Decide in advance whether to measure first calls or warmed caches. Repeat runs and alternate which reader goes first. Check outputs before comparing times. Record timeouts separately so a reader that fails on the hardest requests cannot appear fast by omission.

Draw a four-call run with one timeout. Count attempts and successful durations separately. Explain what information disappears if the report includes only the three successes.

A failure rate uses every attempt as its denominator. If six of ten requests time out, the timeout rate is six tenths, not six fourths: the four successes alone would hide most of what happened.

**Predict.**

```quiz
Six of ten requests time out. What is the timeout rate?
- 6 / 4, timeouts per success
- It cannot be computed, because timed-out requests have no duration
* 6 / 10: every attempt belongs in the denominator
```

## 4 · Worked example: four calls with one timeout

This program injects a fake clock that records each call in `events`, then times four operations. The third one raises `TimeoutError`. Predict the slice of events from the third call onward, the counts and the successful durations, then press **Show example output**.

```runbox
# Worked example: four timed calls, one timeout
events = []
ticks = iter([0, 2_000_000, 5_000_000, 6_500_000, 9_000_000,
              20_000_000, 21_000_000])

def clock():
    events.append("clock")
    return next(ticks)

def measure(operation, clock):
    start = clock()
    value = operation()
    stop = clock()
    return value, stop - start

def read():
    events.append("read")
    return 3

def stuck():
    events.append("read")
    raise TimeoutError("branch feed")

durations, timeouts = [], 0
for operation in (read, read, stuck, read):
    try:
        value, ns = measure(operation, clock)
        durations.append(ns / 1_000_000)
    except TimeoutError:
        timeouts += 1
print(events[6:10])
print("attempts", len(durations) + timeouts, "timeouts", timeouts)
print("successful ms", durations)
```

```output
['clock', 'read', 'clock', 'read']
attempts 4 timeouts 1
successful ms [2.0, 1.5, 1.0]
```

The first two calls each use two ticks: 2,000,000 ns and 1,500,000 ns. The third call reads the clock at 9,000,000, then `stuck` raises before `stop = clock()` runs. That skipped line is why `events[6:10]` shows `clock`, `read` and then the fourth call's `clock` and `read`, with no second clock in between. The exception travels out of `measure`, so the caller's `except` is the right place to count the failure. The fourth call uses the next two ticks and takes 1.0 ms.

The report has four attempts, one timeout and three successful durations. If it listed only `[2.0, 1.5, 1.0]`, a reader that failed on the hardest request would look fast.

Now change the operations to `(stuck, read, read, read)` and predict the three durations before you run it. Remember that the timeout still uses up one tick.

## 5 · The timing boundary on one card

**Predict.**

```quiz
When `operation()` raises inside `measure`, which line does not run?
* `stop = clock()`
- `start = clock()`
- Both clock calls run, and the duration is zero
? No duration is returned.
```

| Term | Meaning today |
|---|---|
| latency | time from a named start event to a named stop event |
| `perf_counter_ns()` | integer nanoseconds; only differences mean anything |
| ns to ms | divide by `1_000_000` with `/` |
| injected clock | a function passed in, so tests choose the ticks |
| attempts | successes plus failures; the denominator of a failure rate |

The rule for the day: **Name the start and stop before you time anything, give both readers the same boundary, and count every attempt, not only the successes.**

**Independent practice** Write a clock that appends the word clock to a list before returning its next tick. Write an operation that appends read. Predict the event list and test it locally or trace it on paper. Now make the operation raise `TimeoutError`. Locate the skipped line and propose where the caller should count failures.

## 6 · Exit ticket

In two or three sentences: **Define the start and stop for measuring the complete sign update. Give one reason this duration could rise while reader latency stays constant.** Save your answer to `submissions/lesson_097_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`perf_counter_ns`](https://docs.python.org/3.12/library/time.html#time.perf_counter_ns) in the `time` module, together with `perf_counter` just above it. Note what the docs say about the reference point of the returned value and about time spent sleeping. Pairs with Sections 1 and 2.

**Coming up:** HW-036, time a reader call, is due **{date:homework-HW-036}, 11:59 p.m. CT**; its `timed_read` uses today's injected clock. On {date:class-L098}, continue with [Lesson 098: read the slow end of a sample](class_098.html).

Python 3.12 · perf_counter_ns | https://docs.python.org/3.12/library/time.html#time.perf_counter_ns
