---
format: deep
prereq: Lesson 084 (source and dependency evidence), Lesson 071 (reading the failure path) and Lesson 072 (measuring work and allocation).
recall-answer: The first run was missing **`("ink", "1")`** and **`("sheet", "4")`**: it checked sheet version 3 instead of 4 and never checked ink. Its empty findings list could not repair that gap, so the decision was **hold**.
recall-check: ["ink", "sheet", "hold"]
---
**What you'll be able to do after this lesson**

- Tell concurrency from parallelism, and say when threads help on ordinary CPython 3.12.
- Show how two workers that read the same old total can lose an update.
- Protect a whole read, calculate and write step with one `Lock`.
- Drain a prefilled `Queue` safely with `get_nowait` and `Empty`.
- Avoid a two-lock deadlock with one consistent acquisition order.

**Recall · 2 minutes** In Lesson 084, the expected set held `("desk", "2")`, `("sheet", "4")` and `("ink", "1")`, and the first run checked only `("desk", "2")` and `("sheet", "3")` with no findings. Which pairs were missing, and was the decision `review` or `hold`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: two desks, three deliveries

Meridian Library receives three deliveries of 2, 3 and 5 copies. Two desk workers share the job, and the delivery record must end with **3 deliveries** and **10 copies**, whichever worker handles which delivery. Each delivery must be counted exactly once: never skipped, never twice.

Updating a total looks like one step, but it is really three: **read** the old value, **calculate** the new one, **write** it back. Today you'll see what goes wrong when two workers interleave those steps, assign the deliveries with a queue, and decide which shared operation needs a lock.

## 1 · Threads, the GIL and waiting

**Concurrency** means several tasks make progress over overlapping periods: one starts before another finishes. **Parallelism** means work actually happens at the same instant, for example on two processor cores. Concurrency is about structure; parallelism is about hardware doing two things at once.

A **thread** is a separate line of execution inside one process. All threads in a process share its memory, so two threads can read and write the same dictionary. In ordinary CPython 3.12 the **global interpreter lock**, or GIL, generally lets only one thread at a time run Python bytecode. Two consequences follow:

- A pure Python arithmetic loop split across threads usually runs no faster, because the threads take turns at the interpreter.
- Threads can still overlap **waits**: while one thread waits for a file, a socket or a sleep, the interpreter can run another. Some native routines, such as parts of compression or hashing libraries, also release the GIL while they work.

The GIL does **not** make your own multi-step updates safe. A thread can be paused between reading a total and writing it back.

**Predict.**

```quiz
On ordinary CPython 3.12, which job is most likely to finish sooner with four threads instead of one?
- Summing a million integers in a pure Python loop
* Fetching four slow replies, where each thread mostly waits
- Neither: the GIL stops threads from ever overlapping
```

```quiz
Two threads share one dictionary, `record`. What does each thread see?
- Its own private copy of `record`
- Only the version of `record` that existed when the thread started
* The same object
? A change by one thread is visible to the other.
```

## 2 · Lose an update, then protect it

Imagine both desks read the total 10. Desk A adds 2 and Desk B adds 3. If each writes using its **own original reading**, the last write wins and the total is 12 or 13, not 15. Real threads make this interleaving rare and unpredictable, which is exactly why it is dangerous. This example plays the steps out by hand, in a fixed order, so you can see it every time.

```runbox
# Two desks update one total; the steps are interleaved by hand
total = 10
a_seen = total          # desk A reads 10
b_seen = total          # desk B reads 10 before A writes
total = a_seen + 2      # A writes 12
total = b_seen + 3      # B writes 13 and erases A's update
print("interleaved:", total)

total = 10
for amount in (2, 3):   # each desk reads, adds and writes as one unit
    seen = total
    total = seen + amount
print("one at a time:", total)
```

```output
interleaved: 13
one at a time: 15
```

