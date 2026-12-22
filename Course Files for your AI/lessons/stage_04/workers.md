# W9 · Where does a result wait?

After [L087](../week_29/class_087.html) · Objectives 7.1–7.4 and local communication · 120 minutes in four blocks · CPython 3.12

Meridian reconciles branch counts. One step waits for status replies, another calculates totals and a third collects the results. Choose a model for each step and explain how a missing reply becomes visible.

Run examples independently in fresh practice files or trace on paper. Use only these small synthetic inputs. No network access, external services or installation is needed. The process example requires an importable standalone file.

## 1 · Protect the update (25 minutes)

Concurrency allows work to overlap. Parallelism means work runs simultaneously. In a conventional CPython 3.12 interpreter the global interpreter lock normally lets one thread execute Python bytecode at a time. Blocking I/O can release that lock. A sequence of operations on shared state still needs coordination.

```python
from concurrent.futures import ThreadPoolExecutor
from queue import Queue
from threading import Lock, Thread

def collect():
    results = Queue()
    lock = Lock()
    totals = {"E": 0, "W": 0}

    def add(branch, count):
        with lock:
            totals[branch] += count
        results.put((branch, count))

    workers = [Thread(target=add, args=row)
               for row in [("E", 3), ("W", 4), ("E", 2)]]
    for worker in workers:
        worker.start()
    rows = [results.get(timeout=2) for _ in workers]
    for worker in workers:
        worker.join()
    return totals, sorted(rows)

print(collect())
with ThreadPoolExecutor(max_workers=2) as pool:
    replies = [pool.submit(str.upper, name) for name in ("west", "east")]
    print([reply.result() for reply in replies])
```

The lock protects the read, addition and write together. The queue transfers messages. Neither guarantees the order in which workers finish. Sorting makes the demonstration repeatable. The pool example retrieves futures in submission order. In real work small uppercase conversions rarely justify a pool. Substitute a blocking, independent read when deciding whether to use threads.

**Diagnose on paper.** If the parent holds the totals lock while waiting for a result and the worker needs it before sending, draw the cycle. How does moving the wait outside the lock help? For two locks use a consistent acquisition order. A timeout exposes a missing message but cannot stop a stuck thread. Plan cooperative cancellation and bounded work. A bare thread’s join waits for completion. A future’s result also surfaces a raised worker exception.

## 2 · Cross a process boundary (35 minutes)

Use a standalone file named `totals_demo.py`. A new interpreter imports the module when using spawn. Keep process creation under the main guard. In this small experiment a pipe carries a job, a queue carries a reply and a shared integer counts completed computations. Only trusted local workers exchange Python objects.

```python
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context

def score(numbers):
    return sum(n * n for n in numbers)

def worker(reader, replies, completed):
    try:
        name, numbers = reader.recv()
        result = score(numbers)
        with completed.get_lock():
            completed.value += 1
        replies.put((name, result))
    finally:
        reader.close()

def main():
    ctx = get_context("spawn")
    reader, writer = ctx.Pipe(duplex=False)
    replies = ctx.Queue()
    completed = ctx.Value("i", 0)
    child = ctx.Process(target=worker, args=(reader, replies, completed))
    child.start()
    reader.close()
    try:
        writer.send(("E", [2, 3]))
        writer.close()
        reply = replies.get(timeout=5)
        child.join(timeout=5)
        if child.exitcode != 0:
            raise RuntimeError("worker did not finish cleanly")
        print(reply, completed.value)
    finally:
        writer.close()
        if child.is_alive():
            child.terminate()
        child.join()
        child.close()
        replies.close()
        replies.join_thread()

    with ProcessPoolExecutor(max_workers=2, mp_context=ctx) as pool:
        jobs = [pool.submit(score, batch) for batch in ([2, 3], [4])]
        print([job.result(timeout=5) for job in jobs])

if __name__ == "__main__":
    main()
```

The parent closes its unused read endpoint. The child owns the remaining reader. A synchronized Value shares storage, but an increment still spans a read and a write. Hold its lock across both. The counter may change before a reply reaches the parent. Confirm the actual message and exit code before accepting a result.

Read the queue before joining its producer. Otherwise the child can be waiting to flush buffered bytes while the parent waits for exit. A missing reply raises queue.Empty on timeout. Forced termination here is a last resort for this disposable child. Discard its resources. In a service, prefer an agreed stop message and a grace period. Never trust a queue or lock after killing its owner.

The pool reuses workers for independent jobs. Multiple processes can execute Python in parallel, with startup and serialization costs. A future timeout bounds a wait. Exiting the executor context can still wait for running jobs. Predict both output lines. Explain why a pool of processes might lose to a simple loop on these exact inputs.

## 3 · Bound waiting and start times (30 minutes)

The transport below is an offline stand-in for a nonblocking API. West deliberately waits on an unset event. The timeout applies after obtaining a slot.

```python
import asyncio

async def fetch(branch):
    if branch == "W":
        await asyncio.Event().wait()
    await asyncio.sleep(0)
    return branch.lower()

async def main():
    slots = asyncio.Semaphore(2)
    async def request(branch):
        async with slots:
            try:
                return await asyncio.wait_for(fetch(branch), timeout=0.1)
            except TimeoutError:
                return "timeout"

    tasks = [asyncio.create_task(request(b)) for b in ("E", "W", "N")]
    print(await asyncio.gather(*tasks))

asyncio.run(main())
```

Create_task schedules each coroutine. Await yields control when work is pending. Gather returns results in input order. An unexpected error propagates by default and does not automatically cancel all siblings. Decide who owns unfinished tasks. A timeout requests cancellation and cleanup can take longer than the stated interval.

**Rate exercise.** Two slots could serve many fast calls in a second. For a one-at-a-time admission clock, require at least 0.25 seconds between starts. Four jobs arrive at time zero and take 0.6 seconds each. With two slots, find each earliest start. Check both the spacing and when a slot is freed. Explain how an outer deadline covering queue time differs from this example.

## 4 · Choose a channel and test framing (30 minutes)

A parent launching a known local program can use subprocess pipes. On paper, pass a fixed argument list, a tiny input, a timeout and an exit-status check to subprocess.run. Keep shell interpretation off. For bounded data, capture output and inspect failures before parsing. Subprocess pipes can carry bytes or text across language boundaries.

A connected stream socket can link separately started programs. A receive call can deliver part of a record or several records at once. Both approaches need an agreed format. Use the following fictional receive results without opening a socket.

```text
[b"E:", b"5\nW:4\nN", b":0\n"]
```

Implement `decode(chunks)` for this tiny protocol. Return a list of branch and integer pairs in arrival order. A complete record is one of E, W or N, a colon, a single ASCII digit and a newline. Every chunk is bytes. Empty chunks represent no data in this fixture. End of iteration means end of stream. Raise ValueError for malformed records or a partial final record. Keep at most three pending bytes between newlines. Never return partial results after an error.

Put together the decoder, tests splitting one message at every boundary, a combined message, a malformed record and a truncated final message. Include your process trace, admission times and a one-paragraph recommendation for waiting on many replies, doing heavy Python arithmetic and communicating with an independent local program. State what happens on a missing response in each design. Then compare with the answer notes.

See [Pack 29](../week_29/README.md), [multiprocessing guidance](https://docs.python.org/3.12/library/multiprocessing.html#programming-guidelines), [subprocess](https://docs.python.org/3.12/library/subprocess.html#subprocess.run) and [socket receives](https://docs.python.org/3.12/library/socket.html#socket.socket.recv). Return to the [workshops](README.md).
