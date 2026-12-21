# Pack 29 · Instructor only

## HW-032 · 20 points

Award 5 for ordered results with zero values, 5 for complete validation, 6 for independent cases and 4 for coordination reasoning.

```python
import unittest


def reconcile(expected, messages):
    allowed = set(expected)
    received = {}
    for key, total in messages:
        if key not in allowed or key in received:
            raise ValueError("unexpected or duplicate result")
        received[key] = total
    if allowed != received.keys():
        raise ValueError("missing result")
    return [received[key] for key in expected]


class BatchTests(unittest.TestCase):
    def test_order(self):
        expected = ["B", "A"]
        pairs = [("A", 0), ("B", 5)]
        self.assertEqual(reconcile(expected, iter(pairs)), [5, 0])
        self.assertEqual(reconcile(expected, pairs), [5, 0])
        self.assertEqual(expected, ["B", "A"])
        self.assertEqual(pairs, [("A", 0), ("B", 5)])

    def test_empty(self):
        self.assertEqual(reconcile([], []), [])

    def test_missing(self):
        with self.assertRaises(ValueError):
            reconcile(["A", "B"], [("A", 1)])

    def test_extra(self):
        with self.assertRaises(ValueError):
            reconcile(["A"], [("A", 1), ("B", 2)])

    def test_duplicate(self):
        for expected in [["A"], ["A", "B"]]:
            with self.assertRaises(ValueError):
                reconcile(expected, [("A", 1), ("A", 1)])


if __name__ == "__main__":
    unittest.main()
```

A duplicate A can hide a missing B in a count. Check exact IDs and uniqueness, then verify worker termination and success. Queue buffers can prevent a producer exiting until its output is drained. Define a bounded wait and fail the batch if delivery or exit evidence is missing.

## Lab · 40 points

Award 12 for one shared limit and safe permit handling, 8 for ordered output and narrow failure handling, 12 for tests including simultaneous activity, and 8 for the limits and failure analysis.

```python
import asyncio
import unittest


async def sample_fetch(code):
    await asyncio.sleep(0)
    if code == "NA":
        raise LookupError("unavailable")
    return code.lower()


async def collect(codes, fetch, limit):
    if limit < 1:
        raise ValueError("positive limit required")
    gate = asyncio.Semaphore(limit)

    async def one(code):
        async with gate:
            try:
                return code, await fetch(code)
            except LookupError:
                return code, None

    return await asyncio.gather(*(one(code) for code in codes))


class StatusTests(unittest.IsolatedAsyncioTestCase):
    async def test_order(self):
        codes = ["B", "NA", "A", "B"]
        result = await asyncio.wait_for(collect(codes, sample_fetch, 1), 1)
        self.assertEqual(result, [("B", "b"), ("NA", None), ("A", "a"), ("B", "b")])
        self.assertEqual(codes, ["B", "NA", "A", "B"])

    async def test_empty(self):
        self.assertEqual(await asyncio.wait_for(collect([], sample_fetch, 2), 1), [])

    async def test_limit(self):
        async def forbidden(code):
            self.fail("called fetch")
        for n in (0, -1):
            with self.assertRaises(ValueError):
                await asyncio.wait_for(collect(["A"], forbidden, n), 1)

    async def test_error(self):
        async def broken(code):
            raise RuntimeError("broken")
        with self.assertRaises(RuntimeError):
            await asyncio.wait_for(collect(["A"], broken, 1), 1)

    async def test_peak(self):
        active = peak = 0
        calls = []

        async def observe(code):
            nonlocal active, peak
            calls.append(code)
            active += 1
            peak = max(active, peak)
            try:
                await asyncio.sleep(0)
                return code
            finally:
                active -= 1

        codes = ["E", "A", "A", "B", "C"]
        rows = await asyncio.wait_for(collect(codes, observe, 2), 1)
        self.assertEqual(rows, [(c, c) for c in codes])
        self.assertEqual((peak, active), (2, 0))
        self.assertCountEqual(calls, codes)

    async def test_reverse(self):
        ready = asyncio.Event()

        async def fetch(code):
            if code == "A":
                await ready.wait()
            else:
                ready.set()
            return code

        result = await asyncio.wait_for(collect(["A", "B"], fetch, 2), 1)
        self.assertEqual(result, [("A", "A"), ("B", "B")])


if __name__ == "__main__":
    unittest.main()
```

A shared semaphore admits only a fixed number of active fetch calls. A short call can release a permit quickly, so enforce a separate rate rule when required. With default gather the first unhandled exception propagates to the caller and other awaitables are not automatically cancelled merely because one failed. If peer work must stop, explicitly manage cancellation and await cleanup or use a suitable structured task group. Separate the overall timeout from any per-call limit. A remote operation might already have committed. Reconcile before retrying.

The list of scheduled tasks can grow with the input even under a semaphore. Use a bounded producer queue and a fixed worker group or process bounded chunks. Preserve input order using request positions rather than branch names because branches may repeat.

## Quiz · 20 points

Award one point per conclusion and one per reason.

1. Threads can overlap blocking waits. In an ordinary CPython 3.12 interpreter the GIL limits parallel execution of Python bytecode.
2. A later write can overwrite another update. Protect reading, calculating and writing with the same lock.
3. Another worker can take the last item. Use get_nowait and handle Empty for a fully preloaded finite queue.
4. Each worker can wait for a lock held by the other. Acquire both in one consistent order.
5. The pipe transmits a serialized message and the receiver reconstructs the earlier contents independently.
6. Spawn imports the main module. Guard startup to avoid recursive launches and define the target at importable module scope.
7. Check whether it is still alive. For processes inspect exit status and verify expected output. For threads collect explicit success or error evidence.
8. Gather preserves argument order for the results even when finish order differs.
9. Yes. Fast tasks release permits for subsequent calls. A rate limit counts starts over time.
10. No. Check operation state or a documented idempotency mechanism first to avoid a duplicate effect.

## Recovery

Use Q1–4 and the L085 ticket for threading, HW and Q5–7 for IPC, and lab evidence with Q8–10 for asynchronous work. Below 85% on a skill, revisit a new interleaving, missing result or cancellation path before a fresh equivalent retest under course policy.
