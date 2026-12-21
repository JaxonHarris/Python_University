"""Pack 30 lab · Meridian request context
Saturday Jul 24, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_30.py with tests, results and a decision note in comments.
Only use synthetic events in memory. No external services or servers.

The test harness supplies trusted HTTP scopes with request_id set to
an opaque ASCII string such as R1. Assume lowercase byte header names.
This simplified app accepts HTTP only and sends a single start event
with optional headers followed by one body. No real client IDs.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_30/lab_week_30.py and
#      work only in that copy.
#   2. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_30/check_lab_week_30.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import asyncio
from contextvars import ContextVar
import unittest

current = ContextVar("current", default="outside")


async def status(scope, receive, send):
    await asyncio.sleep(0)
    await send({"type": "http.response.start", "status": 200,
                "headers": [(b"content-type", b"text/plain")]})
    await send({"type": "http.response.body",
                "body": current.get().encode("ascii")})


async def receive_empty():
    return {"type": "http.request", "body": b""}


# =====================================================================
# PART 1 · THE CONTEXT WRAPPER (30 min)


async def wrap(app, scope, receive, send):
    # TODO YOUR CODE: Bind current to scope["request_id"] during the
    # awaited app call. Wrap send to copy the start event, remove any
    # old b"x-request-id" headers and append exactly one such header
    # with the current ID encoded as ASCII bytes. Preserve the other
    # headers in order. Forward body events unchanged. Do not modify
    # the original scope, event or headers. Restore the previous
    # binding even on error. Let errors propagate.
    raise NotImplementedError


# =====================================================================
# PART 2 · YOUR TESTS (30 min)


class ContextTests(unittest.IsolatedAsyncioTestCase):
    # TODO YOUR CODE: replace test_pending with at least five test
    # methods. Write async tests with a separate list per call. Use an
    # async send function that appends each message to the list. For R1
    # expect the last start header (b"x-request-id", b"R1") and body
    # b"R1". Run two calls together using asyncio.gather. Also test
    # prior context restoration after success and failure, duplicate old
    # IDs, missing headers and unchanged input data.
    # Run them with:  python3 lab_week_30.py -v
    async def test_pending(self):
        self.fail("Replace with independent tests")


# =====================================================================
# PART 3 · TRACING AND LOGGING (15 min)


# TODO ANSWER: run python3 lab_week_30.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# Retained bytes before indexing: 25 kept traces, four spans each,
# 700 bytes per span.
RETAINED_BYTES = ...

# Two costs the estimate misses, one sentence each.
MISSED_COSTS = ["", ""]

# Why is a request ID not a full trace? 1 to 3 sentences.
ID_VS_TRACE = """

"""

# Propose a check for lost parent context. 1 to 3 sentences.
PARENT_CHECK = """

"""

# How should a slow log destination and a full queue be handled?
# 2 to 4 sentences.
SLOW_DESTINATION = """

"""


if __name__ == "__main__":
    unittest.main()
