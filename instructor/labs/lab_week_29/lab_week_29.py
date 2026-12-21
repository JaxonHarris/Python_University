# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 29 lab · Meridian branch status desk
Saturday Jul 17, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_29.py with tests, results and design notes in comments.

Use synthetic calls only. Do not contact real services. The caller gives
a finite list of branch strings, a cooperative asynchronous fetch function
and an integer limit. Assume a small list. No retries or deduplication.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_29/lab_week_29.py and
#      work only in that copy.
#   2. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_29/check_lab_week_29.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import asyncio
import unittest


async def sample_fetch(code):
    await asyncio.sleep(0)
    if code == "NA":
        raise LookupError("unavailable")
    return code.lower()


# =====================================================================
# PART 1 · THE COLLECTOR (30 min)


async def collect(codes, fetch, limit):
    # YOUR CODE: For limit < 1 raise ValueError before starting work.
    # Use one shared asyncio.Semaphore and asyncio.gather. Call fetch once
    # per request under a permit. Preserve input order and duplicates.
    # Return (code, value) pairs. Substitute None only for LookupError.
    # Propagate other failures. Do not change codes. Release permits on
    # all exits. An empty request list with a valid limit returns [].
    # Example: ["A", "NA", "A"] gives
    # [("A", "a"), ("NA", None), ("A", "a")] with sample_fetch.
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


# =====================================================================
# PART 2 · YOUR TESTS (30 min)


class StatusTests(unittest.IsolatedAsyncioTestCase):
    # YOUR CODE: replace test_pending with at least five test
    # methods. Use async test methods. Cover order and duplicates,
    # unknown branch, empty list, bad limits and an unexpected error.
    # Supply a cooperating test fetch that counts calls, active work and
    # peak overlap around await asyncio.sleep(0). Decrement in finally.
    # For five calls at limit 2, show overlap without exceeding 2. Wrap
    # calls with asyncio.wait_for to expose a leaked permit.
    # Run them with:  python3 lab_week_29.py -v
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


# =====================================================================
# PART 3 · LIMITS AND FAILURES (15 min)


# ANSWER: run python3 lab_week_29.py -v and record what you saw.
TESTS_RUN = 6   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# Why can the concurrency limit not guarantee a rate per second?
# 1 to 3 sentences.
RATE_LIMIT = """
The semaphore caps how many fetches are in flight at once, not how many
start per second. Fast fetches give their permits back quickly, so with
a limit of 2 many calls can still start within one second.
"""

# What happens to the other requests when one fails unexpectedly under
# gather? 2 to 4 sentences.
FAILURE_UNDER_GATHER = """
With the default gather the first unexpected exception reaches the
caller at once, but the other fetches are not cancelled. They keep
running in the background and their results are lost to the caller.
Their permits are still released, because async with exits on every
path.
"""

# What can a timeout establish? 1 to 3 sentences.
TIMEOUT_MEANING = """
A timeout around the whole call shows that the batch did not finish in
time, for example because a permit leaked or a fetch hung. It cannot say
which request was slow, and when it expires it cancels the work.
"""

# A bounded input strategy for a very large list. 1 to 3 sentences.
LARGE_LIST = """
Process the codes in fixed-size chunks, for example 100 per gather, or
run a fixed number of worker tasks that pull codes from a bounded
asyncio.Queue. Either way the number of pending tasks and results held
in memory stays bounded.
"""


if __name__ == "__main__":
    unittest.main()
