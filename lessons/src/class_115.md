---
format: deep
prereq: Lesson 114 (verifying a mitigation), Lesson 092 (injecting a branch reader) and Lesson 106 (choosing when to retry).
recall-answer: `all()` on an empty iterable returns **`True`**, because no element failed the predicate. Meridian also required **exactly two** windows, so an empty sample or a single good window could not be called recovery.
recall-check: ["true", "two|2|empty|length|len|count"]
---
**What you'll be able to do after this lesson**

- State a fault-injection experiment as a prediction before you run it.
- Use `patch.object` to make one method raise `TimeoutError` inside a `with` block.
- Check three things: the public reply, the number of calls and restoration afterward.
- Tell an expected timeout apart from an unexpected exception, and keep them apart.
- Say what a mock that raises immediately cannot tell you about a real slow call.

**Recall · 2 minutes** In Lesson 114, what does `all()` return when it is given no windows at all? What extra condition stopped an empty sample, or one good window, from counting as recovery?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: reproduce the symptom

Last time Meridian saw a timeout shortly after changing its reader. Recall from Lesson 113 why that sequence alone did not establish the cause: one event following another is not evidence that the first caused the second, and another explanation may fit the same timeline.

Today you will deliberately trigger a timeout in an offline test, so the failure happens exactly when you choose. Then you will verify three things: the public response, the number of attempts and the restoration of ordinary behavior afterward. Everything uses a synthetic in-memory reader; no branch, visitor or live service is involved.

## 1 · Define a failure experiment

**Fault injection** introduces a controlled failure to learn how a system behaves. Like any experiment, it starts with a prediction you write down **before** you introduce the fault. Here the prediction has three parts:

- The service returns `"unknown"` when the reader times out once.
- The reader is called exactly **once**: there is no hidden retry.
- Normal operation is available again after the test.

A timeout tells you nothing about how many seats a branch has free. It provides no evidence that a branch is full, so `"unknown"` is the honest public reply.

Replace only the dependency that supplies the fault, which here is the reader's `free` method. If you replace the entire service, you bypass its error handler, and the handler is exactly the behavior under review. Keep the original reader available outside the test, and use a synthetic in-memory object throughout.

**Predict.**

```quiz
To test how `sign` handles a timeout, what should the test replace?
* Only the reader's `free` method, so `sign` and its handler still run
- The `sign` function itself, with one that returns `"unknown"`
- The whole service, with a fake that never calls the reader
```

```quiz
During the test, the reader raises `TimeoutError`. What does that say about the branch?
* Nothing about its capacity: the count was never read, so `"unknown"` is the honest reply
- The branch is full
- The branch has space, because the error came from the reader and not the branch
```

## 2 · Scope the replacement

Predict the sign before, during and after the replacement. Identify the line that actually invokes the failing operation.

```python
from unittest.mock import patch

class Reader:
    def free(self):
        return 3

def sign(reader):
    try:
        count = reader.free()
    except TimeoutError:
        return "unknown"
    return "space" if count else "full"

source = Reader()
print(sign(source))
with patch.object(source, "free", side_effect=TimeoutError()) as injected:
    print(sign(source), injected.call_count)
print(sign(source))
```

The first and last calls report `space`. The middle call reports `unknown` with one attempt. The line that invokes the failing operation is `count = reader.free()` inside `sign`.

Entering the `with` block replaces the method on **this instance**: `patch.object` puts a mock named `free` on `source`, and the `as` clause binds that mock to `injected`. Because `side_effect` is an exception, calling the mock raises it, and the mock still counts the call. Leaving the block restores the previous behavior; here `free` was found on the class, so the patch simply removes the instance attribute it added. The last observation checks that later tests will see the original source again.

**Predict.**

```quiz
What does the middle `print` show?
* `unknown 1`
- `unknown 0`, because the call failed
- `full 1`, because no count came back
```

```quiz
After the `with` block ends, what does `source.free()` run?
* The original `Reader.free`, which returns `3`
- The mock, which still raises `TimeoutError`
- Nothing: the patch deleted the method, so it raises `AttributeError`
```

## 3 · Check the wrong exception

Repeat the trace on paper with `side_effect=ValueError()`. `sign` catches only `TimeoutError`, so the `ValueError` escapes from `reader.free()`, out of `sign` and out of the `with` statement. The patch is still undone on the way out, because leaving a `with` block by an exception still runs its cleanup.

