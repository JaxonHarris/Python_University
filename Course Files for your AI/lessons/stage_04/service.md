# W10 · Where did the request ID go?

After [L090](../week_30/class_090.html) · Objectives 8.1–8.5 · 110 flexible minutes · CPython 3.12

Two Meridian branches ask for shelf availability. A background lookup has no parent span, and the service logs more data than the team can afford to index. Follow a synthetic request from validation through its response. Then decide what evidence to keep.

Only the Python blocks use the standard library and run locally. The framework and telemetry sketches are paper exercises. No server, collector, network, credentials or installations are needed.

## 1 · Pick a gateway and validate the body (25 minutes)

A WSGI application receives environ and start_response. It calls start_response with a status string and header pairs before delivering body bytes through an iterable. A synchronous Gunicorn worker can occupy a process for the duration of one request. Several workers allow overlap. For an existing synchronous catalog and modest traffic this can be a practical starting point.

An ASGI application receives scope, receive and send. A server such as Uvicorn can schedule many waiting requests on one event loop. HTTP responses use a start event with integer status followed by body events. A blocking database call inside an async handler stalls other tasks on that loop. Prefer an awaitable driver or move a suitable blocking operation to a bounded worker facility. Respect driver connection ownership and database capacity.

**Estimate.** One loop runs a blocking 40 ms lookup per request. Ignore all other work. Find its maximum requests per second. Compare four independent synchronous workers. What additional information would you need before predicting the performance of an awaitable lookup?

**FastAPI and Pydantic v2 on paper.** Assume the fixture dependency gives an already authorized caller access to East. A real service would derive permissions from verified identity.

```text
from typing import Annotated, Literal
from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI()

class Query(BaseModel):
    model_config = ConfigDict(extra="forbid")
    branch: Literal["E", "W"]
    shelf: int = Field(strict=True, ge=1, le=99)

async def allowed() -> set[str]:
    return {"E"}

@app.post("/availability")
async def lookup(body: Query, branches: Annotated[set[str], Depends(allowed)]):
    if body.branch not in branches:
        raise HTTPException(status_code=403, detail="Branch unavailable")
    return {"available": body.shelf in {3, 5}}
```

Trace E with integer 3, W with integer 3, E with string "3" and E with an extra field. Separate the body contract from the access decision. For the normal FastAPI defaults, label successful, forbidden and validation-error responses 200, 403 and 422 respectively. How could a test change the allowed set without rewriting the route? Why should the dependency avoid side effects even if the body might be rejected?

## 2 · Preserve headers and restore context (30 minutes)

This offline ASGI fixture supplies a trusted ID in a custom scope field. The inner app sends two cookies and an obsolete ID. A wrapper must preserve both cookies and supply one authoritative ID.

```python
import asyncio
from contextvars import ContextVar

current = ContextVar("current", default=b"outside")

def identify(app):
    async def wrapped(scope, receive, send):
        if scope["type"] != "http":
            return await app(scope, receive, send)
        token = current.set(scope["desk_id"])
        async def forward(event):
            if event["type"] == "http.response.start":
                pairs = [(k, v) for k, v in event.get("headers", [])
                         if k.lower() != b"x-request-id"]
                pairs.append((b"x-request-id", current.get()))
                event = dict(event, headers=pairs)
            await send(event)
        try:
            await app(scope, receive, forward)
        finally:
            current.reset(token)
    return wrapped

async def endpoint(scope, receive, send):
    await asyncio.sleep(0)
    headers = [(b"set-cookie", b"a=1"), (b"x-request-id", b"old"),
               (b"set-cookie", b"b=2")]
    await send({"type": "http.response.start", "status": 200, "headers": headers})
    await send({"type": "http.response.body", "body": current.get()})

async def run(code):
    events = []
    async def receive():
        return {"type": "http.disconnect"}
    async def send(message):
        events.append(message)
    await identify(endpoint)({"type": "http", "desk_id": code}, receive, send)
    return events[0]["headers"], events[1]["body"], current.get()

async def main():
    for result in await asyncio.gather(run(b"E1"), run(b"W2")):
        print(result)

asyncio.run(main())
```

