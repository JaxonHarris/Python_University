"""Pack 29 lab · Meridian branch status desk
Saturday Jul 10, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_29.py with tests, results and design notes in comments.

Use synthetic calls only. Do not contact real services. The caller gives
a finite list of branch strings, a cooperative asynchronous fetch function
and an integer limit. Assume a small list. No retries or deduplication.
"""
import asyncio
import unittest


async def sample_fetch(code):
    await asyncio.sleep(0)
    if code == "NA":
        raise LookupError("unavailable")
    return code.lower()


async def collect(codes, fetch, limit):
    # TODO (30 min) For limit < 1 raise ValueError before starting work.
    # Use one shared asyncio.Semaphore and asyncio.gather. Call fetch once
    # per request under a permit. Preserve input order and duplicates.
    # Return (code, value) pairs. Substitute None only for LookupError.
    # Propagate other failures. Do not change codes. Release permits on
    # all exits. An empty request list with a valid limit returns [].
    # Example: ["A", "NA", "A"] gives
    # [("A", "a"), ("NA", None), ("A", "a")] with sample_fetch.
    raise NotImplementedError


class StatusTests(unittest.IsolatedAsyncioTestCase):
    # TODO (30 min) Use async test methods. Cover order and duplicates,
    # unknown branch, empty list, bad limits and an unexpected error.
    # Supply a cooperating test fetch that counts calls, active work and
    # peak overlap around await asyncio.sleep(0). Decrement in finally.
    # For five calls at limit 2, show overlap without exceeding 2.
    # Wrap calls with asyncio.wait_for to expose a leaked permit.
    async def test_pending(self):
        self.fail("Write independent checks")


# TODO (15 min) Explain why the concurrency limit cannot guarantee a
# rate per second. Discuss what happens to other requests when one
# fails unexpectedly under gather, and what a timeout can establish.
# Recommend a bounded input strategy for a very large list.

if __name__ == "__main__":
    unittest.main()
