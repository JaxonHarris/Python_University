---
format: deep
prereq: Lesson 059 (JSON contracts and state), Lesson 058 (HTTP methods and resources), Lesson 038 (exception order and cleanup) and Lesson 035 (repeatable tests with `unittest`).
recall-answer: It gets **422** and the count stays the same. `json.loads` turns `true` into Python's `True`, and **`bool` is a subclass of `int`**, so `isinstance(True, int)` is `True` and would let it through. `type(count) is not int` rejects it.
recall-check: ["422|bool|subclass|reject|exact"]
---
**What you'll be able to do after this lesson**

- Follow a log event through a logger's level, a handler's level and a formatter.
- Predict which events reach a destination when the logger and the handler have different thresholds.
- Explain how propagation sends an event to ancestor handlers, and why that can duplicate lines.
- Test the level and message of each event with `assertLogs`, and check formatting separately.
- Decide which details belong in a routine log, and which to leave out.

**Recall · 2 minutes** In Lesson 059, what status does `{"copies":true}` get, and why would an `isinstance(count, int)` check let it through?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: count the rejections

A clerk sees a 422 response from Lesson 059's update endpoint. A maintainer wants to know how often validation fails each day. The service could record every request body, but a body may hold details nobody needs to keep, and it isn't needed to count failures.

Meridian decides to record only the **operation name** and the **status**. Today you'll route those events through Python's `logging` module into memory, and test their **severity**, their **message** and their **formatting** as three separate facts.

## 1 · Follow an event

A **logger** is the object your code calls, such as `logging.getLogger("meridian.books")`. Each call creates an event, a `LogRecord`, at one of five standard levels:

- **DEBUG** (10): diagnostic detail for a developer,
- **INFO** (20): confirmation that things work as expected,
- **WARNING** (30): something unexpected, or a concern,
- **ERROR** (40): an operation failed,
- **CRITICAL** (50): a serious failure.

An event passes two gates. First, the logger's **effective level**: its own level, or if that isn't set, the nearest ancestor's. A logger set to INFO drops DEBUG events at once. Second, each **handler** chooses a destination, such as a stream or a file, and can set its own, separate threshold. Finally, a handler's **formatter** turns the record into text, using fields such as `%(levelname)s`, `%(name)s` and `%(message)s`.

Notice how the examples pass values: `log.info("update %d", 204)`, not an f-string. The record keeps the template and the arguments separately, and `record.getMessage()` merges them only when the text is needed.

**Predict.**

```quiz
A logger is set to INFO and has one handler set to WARNING. Which of DEBUG, INFO and ERROR reach the handler's destination?
* ERROR only
- INFO and ERROR
- All three
```

```quiz
Which part decides that a record appears as `WARNING meridian.books update 422`?
* The handler's formatter
- The logger's level
- The handler's level
```

## 2 · Predict the captured lines

Meridian records an operation name and a status only. Run this listing as a **fresh** script: handlers stay attached to a logger for the rest of the process. Which events reach the stream? What does the test capture separately?

```python
import io
import logging
import unittest
log = logging.getLogger("meridian.books")
log.setLevel(logging.INFO)
log.propagate = False
stream = io.StringIO()
sink = logging.StreamHandler(stream)
sink.setLevel(logging.WARNING)
sink.setFormatter(logging.Formatter("%(levelname)s %(name)s %(message)s"))
log.addHandler(sink)
try:
    log.debug("start")
    log.info("update %d", 204)
    log.warning("update %d", 422)
    print(stream.getvalue().strip())
    with unittest.TestCase().assertLogs(log, level="INFO") as captured:
        log.info("update %d", 204)
    print(captured.records[0].getMessage())
finally:
    log.removeHandler(sink)
    sink.close()
```

It prints two lines: `WARNING meridian.books update 422` and `update 204`. The logger is set to INFO, so it drops `start` at the first gate. `update 204` passes the logger, but the handler's threshold is WARNING, so the stream never sees it. Only the warning reaches the stream, formatted by the handler's formatter. `io.StringIO` is an in-memory text file, so `getvalue()` returns everything written to it.

Inside `assertLogs`, the test captures the INFO event with a **temporary** handler. For the duration of the `with` block, `assertLogs` replaces the logger's handlers with its own capturing handler and sets the level you asked for. That's how it catches an INFO record that our stream would never show. `captured.records` holds the `LogRecord` objects, and `getMessage()` merges the template with `204`. If no event at INFO or above happened in the block, `assertLogs` would fail the test.

So the listing checks two different things. Inspect the **captured record** to test the event: its level and its message. Inspect the **stream** separately to verify the formatting your configured handler produces. The `finally` block removes and closes the handler, even if something above fails.

**Predict.**

```quiz
Why is `update 204` missing from the stream's output?
* It passes the logger's INFO level, but the handler's WARNING threshold drops it
- The logger is set to WARNING
- `assertLogs` removed it from the stream
```

```quiz
What does `captured.records[0].levelname` contain?
* `'INFO'`
- `'WARNING'`
- `'DEBUG'`
```

## 3 · Trace propagation

Logger names form a **hierarchy** separated by dots: `meridian` is the parent of `meridian.books`, and the root logger is above them all. When `propagate` is `True`, which is the default, an event that a logger accepts is also passed to the handlers of each ancestor, all the way to the root.

Two details surprise people. The **levels** of ancestor loggers are not applied again during propagation: if `meridian` is set to ERROR, its handler still receives a WARNING from `meridian.books`. The **handler** levels still matter, because each handler checks its own threshold.