Desk B's write used a value that was already out of date, so Desk A's `+2` vanished: a **lost update**. The fix is to make read, calculate and write one indivisible unit as far as other workers are concerned. A `threading.Lock` does that: inside `with guard:` only one thread at a time can hold the lock, and the lock is released when the block ends, even if it raises.

The lock protects only code that **uses** it. Every update to the shared record must take the same lock, and the lock must cover the whole read, calculate and write, not just the write. Even `record["count"] += 1` is a read and a write, so it belongs inside the lock too.

Two locks bring a new risk. Suppose one worker holds lock A and waits for lock B, while another holds B and waits for A. Neither can continue: a **deadlock**. The usual prevention is one consistent **acquisition order**: every worker that needs both takes A first, then B. Also keep slow work, such as a file read, **outside** the locked block, so other workers wait as briefly as possible.

**Predict.**

```quiz
Both desks read 10. Desk A writes `10 + 2`, then Desk B writes `10 + 3`. What is the final total?
* 13
- 15
- 12
```

```quiz
Worker 1 takes `shelf_lock` and then wants `cart_lock`; worker 2 takes `cart_lock` and then wants `shelf_lock`. Which rule prevents the deadlock?
- Give each worker its own copy of both locks
* Every worker acquires `shelf_lock` first, then `cart_lock`
- Hold one lock for less time, but keep the two orders
```

## 3 · Run a finite queue

All three deliveries are queued **before** either worker starts. Predict the final summary. Do not try to predict which worker takes the first delivery: the scheduler decides, and the answer can change from run to run.

```python
from queue import Queue, Empty
from threading import Lock, Thread
jobs = Queue()
for amount in (2, 3, 5):
    jobs.put(amount)
guard = Lock()
record = {"count": 0, "copies": 0}
def work():
    while True:
        try:
            amount = jobs.get_nowait()
        except Empty:
            return
        try:
            with guard:
                record["count"] += 1
                record["copies"] += amount
        finally:
            jobs.task_done()
workers = [Thread(target=work) for _ in range(2)]
for worker in workers:
    worker.start()
for worker in workers:
    worker.join(timeout=2)
    if worker.is_alive():
        raise RuntimeError("unfinished worker")
print(record["count"], record["copies"])
```

The `Queue` hands out each item exactly once, even to several threads, so it coordinates **retrieval**. The separate `record` dictionary is not part of the queue, and the lock protects **both** of its fields together, so no worker ever sees a count that has gone up without the copies. After successful completion the output is `3 10`. One worker might do all the work, and the total must still be right.

**The stopping rule.** Checking `jobs.empty()` and then calling `get` is two separate steps. Between them, another worker can take the last job, and a blocking `get` would then wait forever. `get_nowait()` does both in one step: it either returns a job or raises `Empty` immediately. Returning on `Empty` is safe here **only** because every job was queued before the workers started, so an empty queue means the work is finished. With a live producer that keeps adding jobs, an empty queue might just mean "not yet". Then agree on a termination signal, such as one stop marker per worker, put after all real jobs.

**Two kinds of join.** Each successful `get` is balanced by one `task_done()`, here in a `finally` so an error cannot skip it. `jobs.join()` waits until every retrieved item has been marked done. A thread's `join()` waits for that thread to end, and `join(timeout=2)` merely stops waiting after two seconds and returns `None` either way. That is why the example checks `is_alive()` afterwards. Neither join proves that every calculation **succeeded**; for real work, collect failures explicitly.

**Predict.**

```quiz
What does the example print after both workers finish?
- `3 10` twice, once per worker
- It depends on which worker took the first delivery
* `3 10`
```

```quiz
With two consumers, why is `if not jobs.empty(): amount = jobs.get()` unreliable?
* Another worker can take the last item between the check and the `get`
- `empty()` raises an exception when the queue is shared
- `get()` returns `None` when the queue is empty
? This `get` may block forever.
```

## 4 · Worked example: fresh state, two totals

