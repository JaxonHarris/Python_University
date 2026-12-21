---
format: deep
prereq: Lesson 101 (a FIFO waiting line with `deque`) and Lesson 102 (an explicit overflow policy with `Counter`).
recall-answer: A full `deque(maxlen=2)` accepts every `append`, and it silently **removes the oldest item at the left** to make room. The newcomer is never rejected and no event is recorded, so Lesson 102 checked `len(line) < 2` first and counted each refusal as a **rejection**.
recall-check: ["oldest|left|front|first", "reject|record|count|notice|silent"]
---
**What you'll be able to do after this lesson**

- Define a service level indicator (SLI) and a service level objective (SLO) in plain words.
- Count each visitor request exactly once, at entry, whatever happens to it afterward.
- Classify a request as good or bad using a correctness rule and an inclusive time limit.
- Explain why removing rejections and timeouts from the denominator inflates a success rate.
- Use `enumerate` with `start=1` to label requests by position.

**Recall · 2 minutes** In Lesson 102, what does `append` do to a `deque` created with `maxlen=2` when it already holds two items? Why did Meridian check the length of the line explicitly instead?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: how reliable is the sign?

Yesterday the queue rejected two requests. Neither reached the reader. If the reader reports perfect performance, what did the visitors see? Today you will define a service measure that includes every eligible request and classify a small window by hand.

The reader is the component that looks up a branch and answers. It can only log the requests it receives. A visitor who was turned away at the queue still asked a question and still got no useful answer, so a measure built only from the reader's log describes the reader, not the visitor's experience.

## 1 · Start at the visitor's request

A service level indicator, or SLI, is a measurement of service quality. A service level objective, or SLO, specifies the target for that indicator over a defined window. Meridian chooses the fraction of public lookups that return a correct result within 200 milliseconds. The internal target is at least 99.5 percent for each fixed reporting window. These are classroom choices.

Written as a fraction, the indicator is **good requests divided by eligible requests**. The numerator and the denominator must come from the same definition of eligibility, or the fraction answers no clear question.

Count each public request once at entry. Internal attempts to answer the same request share that request ID. Exclude maintenance probes by definition before collecting this sample. A valid answer saying the branch is full is a success. An unknown sign, wrong answer, rejection, timeout or late response is a bad outcome.

The limit is inclusive: a correct answer at exactly 200 milliseconds is good, and one at 201 milliseconds is bad. "Branch full" is bad news for the visitor, but it is a correct answer delivered on time, so the service did its job.

**Predict.**

```quiz
The queue rejects a public lookup before it reaches the reader. How does Meridian's indicator treat it?
* It is eligible and bad: it counts in the denominator but not in the good count
- It is excluded, because the reader never saw it
- It is good, because the queue followed its overflow policy
```

```quiz
A lookup returns a correct "branch full" sign in 150 milliseconds. How is it classified?
* Good: the answer is correct and arrived within 200 milliseconds
- Bad: the visitor cannot use the branch
- Excluded: a full branch is not a lookup result
```

## 2 · Keep failures in view

Assume each entry below represents one eligible request with a verified outcome. Predict the good request numbers. What if the filter removed rows without a duration first?

```python
outcomes = [("ok", 200), ("timeout", None), ("ok", 201),
            ("rejected", None), ("ok", 50)]
good = []
for number, (status, ms) in enumerate(outcomes, start=1):
    if status == "ok" and ms <= 200:
        good.append(number)
print(good, len(good), len(outcomes))
```

Requests 1 and 5 qualify. Two out of five is 40 percent. Short-circuit evaluation skips the duration comparison for the timeout and rejection. They still count in the denominator. Filtering them out would report two successes out of three.

`enumerate(outcomes, start=1)` yields pairs such as `(1, ("ok", 200))`, and the loop target `number, (status, ms)` unpacks the tuple inside the pair in the same step. Without `start=1`, the numbers would begin at 0 and no longer match how people label the requests. The `and` operator evaluates its right side only when the left side is true, so `None <= 200`, which would raise `TypeError`, never runs. The program prints `[1, 5] 2 5`.

**Predict.**

```quiz
Why does `ms <= 200` never raise an error for the timeout row?
* `status == "ok"` is false, so `and` skips the comparison
- Python treats `None` as zero in a comparison
- `enumerate` skips rows that contain `None`
```

```quiz
A filter first drops every row whose duration is `None`, then computes the rate. What does it report?
* 2 good out of 3, about 67 percent, hiding the timeout and the rejection
- 2 good out of 5, the same 40 percent
- 3 good out of 3, 100 percent
```

