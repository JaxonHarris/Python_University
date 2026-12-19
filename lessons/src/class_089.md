---
format: deep
prereq: Lesson 088 (WSGI and ASGI gateway contracts), Lesson 087 (limit concurrent tasks) and Lesson 085 (threads, locks and queues).
recall-answer: WSGI calls `app(environ, start_response)` and the app returns an iterable of **byte strings**. ASGI calls `await app(scope, receive, send)`. A body event with `more_body=True` **promises another body event**, so a start plus that one body is **not** a complete response.
recall-check: ["environ|start_response|scope|receive|send", "no|not|incomplete|promise|more|another|further"]
---
**What you'll be able to do after this lesson**

- Explain why one shared variable, or thread-local storage, can mix up two async requests on the same thread.
- Bind a request ID with a `ContextVar`, keep the token, and restore the caller's value in `finally`.
- Predict what each task and the caller see after `gather` and after a direct `await`.
- Recognize when a blocking call belongs in an async driver or a bounded worker, and what `asyncio.to_thread` carries along.
- Tell a Pydantic request model, a dependency provider and the handler's own rule apart.

**Recall · 2 minutes** In Lesson 088, what are the arguments of a WSGI application, and of an ASGI application? A caller receives a start event and one body event with `more_body=True`, then nothing. Is the response complete?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: two branches, one log line

The Hill and Lake branches ask Meridian's status endpoint for a report at the same moment. Each request gets an opaque ID, `R1` and `R2`, and every log line should carry the ID of the request that wrote it. One morning, a log line from Hill carries Lake's ID. The code kept "the current request ID" in one shared variable, and Lake's request overwrote it while Hill's was still waiting.

Recall from Lesson 087 where an event loop can switch tasks: only at an `await` that actually suspends. Today you'll keep a request ID attached to the right request through an `await`, and restore the caller's previous value on the way out, even when the request fails.

## 1 · Locate the boundary

**Middleware** wraps an application. It receives the same call the server would make, so it can establish context **before** calling the app, look at or change response events **while** the app runs, and clean up **afterward**. A request identifier should be **opaque** (it means nothing on its own) and free of personal information: never a patron's name or card number. Our examples use fixed synthetic IDs from a trusted test harness.

Where should the middleware keep the ID so that code deep inside the handler, such as a logging helper, can read it without passing it through every call?

- A **global variable** is shared by everything. Two requests in flight overwrite each other.
- **Thread-local storage**, `threading.local()`, gives each **thread** its own attributes. But one event loop runs many tasks on **one** thread, so the tasks still share one slot.
- A **`ContextVar`** holds a value in the **active context**. An asyncio task normally receives a **copy** of the current context when it is created, so each task can set its own value without disturbing the others.

Watch the thread-local version go wrong. Each request stores its ID, yields to the loop once, and then logs:

```runbox
# One shared thread-local slot versus a ContextVar, two requests on one loop
import asyncio
import threading
from contextvars import ContextVar

slot = threading.local()
request_id = ContextVar("request_id", default="outside")

async def with_local(code):
    slot.rid = code
    await asyncio.sleep(0)            # the loop may switch tasks here
    return f"{code} logged {slot.rid}"

async def with_var(code):
    request_id.set(code)              # each task has its own context copy
    await asyncio.sleep(0)
    return f"{code} logged {request_id.get()}"

async def main():
    print(await asyncio.gather(with_local("R1"), with_local("R2")))
    print(await asyncio.gather(with_var("R1"), with_var("R2")))
    print(threading.current_thread().name, request_id.get())

asyncio.run(main())
```

```output
['R1 logged R2', 'R2 logged R2']
['R1 logged R1', 'R2 logged R2']
MainThread outside
```

With `threading.local`, both tasks ran on `MainThread` and shared `slot.rid`: R2 stored its ID while R1 was suspended, so R1 logged `R2`. With the `ContextVar`, each task set the value in its **own** context copy, so each logged its own ID, and the main task, whose context was never changed, still sees `outside`.

Prefer **immutable** values, such as a string ID. Copying a context copies the bindings, not the objects: if two tasks were bound to the same list, appending to it in one task would show in the other.

**Predict.**

```quiz
Two requests run as tasks on one event loop, and each stores its ID in a `threading.local()` object. Why can one log the other's ID?
- Thread-local storage is cleared whenever a task awaits
* Both tasks run on the same thread, so they share the same thread-local slot
- `threading.local()` only works inside `asyncio.to_thread`
```

```quiz
A task created by `asyncio.gather` calls `request_id.set("R1")`. What does the task that called `gather` see afterwards?
- `"R1"`, because all tasks share one context
- Whichever ID was set last by any task
* Its own earlier value: the child set the ID in its own copy of the context
```

## 2 · Restore an earlier value

