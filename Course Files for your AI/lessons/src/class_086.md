---
format: deep
prereq: Lesson 085 (threads, locks and queues), Lesson 072 (measuring work and allocation) and Lesson 071 (reading the failure path).
recall-answer: Every delivery was queued **before** the workers started and no more could arrive, so `Empty` meant the work was finished. The queue hands each job to exactly one worker; the **lock** protects the shared record's whole read, calculate and write update.
recall-check: ["before|prefill|pre-fill|already|finite|no more|all (the )?(jobs|deliveries)|nothing (else|more)", "record|count|total|update|read|write"]
---
**What you'll be able to do after this lesson**

- Explain why a separate process can speed up CPU-heavy Python work, and what it costs.
- Predict what a receiver gets when the sender edits a list after sending it.
- Give the two reasons for the `if __name__ == "__main__":` guard with the spawn start method.
- Check a worker's exit status and output instead of trusting a timed `join`.
- Design batch IDs that reveal a missing, duplicate or unexpected result.

**Recall · 2 minutes** In Lesson 085, why could the workers return as soon as `get_nowait()` raised `Empty`? And what did the lock protect that the queue did not?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: split a large calculation

Meridian's branch summaries spend most of their time running Python arithmetic, not waiting for files or replies. Lesson 085 showed that on ordinary CPython 3.12, threads take turns at the interpreter, so more threads will not make that arithmetic faster.

Today you'll decide when separate **processes** are worth their cost, trace one result from a worker to its parent, and design a handoff that notices when a result goes missing.

## 1 · Cross the process boundary

A **process** normally has its own address space and its own interpreter, with its own GIL. Two worker processes can therefore run Python calculations on two cores at the same time: real parallelism. The price is paid at the boundary:

- **Starting** a process takes time, and with the spawn method the child must start a fresh interpreter and import your module.
- **Transferring** data takes time, because nothing is shared by default. A tiny calculation can easily take longer in another process than in the caller.

**Interprocess communication**, or IPC, moves information across the boundary. `multiprocessing.Pipe()` connects **two endpoints**; with `duplex=False` the first can only receive and the second can only send. A `multiprocessing.Queue` supports coordinated messages from several producers or consumers. Both send ordinary Python objects by **serialization** (the `pickle` format): the sender turns the object into bytes, and the receiver builds **new objects** from those bytes. Because unpickling can run code, accept messages only from trusted local peers.

**Predict.**

```quiz
Why can two worker processes speed up a pure Python arithmetic job that two threads cannot?
- Processes skip the GIL check for arithmetic
- Processes share memory, so no data has to move
* Each process has its own interpreter and GIL, so both can run Python bytecode at once
```

```quiz
A branch total takes a few microseconds to compute. What is the likely effect of moving it into a new process?
* It runs slower overall: starting the process and moving the data cost more than the work
- It runs faster, because it gets a core to itself
- The same speed, because the work is identical
```

## 2 · Inspect one message

This first example uses **both** ends of a real local pipe in one process, to isolate message behaviour. The message is small, well within the pipe's buffer, so `send` returns at once. Predict the effect of changing the original list after `send` returns.

```python
from multiprocessing import Pipe
receive, send = Pipe(duplex=False)
counts = [2, 5]
try:
    send.send(("Bay", counts))
    counts.append(4)
    if not receive.poll(2):
        raise TimeoutError("missing result")
    branch, delivered = receive.recv()
    print(branch, sum(delivered), sum(counts))
    print(delivered is counts)
finally:
    send.close()
    receive.close()
```

The message was serialized when `send` ran, so it carries the two original counts, totalling 7. The local list then grows to `[2, 5, 4]`, totalling 11. `delivered is counts` is `False` even in this single-process demonstration: `recv` built a new list. The `poll(2)` check waits up to two seconds for data, so a missing message raises a clear `TimeoutError` instead of blocking forever, and the `finally` closes both ends.

A `multiprocessing.Queue` is different in one detail: `put` hands the object to a background **feeder thread**, which serializes it a little later. Mutating an object after putting it on a queue can therefore change what is sent. Treat anything you have sent as finished.