## 3 · Write the measurement rules

Draw columns for request ID, final result and elapsed milliseconds. Trace one lookup that succeeds after a second internal attempt. The visitor waited across both attempts. Decide where the timer starts and stops. Explain why counting the attempts as two separate visitor requests changes the question.

The timer starts when the request enters Meridian's public entry point and stops when the visitor receives the final answer. If the first attempt fails after 90 milliseconds and the second succeeds 80 milliseconds later, the table has **one** row: the request's ID, `ok` and 170 milliseconds. Two rows would turn a measure of visitor experience into a measure of internal attempts: the denominator would grow with every retry, and a request could count as both bad and good.

**Predict.**

```quiz
A lookup fails on its first internal attempt after 90 ms and succeeds on the second after another 80 ms. What goes in the table?
* One eligible request, good, 170 ms
- Two eligible requests: one bad at 90 ms and one good at 80 ms
- One eligible request, good, 80 ms
```

```quiz
A maintenance probe checks the reader every minute. Under today's definition, what happens to it?
* It is excluded by definition before the sample is collected
- It counts as a good request when it succeeds
- It counts in the denominator but never in the good count
```

## 4 · Worked example: one window, counted from entry

This version keeps the request ID, sums the time across internal attempts and returns the pair of counts instead of a rate. Predict all three lines, then press **Show example output**.

```runbox
# Worked example: good and eligible counts for one window
def counts(rows):
    good = 0
    for request_id, status, ms in rows:
        if status == "ok" and ms <= 200:
            good += 1
    return good, len(rows)

# One row per visitor request: (ID, final result, ms from entry to answer)
window = [
    ("R1", "ok", 200),         # correct "branch full" sign, on the boundary
    ("R2", "wrong", 1),        # fast but wrong
    ("R3", "ok", 201),         # correct but late
    ("R4", "rejected", None),  # turned away by the queue
    ("R5", "ok", 90 + 80),     # succeeded on the second internal attempt
]
good, eligible = counts(window)
print(good, eligible)
print(f"{good}/{eligible} = {good / eligible:.0%}" if eligible else "no requests")
print(counts([]))
```

```output
2 5
2/5 = 40%
(0, 0)
```

R1 and R5 are good. R2 is fast but wrong, R3 is correct but late and R4 never got an answer, and all three stay in the denominator. The function returns counts, not a percentage, so an empty window gives `(0, 0)` without dividing by zero. The caller decides what to do with no requests, and the conditional expression in the second `print` avoids the division in that case.

Now change R3's time from `201` to `200`, and add a sixth row, `("R6", "timeout", None)`. Predict all three lines before you run it.

## 5 · The indicator on one card

**Predict.**

```quiz
A window contains no eligible requests. What should `counts` report?
* `(0, 0)`, and the ratio is deferred
- `(0, 0)`, which means 100 percent
- `(0, 0)`, which means 0 percent
```

| Request | Eligible? | Good? |
|---|---|---|
| correct answer at 200 ms or less, including "branch full" | yes | yes |
| correct answer at 201 ms or more | yes | no |
| wrong or unknown answer, at any speed | yes | no |
| rejected at the queue, or timed out | yes | no |
| second internal attempt for the same request | no new request | judged once, on the final answer |
| maintenance probe | no, excluded by definition | — |

The rule for the day: **count each visitor request once, at entry, and keep every bad outcome in the denominator. Return counts, and divide only when there is something to divide by.**

**Independent practice** Write a function returning the pair of counts for good and eligible using the sample format. Add a wrong answer returned in one millisecond and a full branch returned correctly in 200 milliseconds. Check the boundary. For no requests, keep both counts at zero and defer any ratio calculation. Then add a second row with an ID that already appears, and decide whether your function should count it or report it.

## 6 · Exit ticket

In two or three sentences: **Define the denominator in one sentence. Explain why a reader-only log cannot establish the visitor-facing target.** Save your answer to `submissions/lesson_103_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`enumerate`](https://docs.python.org/3.12/library/functions.html#enumerate) in the built-in functions. Find the `start` parameter and the equivalent generator shown in the entry. Pairs with Sections 2 and 4.

**Coming up:** HW-037, the backlog trace, is due **{date:homework-HW-037}, 11:59 p.m. CT**. HW-038, budget arithmetic, is due **{date:homework-HW-038}, 11:59 p.m. CT**. On {date:class-L104}, turn the 99.5 percent target into whole events with [Lesson 104: compute an error budget](class_104.html).

Python 3.12 · Enumerating items | https://docs.python.org/3.12/library/functions.html#enumerate