Catching every exception inside `sign` might make a programming defect look like a known outage: a bug would quietly turn into `"unknown"` signs that nobody investigates. A test should distinguish the expected timeout from an unexpected exception, and test cleanup should happen in either case.

**Predict.**

```quiz
With `side_effect=ValueError()`, what happens when the test calls `sign(source)`?
* `ValueError` escapes `sign`, and the patch is still removed when the `with` block exits
- `sign` returns `"unknown"`
- The error escapes and the patch stays in place, because cleanup never ran
```

```quiz
Why not change `sign` to use `except Exception:`?
* It would report programming defects as if they were known outages
- `except Exception` cannot catch `TimeoutError`
- It would make the reader be called twice
```

## 4 · Worked example: a small fault matrix

One loop runs three controlled cases against the same `sign`: a successful zero count, a timeout and an unexpected exception. For each it records the reply, or the exception that escaped, and the call count. The last line checks the normal path afterward and whether any patch was left on the instance. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: three controlled faults, then the normal path
from unittest.mock import patch

class Reader:
    def free(self):
        return 3

def sign(reader):
    try:
        count = reader.free()
    except TimeoutError:
        return "unknown"
    return "space" if count else "full"

source = Reader()
cases = [("zero", {"return_value": 0}),
         ("timeout", {"side_effect": TimeoutError()}),
         ("defect", {"side_effect": ValueError("bad count")})]
for name, fault in cases:
    try:
        with patch.object(source, "free", **fault) as injected:
            reply = sign(source)
    except ValueError as error:
        reply = "escaped " + type(error).__name__
    print(name, reply, injected.call_count)
print("after", sign(source), "free" in vars(source))
```

```output
zero full 1
timeout unknown 1
defect escaped ValueError 1
after space False
```

A zero count is a real answer, so `full` is correct there. The timeout becomes `unknown`, and the defect escapes as `ValueError` instead of hiding behind `unknown`. Each case made exactly one call. `injected` is bound when the block is entered, so its count is still readable after the exception. The final line shows the original reader is back and no mock was left on the instance.

Now add a fourth case, `("slow", {"side_effect": TimeoutError("waited 2 s")})`. Predict its line, and decide whether the run actually waited two seconds.

## 5 · Fault injection on one card

**Predict.**

```quiz
Which argument makes the patched `free` **raise** a timeout when called?
* `side_effect=TimeoutError()`
- `return_value=TimeoutError()`
- `TimeoutError()` passed as the third positional argument
```

| Piece | Code | What it checks |
|---|---|---|
| the prediction | written before the run | reply, call count and restoration |
| the scope | `with patch.object(source, "free", ...) as injected:` | only this method, only inside the block |
| the fault | `side_effect=TimeoutError()` | the call raises; it does not wait |
| the attempts | `injected.call_count` | no hidden retry |
| the cleanup | a normal call after the block | later tests see the real reader |

The rule for the day: **replace only the dependency that supplies the fault, predict the reply and the call count first, and prove the original is back afterward.**

**Independent practice** Write three `unittest` tests for `sign`, using a successful zero count, a timeout and an unexpected exception. For each, record the expected reply or exception and the required reader call count; use `assertRaises` for the exception case. Test the normal path after the exception. Then explain in a comment what this simulation leaves untested about a real slow call, such as how long the reader actually blocks.

## 6 · Exit ticket

In two or three sentences: **State the exact prediction the timeout experiment checks. Give one additional observation needed to investigate the incident's actual cause.** Save your answer to `submissions/lesson_115_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [`patch.object`](https://docs.python.org/3.12/library/unittest.mock.html#patch-object) in the `unittest.mock` documentation. Find how it is used as a context manager, and then read the `side_effect` description to see what happens when it is an exception. Pairs with Sections 2 and 4.

**Coming up:** HW-042, a timeout rehearsal, is due **{date:homework-HW-042}, 11:59 p.m. CT**; it uses today's fault matrix on a `display` function. On {date:class-L116}, continue with [Lesson 116: compare a candidate with a control](class_116.html).

Python 3.12 · patch.object | https://docs.python.org/3.12/library/unittest.mock.html#patch-object
