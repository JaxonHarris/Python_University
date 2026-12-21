---
format: deep
prereq: Lesson 086 (processes and pipes), Lesson 085 (threads, locks and queues) and Lesson 071 (reading the failure path).
recall-answer: Four messages for four batches is **not** enough: `B3` arrived twice and `B4` never arrived, so the duplicate hid the **missing** batch. Only checking the batch **IDs** against the expected list exposes it, and the decision is **hold**.
recall-check: ["hold|not complete|incomplete|no\\b|missing|B4", "id|duplicate|twice|B3|count"]
---
**What you'll be able to do after this lesson**

- Tell a coroutine object, a task and the event loop apart.
- Say where a task can give way to another, and what a long synchronous loop does to everyone else.
- Cap the number of active operations with `asyncio.Semaphore`.
- Predict the order of `gather` results, with and without `return_exceptions=True`.
- Separate a concurrency cap, a rate limit and a deadline, and say what a timeout does **not** prove.

**Recall · 2 minutes** In Lesson 086, four batches were expected and four messages arrived, but `B3` came twice. Was the run complete, and why does counting messages miss the problem?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: three branches, mostly waiting

The status desk asks three simulated branches for their status. Almost all the time would be spent **waiting** for replies, not computing. Lesson 085 said threads can overlap waits; Lesson 086 said processes are for CPU-heavy work. Today's third tool is an **event loop**: one thread that runs many waiting tasks, switching between them only at points you mark.

You'll schedule coroutines, limit how many are active at once, keep results in request order, and separate three different kinds of limit.

## 1 · Yield control deliberately

Calling an `async def` function does **not** run its body. It produces a **coroutine object**, a paused computation. Something must drive it:

- `await coro` runs it inside the current task, and the caller resumes when it finishes.
- `asyncio.create_task(coro)` wraps it in a **task** and schedules it on the event loop. It starts the next time the current task gives way.
- The **event loop** runs one task at a time. At an `await` that suspends, such as `await asyncio.sleep(0)`, the loop can switch to another task that is ready.

Awaiting something that is already finished need not suspend at all. And a long **synchronous** loop, with no `await` inside, keeps the loop busy: every other task waits until it ends. `async def` does not make blocking code cooperative.

In a standalone script, `asyncio.run(main())` creates a loop, runs `main` to completion and closes the loop. In a notebook that already runs a loop, write `await main()` instead; `asyncio.run` there raises `RuntimeError`. Our examples use no network: `asyncio.sleep(0)` stands in for a reply, giving other tasks one chance to run.

```runbox
# Calling an async function makes a coroutine; tasks take turns at each await
import asyncio

async def lookup(code):
    print("start", code)
    await asyncio.sleep(0)
    print("end  ", code)
    return code.lower()

async def main():
    pending = lookup("WEST")
    print(type(pending).__name__)
    pending.close()                      # never run; close it to tidy up
    east = asyncio.create_task(lookup("EAST"))
    bay = asyncio.create_task(lookup("BAY"))
    print("two tasks scheduled")
    print(await east, await bay)

asyncio.run(main())
```

```output
coroutine
two tasks scheduled
start EAST
start BAY
end   EAST
end   BAY
east bay
```

`lookup("WEST")` printed nothing: the body never ran, so the example closes the coroutine. The two tasks did not start at `create_task`; they started when `main` reached `await east` and gave way. Each task then paused at its `sleep(0)`, which is why both `start` lines come before either `end` line.

**Predict.**

```quiz
What does `lookup("WEST")` do on its own, without `await` or `create_task`?
* Returns a coroutine object
- Runs the body at once and returns `"west"`
- Schedules the body to run on the next pass of the loop
? The body has not started.
```

```quiz
One task runs a pure Python loop for two seconds with no `await` inside. What happens to the other tasks on the same loop?
- They run in parallel on other cores
* They wait
- The loop pauses the long task every few milliseconds to share time
? The loop can switch only when the running task gives way.
```

## 2 · Bound the active work

Predict the returned list before you read on. The semaphore has **two** permits. The input repeats `WEST` on purpose: the caller sent three requests and needs three answers.

```python
import asyncio
async def lookup(code, gate):
    async with gate:
        await asyncio.sleep(0)
        return code.lower()
async def main():
    gate = asyncio.Semaphore(2)
    tasks = [asyncio.create_task(lookup(code, gate))
             for code in ("WEST", "EAST", "WEST")]
    results = await asyncio.wait_for(asyncio.gather(*tasks), timeout=2)
    print(results)
asyncio.run(main())
```