`request_id.set(code)` changes the value and **returns a token**, a record of the binding that was there before. `request_id.reset(token)` puts that earlier binding back. Putting the reset in `finally` means it runs whether the code inside `try` returns normally or raises.

Predict both printed lines, including the final value seen by `main`. The handler deliberately yields control with `asyncio.sleep(0)` before reading the ID, which gives the other request a chance to run in between.

```python
import asyncio
from contextvars import ContextVar
request_id = ContextVar("request_id", default="outside")
async def handle(code):
    token = request_id.set(code)
    try:
        await asyncio.sleep(0)
        return request_id.get()
    finally:
        request_id.reset(token)
async def main():
    answers = await asyncio.gather(handle("R1"), handle("R2"))
    print(answers, request_id.get())
    print(await handle("R3"), request_id.get())
asyncio.run(main())
```

The first line prints `['R1', 'R2'] outside`. `gather` runs each `handle` as its own task with its own context copy, so each one reads back its own ID after the switch, and `gather` returns the results in **argument order**, not finishing order. The main task never set anything, so it still sees `outside`.

The second line prints `R3 outside`. This time `handle("R3")` is awaited **directly**, so it runs inside the caller's own task and context, with no copy. The `set` really did change `main`'s value to `R3`; only the `reset` in `finally` restored `outside`. That's why the direct call matters: a test that only runs handlers as child tasks would pass even with the reset deleted, because the copies hide the leak.

```runbox
# A direct await without reset leaks into the caller; reset fixes it
import asyncio
from contextvars import ContextVar

request_id = ContextVar("request_id", default="outside")

async def leaky(code):
    request_id.set(code)
    return request_id.get()

async def tidy(code):
    token = request_id.set(code)
    try:
        return request_id.get()
    finally:
        request_id.reset(token)

async def main():
    await asyncio.gather(leaky("R1"))
    print("after child task:", request_id.get())
    await leaky("R2")
    print("after direct await:", request_id.get())
    request_id.set("outside")
    await tidy("R3")
    print("after tidy:", request_id.get())

asyncio.run(main())
```

```output
after child task: outside
after direct await: R2
after tidy: outside
```

`leaky` never resets. As a child task its change vanished with the task's copy, but awaited directly it left `R2` behind in `main`, where the next log line would wrongly carry it. The line `request_id.set("outside")` only cleans up after the demonstration; `tidy` needs no such help.

**Predict.**

```quiz
Delete `request_id.reset(token)` from `handle` and run the original example again. What does the second line print?
- `R3 outside`
* `R3 R3`
- `outside outside`
```

```quiz
A middleware layer sets the ID, then the application raises. Why keep the token and reset it in `finally`?
- The token is needed to read the value back with `get`
- `finally` makes the exception disappear
* The token records the previous binding, and `finally` restores it even when the request fails
```

```quiz
A handler awaited directly calls `request_id.set("R3")` and returns without resetting. What does the caller's next `request_id.get()` return?
- `"outside"`: the handler's context copy was thrown away
* `"R3"`: a direct await runs in the caller's own context
- It raises `LookupError` because the token was never used
```

## 3 · Put work in the right place

Writing `async def` does not make the code inside it cooperative. A **synchronous** database driver still blocks: while its query runs, the event loop cannot switch to any other task, as you saw in Lesson 088. Two better designs:

- Use a suitable **asynchronous driver**, whose queries are awaited, so the loop can run other requests while each one waits.
- Move appropriate blocking I/O to a **bounded worker arrangement**, such as `await asyncio.to_thread(query)`, which runs the call in a worker thread while the loop stays free. `asyncio.to_thread` also **carries the current context** into the worker, so `request_id.get()` there sees the request's ID.

Before moving an operation into threads, check the driver's rules. Some connections must only be used by the thread that opened them, and every extra concurrent query can hold another database connection, so the number of workers must fit the **connection budget**.

Now estimate. Each request waits for one 40-millisecond synchronous query on a single loop. Five such queries, called directly, occupy about 5 × 40 = **200 milliseconds** of loop time, one after another. During that time **any** request on the loop is delayed, even an unrelated status check that needs no database at all. Declaring the handler `async` changes nothing: the wait is inside the synchronous call, and there is no `await` for the loop to switch at.

**Predict.**

```quiz
A blocking 40 ms query runs directly inside an `async def` handler. Which fix actually frees the loop while the query waits?
- Adding `await asyncio.sleep(0)` just before the query
* Awaiting an async driver's query, or running the call with `await asyncio.to_thread(...)` within the connection budget
- Declaring the helper function that runs the query `async def` as well
```

## 4 · Worked example: a context that survives failure

