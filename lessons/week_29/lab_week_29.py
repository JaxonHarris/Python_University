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
    # TODO YOUR CODE: For limit < 1 raise ValueError before starting work.
    # Use one shared asyncio.Semaphore and asyncio.gather. Call fetch once
    # per request under a permit. Preserve input order and duplicates.
    # Return (code, value) pairs. Substitute None only for LookupError.
    # Propagate other failures. Do not change codes. Release permits on
    # all exits. An empty request list with a valid limit returns [].
    # Example: ["A", "NA", "A"] gives
    # [("A", "a"), ("NA", None), ("A", "a")] with sample_fetch.
    raise NotImplementedError


# =====================================================================
# PART 2 · YOUR TESTS (30 min)


class StatusTests(unittest.IsolatedAsyncioTestCase):
    # TODO YOUR CODE: replace test_pending with at least five test
    # methods. Use async test methods. Cover order and duplicates,
    # unknown branch, empty list, bad limits and an unexpected error.
    # Supply a cooperating test fetch that counts calls, active work and
    # peak overlap around await asyncio.sleep(0). Decrement in finally.
    # For five calls at limit 2, show overlap without exceeding 2. Wrap
    # calls with asyncio.wait_for to expose a leaked permit.
    # Run them with:  python3 lab_week_29.py -v
    async def test_pending(self):
        self.fail("Write independent checks")


# =====================================================================
# PART 3 · LIMITS AND FAILURES (15 min)


# TODO ANSWER: run python3 lab_week_29.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# Why can the concurrency limit not guarantee a rate per second?
# 1 to 3 sentences.
RATE_LIMIT = """

"""

# What happens to the other requests when one fails unexpectedly under
# gather? 2 to 4 sentences.
FAILURE_UNDER_GATHER = """

"""

# What can a timeout establish? 1 to 3 sentences.
TIMEOUT_MEANING = """

"""

# A bounded input strategy for a very large list. 1 to 3 sentences.
LARGE_LIST = """

"""


if __name__ == "__main__":
    unittest.main()