This runbox shows the same copy with `pickle` directly, which is what the pipe uses underneath.

```runbox
# What a pipe does to a message: serialize on send, rebuild on receive
import pickle
counts = [2, 5]
message = pickle.dumps(("Bay", counts))   # send() makes bytes like these
counts.append(4)                          # the sender keeps editing its list
branch, delivered = pickle.loads(message) # recv() builds new objects
print(branch, delivered, counts)
print(delivered == [2, 5], delivered is counts)
try:
    pickle.dumps(lambda values: sum(values))
except Exception:
    print("a lambda cannot be sent by reference")
```

```output
Bay [2, 5] [2, 5, 4]
True False
a lambda cannot be sent by reference
```

Functions are pickled **by reference**: the bytes record the module and the name, and the receiver imports it. A lambda, or a function nested inside another function, has no importable name, so it cannot be sent. That is one reason a worker's target belongs at the top level of a module.

**Predict.**

```quiz
What does the first line of the pipe example print?
- `Bay 11 11`
* `Bay 7 11`
- `Bay 7 7`
```

```quiz
Why does `delivered is counts` print `False`?
- `recv` returns a tuple, and a tuple is never a list
- `counts.append(4)` replaced `counts` with a new list
* The receiver rebuilt a new list from the serialized bytes
```

## 3 · Move the sender into a real worker

The pack guide's `branch_worker.py` moves the sender into a child process created with `get_context("spawn")`. Read it with three rules in mind.

**The main guard.** A spawn child starts a new interpreter and **imports the main module** to find the target. Any process creation at the top level of that module would run again during the import and try to start more workers. Putting `main()` under `if __name__ == "__main__":` stops that, because in the child the module's name is not `"__main__"`. For the same reason, define the target, `subtotal`, at **module level**, where the child's import can find it by name.

**Endpoint ownership.** After `child.start()`, the child has its own copy of `writer`. The parent closes **its** duplicate sending end at once. Then, if the child dies without sending, the pipe has no open writer left: `poll` reports readiness and `recv` raises `EOFError`, instead of the parent waiting for a message that can never come.

**Evidence of success.** `child.join(timeout=4)` only limits how long the parent waits; it does **not** cancel the work, and it returns `None` whether or not the child ended. So check `child.exitcode`: `None` means still running, `0` means a normal exit, and anything else means failure. Then verify the result itself. `terminate()` is a last resort, for one disposable worker with its own pipe.

With a result **queue**, order matters too. If a parent joins a producer before draining the queue, the producer can be stuck trying to flush buffered data that nobody reads, while the parent waits for it to exit: a deadlock. Read the expected number of results first, with time limits, then join.

**Predict.**

```quiz
With the spawn method, what goes wrong if `main()` runs at the top level of the module with no main guard?
* Each child's import runs process-starting code again, launching unwanted workers (Python stops this with a `RuntimeError`)
- Nothing: the child never imports the parent's module
- The target function cannot be found, because guarded code is hidden
```

```quiz
`child.join(timeout=4)` returns. What should the parent check before trusting the result?
- Nothing: `join` returns only after the child succeeds
* `child.exitcode` (or `is_alive()`) and that the expected result really arrived
- That `join` returned `True`
```


## 4 · Worked example: reconcile batch results

Four made-up batches go to two processes. Each worker sends `(batch_id, subtotal)` pairs, and they can arrive in any order. The parent must detect a missing batch, a duplicate and an unexpected ID, and rebuild **input order** before it reports. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: reconcile batch results that arrive out of order
def reconcile(expected, arrived):
    seen, duplicates = {}, []
    for batch, subtotal in arrived:
        if batch in seen:
            duplicates.append(batch)
        else:
            seen[batch] = subtotal
    missing = [batch for batch in expected if batch not in seen]
    unexpected = sorted(set(seen) - set(expected))
    if missing or duplicates or unexpected:
        return "hold", missing, duplicates, unexpected
    ordered = [seen[batch] for batch in expected]
    return "total", sum(ordered), ordered

