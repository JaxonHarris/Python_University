"""Pack 30 lab · Meridian request context
Saturday Jul 17, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_30.py with tests, results and a decision note in comments.
Only use synthetic events in memory. No external services or servers.

The test harness supplies trusted HTTP scopes with request_id set to
an opaque ASCII string such as R1. Assume lowercase byte header names.
This simplified app accepts HTTP only and sends a single start event
with optional headers followed by one body. No real client IDs.
"""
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


async def wrap(app, scope, receive, send):
    # TODO (30 min) Bind current to scope["request_id"] during the
    # awaited app call. Wrap send to copy the start event, remove any
    # old b"x-request-id" headers and append exactly one such header
    # with the current ID encoded as ASCII bytes. Preserve the other
    # headers in order. Forward body events unchanged. Do not modify
    # the original scope, event or headers. Restore the previous
    # binding even on error. Let errors propagate.
    raise NotImplementedError


class ContextTests(unittest.IsolatedAsyncioTestCase):
    # TODO (30 min) Write async tests with a separate list per call.
    # Use an async send function that appends each message to the list.
    # For R1 expect the last start header (b"x-request-id", b"R1")
    # and body b"R1". Run two calls together using asyncio.gather.
    # Also test prior context restoration after success and failure,
    # duplicate old IDs, missing headers and unchanged input data.
    async def test_pending(self):
        self.fail("Replace with independent tests")


# TODO (15 min) Each of 250 requests has four spans. Exactly 25 traces
# are kept at 700 bytes per span before indexing. Compute retained bytes.
# Identify two costs the estimate misses, explain why a request ID is
# not a full trace and propose a check for lost parent context.
# Recommend how to handle a slow log destination and a full queue.

if __name__ == "__main__":
    unittest.main()
