# Pack 29 · Coordinating threads, processes and tasks

Meridian Library needs correct totals and timely responses. Bring generators, exceptions, profiling and unittest. Run the examples in Python or trace them on paper. The Python inside the dashboard cannot start threads or extra processes, so for those examples use **Show example output**. Examples use small synthetic records. No requests leave the machine.

## Classes

Each lesson takes about 30 minutes. Predict results on paper, use the lesson timer and finish with your exit ticket. Allow 5–10 minutes per reading outside class. Python references checked Dec 17, 2026.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal, then change and run yourself.

| Lesson | Paper copy | Official reading |
|---|---|---|
| [L085 · Protect shared work](class_085.html) | [Print](lesson_085_printable.html) | [Queue operations](https://docs.python.org/3.12/library/queue.html#queue.Queue.get_nowait) |
| [L086 · Move results between processes](class_086.html) | [Print](lesson_086_printable.html) | [Pipes and queues](https://docs.python.org/3.12/library/multiprocessing.html#pipes-and-queues) |
| [L087 · Limit concurrent tasks](class_087.html) | [Print](lesson_087_printable.html) | [Running tasks concurrently](https://docs.python.org/3.12/library/asyncio-task.html#asyncio.gather) |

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

| Task | Conditions |
|---|---|
| [HW-032 · Batch result reconciliation](hw_032.py) | 30 minutes, open-book |
| [Lab · Meridian branch status desk](lab_week_29.py) | 60–90 minutes, open-book |
| [Quiz · 10 questions, timed and auto-checked](quiz_week_29.html) | Timed, closed-book, one try. Take it after the lab. |

Before the lab, distinguish a limit on concurrent work from an overall timeout. Review with the [12-card deck](flashcards_week_29.tsv). See [course policies](../../POLICIES.md).
