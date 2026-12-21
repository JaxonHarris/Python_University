---
format: deep
prereq: Lesson 092 (injecting a branch reader), Lesson 101 (tracing a waiting line) and Lesson 105 (deciding with incomplete evidence).
recall-answer: The smallest possible number of failures is **1**, the confirmed timeout, and the largest is **2**, if the missing ID 200 also failed. The missing record is an **evidence gap**, not a success: counting it as good would claim evidence we lack.
recall-check: ["\\b(1|one)\\b", "\\b(2|two)\\b"]
---
**What you'll be able to do after this lesson**

- Tell a read that is safe to repeat from a change that is not.
- Retry only the failure you know how to handle, and let every other error escape.
- Count the maximum calls one visitor request can cause, including retries in stacked layers.
- Estimate how retries add load to a reader that is already struggling.
- Test a retry with a scripted `Mock`, checking both the result and the call count.

**Recall · 2 minutes** In Lesson 105, the entry ledger listed IDs 1 to 200, ID 7 had a recorded timeout and ID 200 had no result at all. What are the smallest and largest possible numbers of failures, and how should the missing record be counted?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: one visitor, two attempts

A branch lookup at Meridian Library times out, then succeeds on a second try. The visitor sees one answer, but the branch reader received two calls. Recall the denominator for the visitor indicator from Lessons 103 and 104: it counts visitor requests, not internal attempts. How many calls did the reader receive for this one visitor?

Today you'll choose which failures deserve another attempt and verify a hard limit on calls. Keep two counts in mind all lesson: **visitor requests** and **reader calls**. A retry leaves the first number alone and raises the second.

## 1 · Identify a repeatable operation

Looking up a free-desk count changes no reservation. Repeating this read after a transient timeout may help, because the next call might reach the reader when it is less busy. The count could still change between attempts, so the second answer is the current one, not a copy of the first. By contrast, repeating a request to reserve a room could create a second booking if the first reply was lost: the room may already be booked even though no answer came back. Save that case for the next pack.

An invalid branch code will remain invalid when sent again unchanged, so a retry only doubles the work. **Retry only the failure you know how to handle.** Here that means a timeout on a read, and nothing else.

Count attempts carefully. One retry means up to **two** attempts including the first. If two layers each allow two attempts, a single visitor request can reach the underlying reader **four** times: each outer attempt calls an inner layer that may try twice. Retries multiply across layers; they don't add.

**Predict.**

```quiz
A policy allows one retry. What is the most reader calls one visitor lookup can make?
* Two: the first attempt plus one retry
- One: the retry replaces the first attempt
- Three: one call, one retry and one final check
```

```quiz
A lookup for branch code `ZZ9` fails because the code is invalid. Should a timeout-only policy try again?
- Yes: every failure deserves one more attempt
* No: the same request will fail the same way, so a retry only adds load
- Yes, but only after a pause
```

## 2 · Inspect the call count

Predict the two printed lines. Notice where the exception handler ends.

```python
from unittest.mock import Mock

def lookup(read):
    try:
        return read()
    except TimeoutError:
        return read()

source = Mock(side_effect=[TimeoutError(), 0, 4])
print(lookup(source), source.call_count)
print(lookup(source), source.call_count)
```

`Mock(side_effect=[...])` hands out the list items one per call: an exception instance is raised, and any other value is returned. The first `lookup` call meets `TimeoutError()`, so the `except` clause calls `read()` a second time and returns `0`. That zero is a valid answer: the branch is full. `call_count` is now `2`, so the first line is `0 2`. The next lookup succeeds immediately with `4`, and the second line is `4 3`, because `call_count` keeps counting across both lookups.

A second timeout inside the handler would **propagate** to the caller: the `try` statement protects only its own `try` body, not the code inside the handler. There is no loop, so there is no way to call a third time. This example isolates the attempt limit. It does not constrain elapsed time; that is Lesson 107's job.

**Predict.**

```quiz
The first lookup returns `0`. What does that zero mean?
- A failed lookup that should be retried
- The number of timeouts seen so far
* A successful answer
? The branch has no free desks.
```

```quiz
Suppose the script were `[TimeoutError(), TimeoutError(), 4]`. What would the first `lookup(source)` do?
* Raise `TimeoutError` to the caller after two calls
- Return `4` after three calls
- Loop until a call succeeds
```

