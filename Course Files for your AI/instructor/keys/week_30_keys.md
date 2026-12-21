# Pack 30 · Instructor only

## HW-033 · 20 points

Award 6 for ordered response structure and flags, 4 for joined bytes and preservation, 6 for independent edge tests and 4 for comparing gateway contracts.

```python
from copy import deepcopy
import unittest


def unpack(events):
    if len(events) < 2 or events[0]["type"] != "http.response.start":
        raise ValueError("expected start and body")
    parts = []
    for index, event in enumerate(events[1:], 1):
        if event["type"] != "http.response.body":
            raise ValueError("unexpected event")
        if event.get("more_body", False) != (index < len(events) - 1):
            raise ValueError("inconsistent completion")
        parts.append(event["body"])
    return events[0]["status"], b"".join(parts)


class EnvelopeTests(unittest.TestCase):
    def setUp(self):
        self.start = {"type": "http.response.start", "status": 201}
        self.first = {"type": "http.response.body", "body": b"a", "more_body": True}
        self.last = {"type": "http.response.body", "body": b"b"}

    def test_split(self):
        events = [self.start, self.first, self.last]
        before = deepcopy(events)
        self.assertEqual(unpack(events), (201, b"ab"))
        self.assertEqual(events, before)

    def test_empty_chunk(self):
        end = dict(self.last, body=b"", more_body=False)
        self.assertEqual(unpack([self.start, end]), (201, b""))

    def test_shape(self):
        for case in [[], [self.start], [self.first, self.last],
                     [self.start, self.start, self.last],
                     [self.start, {"type": "other", "body": b"x"}]]:
            with self.assertRaises(ValueError):
                unpack(case)

    def test_flags(self):
        for case in [[self.start, self.first], [self.start, self.last, self.last]]:
            with self.assertRaises(ValueError):
                unpack(case)


if __name__ == "__main__":
    unittest.main()
```

WSGI gives a text status and string header pairs to the callback and returns an iterable of bytes. This exercise collects the start event’s integer status and reads through a final body event. A start alone supplies no completion signal under this contract.

## Lab · 40 points

Award 10 for binding and exception-safe restoration, 10 for event and header behavior, 12 for concurrent, negative and preservation tests and 8 for tracing and logging trade-offs.

```python
import asyncio
from contextvars import ContextVar
from copy import deepcopy
import unittest

current = ContextVar("current", default="outside")


async def status(scope, receive, send):
    await asyncio.sleep(0)
    await send({"type": "http.response.start", "status": 200,
                "headers": [(b"content-type", b"text/plain")]})
    await send({"type": "http.response.body", "body": current.get().encode("ascii")})


async def receive_empty():
    return {"type": "http.request", "body": b""}


async def wrap(app, scope, receive, send):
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


class ContextTests(unittest.IsolatedAsyncioTestCase):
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


if __name__ == "__main__":
    unittest.main()
```

The retained payload is 25 × 4 × 700 = 70,000 bytes before indexing. Additional costs include formatting, buffering, export, indexing and retention replicas. A request ID does not encode the parent relationship or elapsed time. Compare the outgoing trace header, extracted trace ID and parent span ID using a synthetic request. Look for an unexpected root at the downstream service.

Keep slow delivery off the request path using a bounded queue and listener. Size and test it under load. Count drops, define a separate durable policy for mandatory audit events, strip sensitive fields and provide an orderly shutdown plan. Check service latency and telemetry loss together.

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. The application takes environ and start_response. It yields bytes as body chunks.
2. Scope gives connection or request information. Await receive for incoming events and await send for outgoing ones.
3. No. A true flag promises a further body event.
4. The query can stall the event loop. Use an async driver or an appropriate bounded worker arrangement with safe connection ownership.
5. Async tasks can share a thread. Bind an immutable request ID in a ContextVar for each request.
6. The token identifies the previous binding. Finally restores it even when the request fails.
7. The model validates or converts fields under its configuration. The provider supplies a handler dependency such as a repository.
8. The child’s parent span ID should match the parent’s span ID. Trace membership alone cannot establish direct ancestry.
9. No. Head sampling chooses before outcomes are known, so it can miss rare failures.
10. Yes. Argument evaluation occurs before the call. Guard expensive work with isEnabledFor and avoid unnecessary formatting.

## Recovery

Use HW and Q1–3 for gateways, lab tests and Q4–7 for context handling, and the decision note with Q8–10 for tracing. Below 85% on a skill, reassess with different body boundaries, a nested context or a new sampling budget after reviewing the relevant lesson. Follow course policy.