Here a small `with_id` wrapper plays the middleware. It binds an ID, awaits the application and restores the token in `finally`. `good` hands its blocking lookup to a worker thread; `broken` raises. Every log line records the ID it saw. Predict all six lines, then press **Show example output**.

```runbox
# Worked example: bind an ID, hand work to a thread, survive a failure
import asyncio
import threading
from contextvars import ContextVar

request_id = ContextVar("request_id", default="outside")
log = []

def note(message):
    log.append(f"[{request_id.get()}] {message}")

async def with_id(code, app):
    token = request_id.set(code)
    try:
        return await app()
    finally:
        request_id.reset(token)

def lookup():                         # blocking stand-in for a sync driver
    where = "main" if threading.current_thread() is threading.main_thread() else "worker"
    note(f"lookup on {where} thread")
    return "open"

async def good():
    note("start")
    return await asyncio.to_thread(lookup)

async def broken():
    note("start")
    raise LookupError("catalog down")

async def main():
    print(await with_id("R1", good))
    try:
        await with_id("R2", broken)
    except LookupError as error:
        print("error:", error)
    print("caller sees:", request_id.get())
    print(*log, sep="\n")

asyncio.run(main())
```

```output
open
error: catalog down
caller sees: outside
[R1] start
[R1] lookup on worker thread
[R2] start
```

`R1`'s lookup ran on a **worker** thread and still logged `[R1]`, because `to_thread` copied the context. `R2`'s application raised `LookupError`; `with_id` did not catch it, but its `finally` ran first and reset the ID, so the error reached `main` with the caller's value restored, and `caller sees: outside`. The middleware **lets the error propagate**: hiding it would turn a failed request into a silent one.

Now delete the `try` and `finally` lines in `with_id` (keep the reset after the `await`), and predict the `caller sees` line before you run it. A failure-path test like this is exactly what exposes an ID left in the caller's context.

### Wrap the application, on paper

A real ASGI middleware also changes the response. Sketch a wrapper that receives an HTTP `scope` and an application. It establishes a trusted ID, then wraps `send` so that only the `http.response.start` event gets a new request header; body events pass through untouched. **Copy** the event and its header list before changing them, because the application may reuse its own objects. Restore the token in `finally` even if the application raises. The Pack 30 lab asks you to write this.

On paper, also separate three decisions in a FastAPI handler:

- A **Pydantic request model**, a class built on `BaseModel`, describes the accepted fields. FastAPI uses it to validate the request body and convert values under the model's configuration, rejecting a body that doesn't fit.
- A **dependency provider**, declared with `Depends`, supplies a service the handler needs, such as a catalog reader or repository.
- The **handler** applies the business rule.

A correctly shaped request still needs an **authorization** decision: a valid `branch` field says nothing about whether this caller may read that branch.

## 5 · Request context on one card

**Predict.**

```quiz
In a FastAPI handler, which part supplies a catalog reader to the handler?
- The Pydantic request model
- The ContextVar holding the request ID
* A dependency provider declared with `Depends`
```

| Tool | What it does here |
|---|---|
| `threading.local()` | one slot per **thread**; tasks on one loop share it |
| `ContextVar("request_id", default=...)` | a value in the active context; each task starts with a copy |
| `token = var.set(value)` | sets the value and records the previous binding |
| `var.reset(token)` in `finally` | restores that binding, on success or failure |
| direct `await handler()` | runs in the **caller's** context: leaks show here |
| `await asyncio.to_thread(call)` | runs a blocking call in a worker, carrying the context |

The rule for the day: **Bind a request ID with a `ContextVar`, keep the token, and reset it in `finally`. Test the direct-await path and the failure path, because child tasks hide leaks.**

**Independent practice** Write `handle_all(codes)` that runs one `handle` per code with `gather` and returns the results, then a second version that awaits each `handle` directly in a loop. Write three assertions: the results are in argument order, the caller sees `outside` afterwards in both versions, and the caller still sees `outside` after a handler that raises. Then remove the reset and see which assertion catches it.

## 6 · Exit ticket

In two or three sentences: **Explain why thread-local storage alone cannot distinguish the two tasks in today's example. Give one failure-path test that would expose an ID left in the caller's context.** Save your answer to `submissions/lesson_089_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [ContextVar.reset](https://docs.python.org/3.12/library/contextvars.html#contextvars.ContextVar.reset) in the `contextvars` documentation. Read `set`, `reset` and the `Token` object, then the section on asyncio support near the end of the page. Pairs with Sections 1 and 2.

**Coming up:** HW-033, response envelope checks, is due **{date:homework-HW-033}, 11:59 p.m. CT**. On {date:class-L090}, continue with [Lesson 090: budget for service visibility](class_090.html).

Python 3.12 · ContextVar.reset | https://docs.python.org/3.12/library/contextvars.html#contextvars.ContextVar.reset