It prints `['west', 'east', 'west']`. `gather` returns results in the order of its **arguments**, whatever order the tasks finish in, and it keeps the repeated `west`: it is not a set. `async with gate:` takes a permit on entry and returns it on exit, even if the body raises, so at most **two** tasks are inside the block at once. The third waits at `async with` until a permit comes back.

Notice what the semaphore does **not** limit. All three tasks were created at once, so a semaphore bounds the work **in progress**, not the number of tasks waiting for a permit. With 10,000 requests you would still hold 10,000 waiting tasks in memory.

**Predict.**

```quiz
Three tasks are passed to `gather` and finish in reverse order. How are the results arranged?
- In finishing order: the last argument's result first
- In an arbitrary order, so sort them before use
* In argument order, whatever order the tasks finished in
```

```quiz
With `Semaphore(2)` and the three tasks above, how many tasks can be inside `async with gate:` at the same moment?
* Two; the third waits at `async with` for a permit
- Three: the semaphore only limits how many tasks are created
- One: a semaphore is a lock
```

## 3 · Separate three limits

Three different rules are easy to mix up:

| Limit | What it restricts | Tool |
|---|---|---|
| concurrency cap | how many operations are **active** at once | `asyncio.Semaphore(2)` |
| rate limit | how many operations **start** per unit of time | a clock-based rule, such as a token bucket |
| deadline | how long the **caller** is willing to wait | `asyncio.wait_for(..., timeout=2)` or `asyncio.timeout(2)` |

Two permits can still allow **many** short requests in one second: if each lookup takes 50 milliseconds, two lanes start about 40 lookups per second. A rule like "at most five starts per second" needs a clock, not a permit count.

In the example, `wait_for` wraps the **whole** `gather`. On timeout it cancels the awaited work, **waits for the cancellation to finish**, then raises `TimeoutError`. Cleanup code in `finally` blocks runs during that cancellation, so the elapsed time can exceed the nominal limit. Release resources in `finally` or with `async with`, so a cancelled task still gives its permit back.

A timeout ends the caller's **waiting**. It does not undo work the other side has already accepted:

```runbox
# A deadline around remote work: the caller stops waiting, the work may be done
import asyncio

ledger = []

async def remote_renewal(code):
    ledger.append(code)                  # the far side accepts the request
    await asyncio.sleep(0.05)            # ...and is slow to reply
    return "renewed " + code

async def main():
    try:
        print(await asyncio.wait_for(remote_renewal("K7"), timeout=0.01))
    except TimeoutError:
        print("caller gave up waiting")
    print("ledger:", ledger)

asyncio.run(main())
```

```output
caller gave up waiting
ledger: ['K7']
```

The renewal was recorded before the caller gave up. Retrying blindly could renew `K7` twice. Before a retry, check the operation's state, or use a documented **idempotency** mechanism, such as a request ID the far side recognises, so a repeat has no second effect.

**Predict.**

```quiz
A semaphore admits two tasks at once, and each lookup takes 10 milliseconds. Can the application still start 20 lookups within one second?
- No: two permits mean at most two starts per second
* Yes: permits are returned quickly and reused, so a rate rule needs a clock
- Only if the semaphore is replaced by a lock
```

```quiz
A caller's `wait_for` times out while a remote renewal is in progress. Before retrying, what may it assume?
- The renewal never happened, because the timeout cancelled it
- The renewal certainly happened, because the request was sent
* Nothing yet: it should check the renewal's state, or rely on an idempotency mechanism, before retrying
```

## 4 · Worked example: a failing branch and a peak counter

The lab asks two questions: what does the desk report when one branch fails, and how do you **prove** that at most two lookups were active? This version gives each branch a number of turns to wait, makes `MOON` raise `LookupError`, and counts active lookups inside the semaphore, decrementing in `finally`. Predict the four lines, then press **Show example output**.