The lab question is: change the deliveries to 0, 2 and 2, and test with one worker and then three. This version moves the work into `tally`, which makes a **fresh** record on every call. The last two calls deliberately pass one module-level record instead. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: fresh state per call, and a record shared by mistake
from queue import Queue, Empty
from threading import Lock, Thread

shared = {"count": 0, "copies": 0}

def tally(deliveries, workers, record=None):
    if record is None:
        record = {"count": 0, "copies": 0}
    jobs = Queue()
    for amount in deliveries:
        jobs.put(amount)
    guard = Lock()
    def work():
        while True:
            try:
                amount = jobs.get_nowait()
            except Empty:
                return
            try:
                with guard:
                    record["count"] += 1
                    record["copies"] += amount
            finally:
                jobs.task_done()
    threads = [Thread(target=work) for _ in range(workers)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=2)
        if thread.is_alive():
            raise RuntimeError("unfinished worker")
    return record["count"], record["copies"]

for workers in (1, 3):
    print(workers, "fresh ", tally([0, 2, 2], workers))
for workers in (1, 3):
    print(workers, "shared", tally([0, 2, 2], workers, shared))
```

```output
1 fresh  (3, 4)
3 fresh  (3, 4)
1 shared (3, 4)
3 shared (6, 8)
```

With fresh state, one worker and three workers agree: 3 deliveries, 4 copies. The shared record looks fine on its first use and then doubles, because the second call starts from the first call's totals. A test that runs only once would never notice.

Why record the **count** as well as the copies? The first delivery is 0 copies. A bug that skipped it, or counted it twice, would leave the copies at 4; only the count, 2 or 4 instead of 3, exposes it. Check every field you promise, not just the sum.

Now change the deliveries to 1, 2 and 3, and predict all four lines before you run it.

## 5 · Shared work on one card

**Predict.**

```quiz
A worker updates `record["copies"]` outside `with guard:`, while every other worker uses the lock. Is the record safe?
- Yes: one locked worker is enough to protect the record
* No: a lock protects only code that takes it, so this update can still interleave
- Yes: the `Queue` already serializes all access to `record`
```

| Tool | What it protects or does |
|---|---|
| `Queue` with `get_nowait()` | hands each job to exactly one worker; raises `Empty` at once when none is left |
| `Lock` with `with guard:` | makes one read, calculate and write step happen as a unit |
| `task_done()` and `jobs.join()` | count outstanding jobs down to zero |
| `thread.join(timeout=2)` and `is_alive()` | wait a limited time, then check whether the thread really ended |
| one acquisition order | prevents two locks from deadlocking |

The rule for the day: **the queue decides who gets each job; the lock protects the shared record. Lock the whole read, calculate and write, and stop on `Empty` only when no more jobs can arrive.**

**Independent practice** Add a live producer thread that puts the deliveries 4, 1 and 6 on the queue, then puts one `None` stop marker per worker. Change `work` to use a blocking `get()` and to return when it receives `None`, still calling `task_done()` for every item. Test with two and three workers, and explain why `get_nowait` would have been wrong here. (The Python inside the dashboard cannot start threads. There, write the code and trace it by hand, line by line. If Python 3.12 is installed on your computer, you can also run it.)

## 6 · Exit ticket

In two or three sentences: **Explain why the queue and the lock protect different things. Which assumption lets the workers exit on `Empty`, and how would that assumption change with a live producer?** Save your answer to `submissions/lesson_085_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Queue operations](https://docs.python.org/3.12/library/queue.html#queue.Queue.get_nowait) in the `queue` documentation. Read `get_nowait`, `task_done` and `join`, and the note on why `empty()` does not guarantee that a later `get` will not block. Pairs with Section 3.

**Coming up:** HW-032, batch result reconciliation, is due **{date:homework-HW-032}, 11:59 p.m. CT**. On {date:class-L086}, continue with [Lesson 086: move results between processes](class_086.html).

Python 3.12 · Queue operations | https://docs.python.org/3.12/library/queue.html#queue.Queue.get_nowait