## 3 · Estimate the load

For 100 visitor requests, suppose 15 first attempts time out. All 15 retry once and 12 recover. Count calls to the reader and requests with no successful answer. Then answer: what happens to reader demand if all 100 first attempts time out?

Explain how retrying at the busiest moment can make an overloaded queue worse. Think back to the waiting line in Lesson 101: if the reader is slow because work is arriving faster than it can be served, every retry is one more arrival in that same line.

**Predict.**

```quiz
With 100 visitors, 15 first-attempt timeouts and 12 successful retries, how many calls reach the reader, and how many visitors get no answer?
- 112 calls, and 3 visitors get no answer
* 115 calls, and 3 visitors get no answer
- 115 calls, and 15 visitors get no answer
```

```quiz
All 100 first attempts time out. With one retry each, what does the reader face?
- 100 calls, because retries replace the first attempts
- 101 calls, because only one retry runs at a time
* 200 calls, double the normal demand, at the moment it is already failing
```

## 4 · Worked example: four scripted visitors

This version puts the retry limit in a parameter. A `for` loop runs at most `retries + 1` attempts, retries only `TimeoutError` and re-raises the last timeout. Four visitors share one scripted reader. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: one retry limit, four scripted visitors
from unittest.mock import Mock

def lookup(read, retries=1):
    for attempt in range(retries + 1):
        try:
            return read()
        except TimeoutError:
            if attempt == retries:
                raise

script = [TimeoutError(), 3, TimeoutError(), TimeoutError(),
          0, ValueError("bad branch"), 5]
source = Mock(side_effect=script)
for visitor in range(1, 5):
    try:
        answer = lookup(source)
    except (TimeoutError, ValueError) as err:
        answer = type(err).__name__
    print(visitor, answer, source.call_count)
```

```output
1 3 2
2 TimeoutError 4
3 0 5
4 ValueError 6
```

Visitor 1 times out, then gets `3`: two calls. Visitor 2 times out twice; on the last allowed attempt the bare `raise` re-raises the timeout, so the caller sees `TimeoutError` after call 4. Visitor 3 gets `0` on the first try. Visitor 4 hits `ValueError`, which the `except TimeoutError` clause does not match, so it escapes after **one** call, and the spare `5` is never used. The calls total 6 for 4 visitors.

Now change `retries=1` to `retries=2` and predict all four lines before you run it. Watch which visitor consumes which scripted item.

## 5 · Retry limits on one card

**Predict.**

```quiz
Two layers each allow one retry. What is the maximum number of reader calls for one visitor request?
* Four: each of two outer attempts can make two inner calls
- Three: one call plus one retry in each layer
- Two: the layers share one retry
```

| Situation | Retry? | Why |
|---|---|---|
| Read times out | once, within the limit | a later call may succeed and nothing changes |
| Read returns `0` | no | zero is a successful answer |
| Invalid branch code | no | the same request fails the same way |
| Reservation reply lost | not without safeguards | the first attempt may already have booked |
| Retry limit `n` | up to `n + 1` calls | the first attempt comes before the retries |

The rule for the day: **retry only a failure you know is transient and safe to repeat, cap the number of attempts and count every attempt as load on the reader.**

**Independent practice** Write the failure tests. Use a mock that raises `ValueError` followed by a spare success. Check that the error escapes, with `assertRaises`, and that only one call was made. Then supply two timeouts followed by a success. Write the expected exception and call count. Explain why a test checking only a successful retry misses both defects.

## 6 · Exit ticket

In two or three sentences: **State a reason to retry, a reason to stop immediately and the maximum number of calls for one retry. Name one operation that needs further safeguards before repeating.** Save your answer to `submissions/lesson_106_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Handling exceptions](https://docs.python.org/3.12/tutorial/errors.html#handling-exceptions) in the Python tutorial. Find the sentence that says what happens when an exception does not match the named type in the `except` clause, and the example that re-raises with a bare `raise`. Pairs with Sections 2 and 4.

**Coming up:** HW-039, a second read, is due **{date:homework-HW-039}, 11:59 p.m. CT**; its retry rule builds on today's lesson. On {date:class-L107}, continue with [Lesson 107: share a deadline across attempts](class_107.html).

Python 3.12 · Handling exceptions | https://docs.python.org/3.12/tutorial/errors.html#handling-exceptions