```runbox
# Worked example: a peak counter, finish order and a failing branch
import asyncio

stats = {"active": 0, "peak": 0}
finished = []

async def lookup(code, turns, gate):
    async with gate:
        stats["active"] += 1
        stats["peak"] = max(stats["peak"], stats["active"])
        try:
            for _ in range(turns):       # each turn lets other tasks run
                await asyncio.sleep(0)
            if code == "MOON":
                raise LookupError("no branch " + code)
            finished.append(code)
            return code.lower()
        finally:
            stats["active"] -= 1

async def main():
    gate = asyncio.Semaphore(2)
    plan = [("WEST", 3), ("EAST", 1), ("MOON", 0), ("BAY", 2), ("HILL", 0)]
    results = await asyncio.gather(
        *(lookup(code, turns, gate) for code, turns in plan),
        return_exceptions=True)
    print("finish order:", finished)
    print("results:     ", results)
    print("peak active: ", stats["peak"], "of", len(plan))
    try:
        await asyncio.gather(*(lookup(code, 0, gate) for code, _ in plan))
    except LookupError as error:
        print("plain gather raised", repr(error))

asyncio.run(main())
```

```output
finish order: ['EAST', 'WEST', 'HILL', 'BAY']
results:      ['west', 'east', LookupError('no branch MOON'), 'bay', 'hill']
peak active:  2 of 5
plain gather raised LookupError('no branch MOON')
```

`EAST` needs one turn, so it finishes first and hands its permit to the next waiting task, `MOON`, which fails at once. Waiting tasks get permits in the order they asked, so `BAY` and then `HILL` follow. The **finish order** is jumbled, but `results` still follows the input order, and with `return_exceptions=True` the exception simply occupies `MOON`'s position. The desk can then report "no branch MOON" for one branch and real answers for the rest.

Plain `gather`, without that flag, raises the **first** exception straight to the caller, so the desk gets no list at all. The other tasks are not cancelled by that; they keep running unless you cancel them. Choose per error: a missing branch is a per-branch result, while a broken configuration should stop the whole operation.

The peak counter is the real test of the limit. Completion order cannot show it: two tasks finishing one after the other says nothing about how many were active together. The counter goes up after a permit is taken and down in `finally`, so even the failing `MOON` releases its count.

Now change the semaphore to `Semaphore(3)` and predict the peak line before you run it.

## 5 · Waiting work on one card

**Predict.**

```quiz
With `return_exceptions=True`, one of five branches raises `LookupError`. What does `gather` return?
* A list of five items, with the exception object in the failing branch's position
- A list of the four successful results
- Nothing: it raises the `LookupError`
```

| Tool | What it does |
|---|---|
| `async def` call | makes a coroutine object; nothing runs yet |
| `asyncio.create_task(...)` | schedules a coroutine to run on the loop |
| `await` | gives way, if the awaited thing is not ready yet |
| `asyncio.Semaphore(2)` | at most two tasks inside `async with gate:` |
| `asyncio.gather(...)` | results in argument order; `return_exceptions=True` keeps failures in place |
| `asyncio.wait_for(..., timeout=...)` | stops the caller's wait and cancels; does not undo remote work |

The rule for the day: **an event loop overlaps waits, not computation. Cap active work with a semaphore, limit starts with a clock, bound waiting with a deadline, and read `gather` results by position.**

**Independent practice** Wrap the worked example's `gather` in `asyncio.wait_for(..., timeout=2)` and add a branch that needs 10 turns. Check that the timeout does not fire. Then replace `asyncio.sleep(0)` in that one branch with `time.sleep(0.05)`, a blocking call, and describe what happens to the other tasks during it. Finally, sketch a rule that allows at most five lookup starts per second, and say why the semaphore alone cannot enforce it.

## 6 · Exit ticket

In two or three sentences: **Choose threads, processes or an event loop for a waiting-heavy service with asynchronous clients, and defend the choice. Then distinguish a two-request concurrency limit from a two-per-second rate limit.** Save your answer to `submissions/lesson_087_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Running tasks concurrently](https://docs.python.org/3.12/library/asyncio-task.html#asyncio.gather) in the `asyncio` documentation. Read how `gather` orders its results, what `return_exceptions` changes, and what happens to the other awaitables when one raises. Pairs with Sections 2 and 4.

**Coming up:** HW-032, batch result reconciliation, is due **{date:homework-HW-032}, 11:59 p.m. CT**. The Pack 29 lab, a Meridian branch status desk with a limit and a deadline, and the Pack 29 quiz are on **{date:lab-Week-29}**. Pack 30 starts on {date:class-L088} with [Lesson 088: trace two gateway contracts](../week_30/class_088.html).

Python 3.12 · Running tasks concurrently | https://docs.python.org/3.12/library/asyncio-task.html#asyncio.gather
