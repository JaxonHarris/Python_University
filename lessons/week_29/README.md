# Pack 29 · Coordinating threads, processes and tasks

Meridian Library needs correct totals and timely responses. Bring generators, exceptions, profiling and unittest. Use Python 3.12 as a standalone interpreter or trace on paper. Examples use small synthetic records. No requests leave the machine.

## Classes

Each session runs 8:30–9:00 p.m. CT for 30 minutes. Predict results on paper, use the lesson timer and save your exit ticket. Allow 5–10 minutes per reading outside class. Python references checked Dec 17, 2026.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal or save as a `.py` file.

| 2027 | Lesson | Paper copy | Official reading |
|---|---|---|---|
| Mon Apr 19 | [L085 · Protect shared work](class_085.html) | [Print](lesson_085_printable.html) | [Queue operations](https://docs.python.org/3.12/library/queue.html#queue.Queue.get_nowait) |
| Tue Apr 20 | [L086 · Move results between processes](class_086.html) | [Print](lesson_086_printable.html) | [Pipes and queues](https://docs.python.org/3.12/library/multiprocessing.html#pipes-and-queues) |
| Wed Apr 21 | [L087 · Limit concurrent tasks](class_087.html) | [Print](lesson_087_printable.html) | [Running tasks concurrently](https://docs.python.org/3.12/library/asyncio-task.html#asyncio.gather) |

## L086 · A real process boundary

Trace this example on paper or copy it into a new standalone scratch file named branch_worker.py. Run the whole file with Python. A spawned worker must be able to import the module. Do not paste the script directly into an interactive prompt. This example uses one tiny message and dedicated endpoints.

```python
"""One synthetic subtotal. Run as a standalone Python 3.12 file."""
from multiprocessing import get_context


def subtotal(channel, values):
    try:
        channel.send(("Bay", sum(values)))
    finally:
        channel.close()


def main():
    ctx = get_context("spawn")
    reader, writer = ctx.Pipe(duplex=False)
    child = ctx.Process(target=subtotal, args=(writer, [2, 5]))
    try:
        child.start()
        writer.close()
        if not reader.poll(4):
            raise TimeoutError("no reply")
        result = reader.recv()
        child.join(timeout=4)
        if child.exitcode != 0:
            raise RuntimeError("worker did not finish successfully")
        print(result)
    finally:
        reader.close()
        writer.close()
        if child.pid is not None and child.is_alive():
            child.terminate()
            child.join(timeout=2)
        if not child.is_alive():
            child.close()


if __name__ == "__main__":
    main()
```

Predict the message and identify which process owns each endpoint after startup. Compare the child's exit code with the received result. A closed peer can make poll report readiness even without a result. In that case recv may raise EOFError. The finally block still cleans up. Forced termination here is a last resort confined to one disposable worker and its dedicated pipe. Never reuse a possibly corrupted channel.

## Compare worker designs

A ThreadPoolExecutor manages a group of threads for independent blocking operations. A ProcessPoolExecutor manages independent processes for suitable CPU-heavy jobs. For both, retrieve each future’s result so worker exceptions become visible. Keep process functions importable and arguments serializable. Avoid a worker waiting for work that can only run on its own occupied pool.

Additional reading checked Dec 17, 2026. See [threading and the GIL](https://docs.python.org/3.12/library/threading.html), [executor pools](https://docs.python.org/3.12/library/concurrent.futures.html), [process startup](https://docs.python.org/3.12/library/multiprocessing.html#contexts-and-start-methods), [semaphores](https://docs.python.org/3.12/library/asyncio-sync.html#asyncio.Semaphore) and [timeouts](https://docs.python.org/3.12/library/asyncio-task.html#asyncio.wait_for).

## Work to submit

| When | Task | Conditions |
|---|---|---|
| Thu Apr 22 by 11:59 p.m. CT | [HW-032 · Batch result reconciliation](hw_032.py) | 30 minutes, open-book |
| Sat Jul 17 | [Lab · Meridian branch status desk](lab_week_29.py) | Flexible 60–90 minutes, open-book |
| Sat Jul 17 after the lab | [Quiz · 10 questions, timed and auto-checked](quiz_week_29.html) ([paper copy](quiz_week_29.md)) | 30 minutes, timed, closed-book |

Sundays are clear. Before the lab, distinguish a limit on concurrent work from an overall timeout. Use the [12-card deck](flashcards_week_29.tsv) or [study desk](../../dashboard/index.html#review). See [course policies](../../POLICIES.md).