expected = ["B1", "B2", "B3", "B4"]
print(reconcile(expected, [("B4", 1), ("B2", 6), ("B1", 4), ("B3", 9)]))
print(reconcile(expected, [("B3", 9), ("B1", 4), ("B3", 9), ("B2", 6)]))
print(reconcile(expected, [("B1", 4), ("B2", 6), ("B3", 9), ("B4", 1), ("B5", 2)]))
print(len([("B3", 9), ("B1", 4), ("B3", 9), ("B2", 6)]) == len(expected))
```

```output
('total', 20, [4, 6, 9, 1])
('hold', ['B4'], ['B3'], [])
('hold', [], [], ['B5'])
True
```

The first run arrives shuffled, but `ordered` is built by walking `expected`, so the subtotals come back in batch order: 4, 6, 9, 1. The second run has **four** messages, the right number, yet `B3` came twice and `B4` never came. The last line shows the trap: counting messages alone says "four of four", and the duplicate hides the missing batch. Only IDs expose it. The third run has every expected batch plus an unknown `B5`, which must not be silently added to the total.

Two design choices sit behind this example. Each worker sends one compact **subtotal** per batch instead of every row, so far less data crosses the boundary. And every message carries its batch ID, so order of arrival never matters.

For larger jobs, two other tools exist. A **process pool** (`ProcessPoolExecutor` or `multiprocessing.Pool`) reuses a fixed set of workers for many jobs, so you pay startup once. **Shared memory** can avoid copying a large buffer, but then you own the synchronization and the cleanup. For a handful of branch totals, plain messages are simpler; measure the time spent sending data before you reach for either.

Now add `("B4", 1)` to the end of the second run's list, and predict its new line before you run it.

## 5 · Process handoffs on one card

**Predict.**

```quiz
Batches B1 to B4 are expected, and four messages arrive: B1, B2, B2 and B3. What should the parent conclude?
- Complete: four messages arrived for four batches
- Complete, after dropping the second B2
* Hold: B2 is duplicated and B4 is missing
```

| Idea | What to remember |
|---|---|
| separate process | own interpreter and GIL; real parallelism, but startup and transfer cost time |
| `send` / `recv` | the message is serialized; the receiver gets **new** objects |
| spawn and the main guard | the child imports the main module; guard process creation, keep targets at module level |
| close the parent's `writer` | a dead child then gives `EOFError`, not an endless wait |
| `join(timeout=...)` | limits waiting only; check `exitcode` and the result itself |
| batch IDs | reveal missing, duplicate and unexpected results, and restore input order |

The rule for the day: **a process boundary copies; it never shares by accident. Send compact, labelled results, guard startup with the main check, and prove success with the exit code and the expected IDs.**

**Independent practice** Copy `branch_worker.py` from the pack guide into a standalone file and run it. Then make `subtotal` raise `ValueError` before it sends anything. Predict what `poll`, `recv` and `child.exitcode` do now, run it, and write down which line of `main` reports the failure. Finally, explain why `reconcile` should reject a duplicate batch even when both copies carry the same subtotal. (The Python inside the dashboard cannot start extra processes. There, change the code and trace by hand what each side sends and receives. If Python 3.12 is installed on your computer, you can also run it.)

## 6 · Exit ticket

In two or three sentences: **Why can a separate process help CPU-heavy work? Identify one cost, one reason for the main guard and one way the parent can detect an incomplete result.** Save your answer to `submissions/lesson_086_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Pipes and queues](https://docs.python.org/3.12/library/multiprocessing.html#pipes-and-queues) in the `multiprocessing` documentation. Read the warning about joining processes that use queues, and the note that `Pipe()` returns a pair of connection objects. Pairs with Sections 2 and 3.

**Coming up:** HW-032, batch result reconciliation, is due **{date:homework-HW-032}, 11:59 p.m. CT**; its `reconcile` grows out of today's worked example. On {date:class-L087}, finish the pack with [Lesson 087: limit concurrent tasks](class_087.html).

Python 3.12 · Pipes and queues | https://docs.python.org/3.12/library/multiprocessing.html#pipes-and-queues
