# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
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
from copy import deepcopy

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
    # YOUR CODE: Bind current to scope["request_id"] during the
    # awaited app call. Wrap send to copy the start event, remove any
    # old b"x-request-id" headers and append exactly one such header
    # with the current ID encoded as ASCII bytes. Preserve the other
    # headers in order. Forward body events unchanged. Do not modify
    # the original scope, event or headers. Restore the previous
    # binding even on error. Let errors propagate.
    token = current.set(scope["request_id"])

    async def forward(event):
        if event["type"] == "http.response.start":
            kept = [(k, v) for k, v in event.get("headers", []) if k != b"x-request-id"]
            kept.append((b"x-request-id", current.get().encode("ascii")))
            event = dict(event, headers=kept)
        await send(event)

    try:
        await app(scope, receive, forward)
    finally:
        current.reset(token)


# =====================================================================
# PART 2 · YOUR TESTS (30 min)


class ContextTests(unittest.IsolatedAsyncioTestCase):
    # YOUR CODE: replace test_pending with at least five test
    # methods. Write async tests with a separate list per call. Use an
    # async send function that appends each message to the list. For R1
    # expect the last start header (b"x-request-id", b"R1") and body
    # b"R1". Run two calls together using asyncio.gather. Also test
    # prior context restoration after success and failure, duplicate old
    # IDs, missing headers and unchanged input data.
    # Run them with:  python3 lab_week_30.py -v
    async def capture(self, code, app=status):
        seen = []
        scope = {"type": "http", "request_id": code}
        before = scope.copy()

        async def send(event):
            seen.append(event)

        await wrap(app, scope, receive_empty, send)
        self.assertEqual(scope, before)
        return seen

    async def test_concurrent(self):
        results = await asyncio.gather(self.capture("R1"), self.capture("R2"))
        for code, events in zip([b"R1", b"R2"], results):
            self.assertEqual(events, [
                {"type": "http.response.start", "status": 200, "headers": [
                    (b"content-type", b"text/plain"), (b"x-request-id", code)]},
                {"type": "http.response.body", "body": code}])

    async def test_restore(self):
        token = current.set("outer")
        try:
            await self.capture("R3")
            self.assertEqual(current.get(), "outer")
        finally:
            current.reset(token)

    async def test_failure(self):
        async def broken(scope, receive, send):
            self.assertEqual(current.get(), "R4")
            raise RuntimeError("test failure")
        with self.assertRaises(RuntimeError):
            await self.capture("R4", broken)
        self.assertEqual(current.get(), "outside")

    async def test_headers(self):
        old = (b"x-request-id", b"old")
        original = {"type": "http.response.start", "status": 200,
                    "headers": [old, (b"a", b"1"), old, (b"b", b"2")]}
        before = deepcopy(original)

        async def app(scope, receive, send):
            await send(original)
            await send({"type": "http.response.body", "body": b""})

        events = await self.capture("R5", app)
        self.assertEqual(original, before)
        self.assertEqual(events[0]["headers"],
                         [(b"a", b"1"), (b"b", b"2"), (b"x-request-id", b"R5")])

    async def test_no_headers(self):
        async def app(scope, receive, send):
            await send({"type": "http.response.start", "status": 200})
            await send({"type": "http.response.body", "body": b""})

        events = await self.capture("R6", app)
        self.assertEqual(events[0]["headers"], [(b"x-request-id", b"R6")])


# =====================================================================
# PART 3 · TRACING AND LOGGING (15 min)


# ANSWER: run python3 lab_week_30.py -v and record what you saw.
TESTS_RUN = 5   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# Retained bytes before indexing: 25 kept traces, four spans each,
# 700 bytes per span.
RETAINED_BYTES = 70_000

# Two costs the estimate misses, one sentence each.
MISSED_COSTS = [
    "Indexing adds storage and processing on top of the raw span bytes.",
    "All 250 requests still create and send spans before sampling keeps "
    "25, which costs CPU and network.",
]

# Why is a request ID not a full trace? 1 to 3 sentences.
ID_VS_TRACE = """
A request ID only labels the events of one request. A trace also records
each span, its timing and which span is its parent, and none of that can
be rebuilt from the ID alone.
"""

# Propose a check for lost parent context. 1 to 3 sentences.
PARENT_CHECK = """
In a test, run two wrapped calls together and have the inner app record
current.get() after an await and inside a child task. Any recorded value
of "outside" or of the other request's ID shows that the parent context
was lost.
"""

# How should a slow log destination and a full queue be handled?
# 2 to 4 sentences.
SLOW_DESTINATION = """
Requests should not wait for the log destination: put records on a
bounded queue that a separate worker drains. When the queue is full,
drop the least important records and count the drops instead of blocking
requests or letting memory grow without limit.
"""


if __name__ == "__main__":
    unittest.main()