Trace the first and second response events separately. The wrapper copies the start event and passes the body along. A dictionary keyed by header name could lose repeated values. The finally block restores the previous binding with the token from this particular set call.

**Transfer test.** Extend run to accept an app argument. Substitute a handler that raises LookupError after one await. Catch the error in the same task that called the wrapper. Demonstrate restoration to an existing outer binding. Explain why checking only from a separate parent task could miss the leak.

## 3 · Follow context across boundaries (25 minutes)

```python
import asyncio
from contextvars import ContextVar
from concurrent.futures import ThreadPoolExecutor

branch = ContextVar("branch", default="outside")

async def later():
    await asyncio.sleep(0)
    return branch.get()

async def main():
    token = branch.set("East")
    try:
        task = asyncio.create_task(later())
    finally:
        branch.reset(token)
    print(await task, branch.get())
    token = branch.set("West")
    try:
        with ThreadPoolExecutor(max_workers=1) as pool:
            print(await asyncio.get_running_loop().run_in_executor(pool, branch.get))
        print(await asyncio.to_thread(branch.get))
    finally:
        branch.reset(token)

asyncio.run(main())
```

In CPython 3.12 a new task normally copies the current context at creation. Resetting the parent afterward does not erase that copy. Tasks on one event loop usually share a thread, so threading.local cannot isolate those tasks. A fresh executor thread in this example has no branch binding. The awaited to_thread call propagates the current context. Avoid keeping unnecessary request data alive in background work.

**Trace sketch on paper.** A request ID is a local label. Distributed tracing also needs trace identity, span identity and parentage. Assume the following initialization runs once with the OpenTelemetry SDK and a classroom console exporter. The simulated carrier stands for HTTP headers.

```text
from opentelemetry import trace
from opentelemetry.propagate import inject, extract
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor, ConsoleSpanExporter

provider = TracerProvider()
provider.add_span_processor(SimpleSpanProcessor(ConsoleSpanExporter()))
tracer = provider.get_tracer("meridian")
carrier = {}
with tracer.start_as_current_span("desk"):
    inject(carrier)

with tracer.start_as_current_span("catalog", context=extract(carrier)):
    pass
provider.shutdown()
```

The provider supplies tracers and a sampling policy. A sampler helps decide what to record. A processor handles finished spans and an exporter delivers them. The synchronous console example is for explanation. In a busy service consider batching and plan how to flush or drop work under pressure.

Assume the standard W3C trace-context propagator and a sampled trace. Label the desk trace T and span A. Give catalog a new span B. Fill in its trace and parent IDs. Repeat with an empty carrier and no other active span. Which handoff would you inspect first if unrelated requests show separate root traces as expected but every catalog lookup also becomes a root?

## 4 · Set an operating budget (30 minutes)

One worker handles 200 requests per second. Each request emits four log records of 500 bytes each. Formatting consumes 100 microseconds of CPU per record. A serial blocking handler adds 0.5 ms of waiting per record. A queue holds up to 2,000 records. Use decimal units and ignore overhead beyond the given numbers.

1. Find records per second, bytes per minute, formatting CPU seconds per second, and serial handler waiting seconds per second. If the consumer stops with an empty queue and producers keep their original pace, when does the queue fill?
2. Every request produces one required outcome record and three optional debug records. Estimate indexed bytes per minute if all outcomes and an average of 10% of debug records are kept. Where must filtering occur to save formatting work? Discuss an eager f-string, delayed logging arguments and an expensive function called to build an argument.
3. Design a response to saturation that protects required evidence. State who notices dropped optional messages, how you limit indexing cost and when you would temporarily increase trace sampling. Distinguish sampling traces from retaining required logs.

Put together your gateway calculation, route table, middleware failure test, thread and task predictions, trace diagram and budget. Finish with one recommendation for a service that spends most of its time waiting for an asynchronous catalog. Then compare with the answer notes.

Use the [Pack 30 reference shelf](../week_30/README.md), [Pydantic field constraints](https://docs.pydantic.dev/latest/concepts/fields/) and [OpenTelemetry propagation](https://opentelemetry.io/docs/languages/python/propagation/). Return to the [workshops](README.md).