That's how duplicate lines appear. A developer attaches a handler to `meridian.books` and another to `meridian`, both writing to the same file, and every event shows up twice. To diagnose it, list `logger.handlers` for the logger and each ancestor. To fix it, keep one handler in the hierarchy, usually near the top, or set `propagate = False` on the child. The listing in Section 2 disables propagation to isolate its stream.

**Predict.**

```quiz
`meridian` is set to ERROR and has a handler with no level. `meridian.books` is set to INFO, propagates, and logs a WARNING. Does `meridian`'s handler receive it?
* Yes: ancestor logger levels aren't reapplied during propagation
- No: `meridian`'s ERROR level blocks it
- Only if the child has no handler
```

```quiz
A child and its parent each have a handler on the same stream, and one warning appears twice. Which change gives one line?
* Set `propagate = False` on the child, or remove one of the two handlers
- Set the parent's level to CRITICAL
- Call `log.warning` only once per function
```

## 4 · Worked example: propagation, then a reporting rule

The first part attaches a tagged handler to `meridian` and to `meridian.books`, both writing to one stream, and logs the same warning before and after turning propagation off. The second part tests a reporting rule: 204 is routine, so it's INFO, and 422 is a concern, so it's WARNING. `careless` is a copy where someone replaced the warning with info. Predict all six lines, then press **Show example output**.

```runbox
# Worked example: propagation, then testing a reporting rule
import io
import logging
import unittest

stream = io.StringIO()
def handler_for(tag):
    handler = logging.StreamHandler(stream)
    handler.setFormatter(logging.Formatter(tag + " %(levelname)s %(name)s %(message)s"))
    return handler

parent = logging.getLogger("meridian")
parent.setLevel(logging.ERROR)
parent.addHandler(handler_for("[parent]"))
child = logging.getLogger("meridian.books")
child.setLevel(logging.INFO)
child.addHandler(handler_for("[child]"))

child.warning("update %d", 422)
child.propagate = False
child.warning("update %d", 422)
print(stream.getvalue(), end="")

def report(log, status):
    if status == 204:
        log.info("update %d", status)
    else:
        log.warning("update %d", status)

def careless(log, status):
    log.info("update %d", status)

test = unittest.TestCase()
for helper in [report, careless]:
    with test.assertLogs(child, level="INFO") as captured:
        helper(child, 204)
        helper(child, 422)
    print(helper.__name__, len(captured.records), captured.output)
print(len(stream.getvalue().splitlines()), child.propagate)
```

```output
[child] WARNING meridian.books update 422
[parent] WARNING meridian.books update 422
[child] WARNING meridian.books update 422
report 2 ['INFO:meridian.books:update 204', 'WARNING:meridian.books:update 422']
careless 2 ['INFO:meridian.books:update 204', 'INFO:meridian.books:update 422']
3 False
```

The first warning appears **twice**: once from the child's handler, and once from the parent's, even though the parent's level is ERROR. After `propagate = False`, the second warning appears only once.

Both helpers produce **two** records, so a test that only counted records would pass `careless`. `captured.output` lists each record as `LEVEL:name:message`, in order, and there the difference is plain: the 422 is INFO instead of WARNING. A good test asserts the ordered level names and messages, such as `self.assertEqual(captured.output, [...])`.

The last line shows that the stream still holds only the three lines from the first part. During `assertLogs`, the child's own handler was swapped out, so nothing reached the stream, and afterward `assertLogs` restored the handler and `propagate` as they were. Now set the child's handler to WARNING with `child.handlers[0].setLevel(logging.WARNING)` before the first warning, and predict whether the output changes.

## 5 · Logging on one card

**Predict.**

```quiz
A successful `assertLogs` check shows the right level and message. What can it still miss?
* A mistake in the configured handler's formatter, because `assertLogs` uses its own handler
- Whether the event happened at all
- The order of the events
```

| Piece | Decides | Check it with |
|---|---|---|
| logger level | which events are created and passed on | `assertLogs` at that level |
| handler level | which events reach that destination | the destination's contents |
| formatter | how a record becomes text | an exact string from an in-memory stream |
| `propagate` | whether ancestors' handlers also receive it | count the lines in a shared stream |
| `assertLogs` | captures records with a temporary handler | `captured.records`, `captured.output` |

The rule for the day: **test the event and the output as separate facts. `assertLogs` checks what was logged; only the real handler's destination shows how it looks. Log the operation and the status, not the request body.**

**Independent practice** Write a helper that receives a logger and a status, and emits INFO for 204 and WARNING for 422. In a `unittest.TestCase`, capture both calls in one `assertLogs` block at INFO, and assert the ordered level names and messages from `captured.records`. Then add a second test that attaches a `StreamHandler` with an `io.StringIO` and checks the exact formatted text. In a scratch copy, replace the warning with info, and explain why a check on `len(captured.records)` alone misses the error.

## 6 · Exit ticket

In two or three sentences: **Why can an INFO event pass the logger and still be absent from a stream? Name one field to include in a routine log and one to leave out, and say why.** Save your answer to `submissions/lesson_060_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`Logger.propagate`](https://docs.python.org/3/library/logging.html#logging.Logger.propagate) in the `logging` documentation, then the entry for [`assertLogs`](https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertLogs) in `unittest`. Find the note about ancestor levels, and what `assertLogs` returns as its context manager. Pairs with Sections 2 and 3.

**Coming up:** HW-023, the read-only catalog, is due **{date:homework-HW-023}, 11:59 p.m. CT**. The Pack 20 lab, Meridian stock updates with validation, preserved state and tested logging, and the Pack 20 quiz are on **{date:lab-Week-20}**. Pack 21 starts on {date:class-L061} with [Lesson 061: branches and release history](../week_21/class_061.html).

Python Standard Library · Logging facility | https://docs.python.org/3/library/logging.html#logging.Logger.propagate
