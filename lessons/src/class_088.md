---
format: deep
prereq: Lesson 087 (limit concurrent tasks), Lesson 086 (processes and pipes) and Lesson 085 (threads, locks and queues).
recall-answer: `gather` returned a list of **five** items in **argument order**. The `LookupError` object sat in the failing branch's own position, and the four real answers kept theirs, even though the tasks finished in a different order.
recall-check: ["five|5|list|all", "order|position|argument|input|place"]
---
**What you'll be able to do after this lesson**

- Name the two arguments of a WSGI application and the three of an ASGI application, and what each one is for.
- Trace a status, headers and body through both gateway contracts.
- Explain why a WSGI app must return an iterable of byte strings, not bare bytes.
- Use `more_body` to decide whether an ASGI response is complete.
- Match a worker model to a workload, and spot the blocking call that undermines an async server.

**Recall · 2 minutes** In Lesson 087, five branches went through `gather(..., return_exceptions=True)` and one raised `LookupError`. What did `gather` return, and in what order?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: one status page, two contracts

Meridian's catalog exposes a status page. A caller asks for it and wants a status of 200 and the bytes `b"open"`. Remember that an HTTP response has two separate parts: a **status** (200 means OK) with headers, and a **body**, the bytes themselves.

Between the network and your Python function sits a **web server**. Today you'll trace the same response through two Python **gateway contracts**, WSGI and ASGI, with no socket at all, and then choose a worker model for a particular workload.

## 1 · Identify the caller

A **web server** handles the clients: sockets, parsing and timeouts. A **gateway interface** is the agreement on how the server calls your Python application. You never call the application yourself; the server does.

**WSGI**, the older synchronous contract, calls `app(environ, start_response)`:

- `environ` is a dictionary describing the request, such as `environ["REQUEST_METHOD"]`.
- `start_response` is a callback. The app calls it with a **status string**, like `"200 OK"`, and a **list of string header pairs**, like `[("Content-Type", "text/plain")]`.
- The app then **returns an iterable** that yields **byte strings**, the body chunks.

**ASGI**, the asynchronous contract, calls `await app(scope, receive, send)`:

- `scope` is a dictionary describing the connection or request, such as `{"type": "http", "method": "GET"}`.
- `await receive()` returns the next **incoming** event, such as a piece of the request body.
- `await send(event)` emits an **outgoing** event. An `http.response.start` event carries an **integer** status and **byte** header pairs. An `http.response.body` event carries `body` bytes, and `more_body`, which defaults to `False` when it is left out.

**Predict.**

```quiz
In ASGI, what does `receive` do?
- It sends the response status back to the client
* Awaiting it returns the next incoming event, such as part of the request body
- It holds the request's path and headers as a dictionary
```

```quiz
Which pair is a valid WSGI status and header list?
- `200` and `[(b"content-type", b"text/plain")]`
- `"200 OK"` and `{"Content-Type": "text/plain"}`
* `"200 OK"` and `[("Content-Type", "text/plain")]`
```

```quiz
An ASGI body event is sent as `{"type": "http.response.body", "body": b"open"}`, with no `more_body` key. What does the server conclude?
- It must wait: a missing `more_body` means more is coming
* This is the last body event: `more_body` defaults to `False`
- The event is invalid until `more_body` is added
```

## 2 · Compare two local calls

This small harness plays the server's part. It supplies minimal dictionaries and skips request bodies for this fixed GET response. No socket opens. Predict the three printed lines, and the type of each value, before following both paths.

```python
import asyncio
def wsgi(environ, start_response):
    start_response("200 OK", [("Content-Type", "text/plain")])
    return [b"open"]
def start(status, headers):
    print(status, headers[0][0])
    return lambda chunk: None
async def asgi(scope, receive, send):
    await send({"type": "http.response.start", "status": 200,
                "headers": [(b"content-type", b"text/plain")]})
    await send({"type": "http.response.body", "body": b"open"})
async def check():
    events = []
    async def send(event):
        events.append(event)
    async def receive():
        return {"type": "http.request", "body": b""}
    await asgi({"type": "http", "method": "GET"}, receive, send)
    print(events[0]["status"], events[1]["body"])
print(b"".join(wsgi({"REQUEST_METHOD": "GET"}, start)))
asyncio.run(check())
```

The WSGI line runs first. Inside `wsgi`, the call to `start` prints the **text** status and the first header name: `200 OK Content-Type`. Then the returned list is joined into `b'open'`. The ASGI collector receives the start event first, then the body, and prints the **integer** `200` and `b'open'`. Both contracts deliver the same payload, but the types differ: a string status in WSGI, an integer in ASGI; string headers in WSGI, byte headers in ASGI.

Why a list around `b"open"`? The server **iterates** the return value and sends each item. Iterating a bytes object yields **integers**, not chunks:

```runbox
# What a server sees when it iterates a WSGI return value
def good_app(environ, start_response):
    start_response("200 OK", [("Content-Type", "text/plain")])
    return [b"open"]

def bare_app(environ, start_response):
    start_response("200 OK", [("Content-Type", "text/plain")])
    return b"open"

def start(status, headers):
    return lambda chunk: None

for app in (good_app, bare_app):
    chunks = list(app({"REQUEST_METHOD": "GET"}, start))
    print(app.__name__, chunks, type(chunks[0]).__name__)
```

```output
good_app [b'open'] bytes
bare_app [111, 112, 101, 110] int
```

A real server would reject those integers, or a careless one would send one byte per chunk. Return a list of byte strings, or yield them from a generator.

**Predict.**

```quiz
What does the first line of the gateway example print?
- `200 b'open'`
* `200 OK Content-Type`
- `b'open'`
```

```quiz
A WSGI app returns `b"open"` instead of `[b"open"]`. What does the server get when it iterates the result?
* Four integers, one per byte
- One chunk, `b"open"`
- Four one-letter strings
```

## 3 · Match the workload

A **synchronous Gunicorn worker** handles one request at a time; several worker processes serve several clients. That is straightforward for an existing WSGI application whose calls are short. An **ASGI server such as Uvicorn** runs many tasks on one event loop, which helps when requests spend most of their time **waiting**, and only if the application cooperates by awaiting.

A slow **blocking** call inside an `async def` handler stops the whole loop, exactly like the long synchronous loop in Lesson 087. Here a desk query runs beside a status check, once with a blocking sleep standing in for a synchronous database driver, and once with a cooperative wait:

```runbox
# A blocking call inside async def holds up every other task on the loop
import asyncio
import time

async def slow_desk(blocking):
    print("desk: query starts")
    if blocking:
        time.sleep(0.02)              # a synchronous driver: the loop is stuck
    else:
        await asyncio.sleep(0.02)     # a cooperative wait: the loop is free
    print("desk: query ends")

async def status_check():
    print("status: open")

async def main():
    for blocking in (True, False):
        print("blocking" if blocking else "cooperative")
        await asyncio.gather(slow_desk(blocking), status_check())

asyncio.run(main())
```

```output
blocking
desk: query starts
desk: query ends
status: open
cooperative
desk: query starts
status: open
desk: query ends
```

With the blocking call, the unrelated status check could not run until the query ended. With the awaited wait, it ran in the gap. The fix is an **async driver**, or a bounded worker arrangement for the blocking call (Lesson 089). Neither gateway makes CPU-heavy calculation disappear, either: it occupies a sync worker or the loop all the same. Compare designs using observed wait times, the number of available workers and the database **connection budget**, since more concurrent requests can mean more open connections.

**Predict.**

```quiz
A blocking database query runs directly inside an async endpoint. What happens to a second request on the same event loop?
- Nothing: `async def` makes the query cooperative
- It runs on another core while the query waits
* It is delayed until the query returns, because the loop cannot switch tasks
```

## 4 · Worked example: a split response

The lab asks you to split `open` into two byte chunks. For WSGI that means two entries in the returned iterable. For ASGI it means one start event and **two** body events, the first marked `more_body=True`. A test should check the status, the event order and the assembled bytes **independently**. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: a response split into two chunks, checked three ways
import asyncio

def wsgi(environ, start_response):
    start_response("200 OK", [("Content-Type", "text/plain")])
    return [b"op", b"en"]

async def asgi(scope, receive, send):
    await send({"type": "http.response.start", "status": 200,
                "headers": [(b"content-type", b"text/plain")]})
    await send({"type": "http.response.body", "body": b"op", "more_body": True})
    await send({"type": "http.response.body", "body": b"en"})

def assemble(events):
    if not events or events[0]["type"] != "http.response.start":
        return "no start"
    body = b""
    for event in events[1:]:
        body += event["body"]
        if not event.get("more_body", False):
            return events[0]["status"], body
    return "incomplete"

async def collect():
    events = []
    async def send(event):
        events.append(event)
    async def receive():
        return {"type": "http.request", "body": b""}
    await asgi({"type": "http", "method": "GET"}, receive, send)
    return events

print(b"".join(wsgi({"REQUEST_METHOD": "GET"}, lambda s, h: None)))
events = asyncio.run(collect())
print([e["type"].split(".")[-1] for e in events])
print(assemble(events))
print(assemble(events[:2]))
```

```output
b'open'
['start', 'body', 'body']
(200, b'open')
incomplete
```

The WSGI side joins `b"op"` and `b"en"` into `b'open'`. The ASGI events arrive as start, body, body. `assemble` keeps reading body events until one has `more_body` false; the last event left the key out, so `event.get("more_body", False)` treats it as final, and the result is `(200, b'open')`.

The last line passes only the first two events: a start and a body with `more_body=True`. That body **promised** another one, so the response is not complete, however reasonable `b"op"` looks. A checker that just joined whatever bodies it had would have reported `b"op"` as a finished response.

Now change the second body event to `"more_body": True` as well, and predict the third line before you run it.

## 5 · Two gateway contracts on one card

**Predict.**

```quiz
A caller receives a start event and one body event with `more_body=True`, then nothing more. Is the response complete?
- Yes: a start and a body are always a whole response
- Yes, as long as the status is 200
* No: `more_body=True` promises at least one further body event
```

| | WSGI | ASGI |
|---|---|---|
| call | `app(environ, start_response)` | `await app(scope, receive, send)` |
| request details | `environ` dictionary | `scope` dictionary; body through `receive` |
| status | text, `"200 OK"` | integer, `200` |
| headers | list of `str` pairs | list of `bytes` pairs |
| body | returned iterable of `bytes` chunks | `http.response.body` events; `more_body` defaults to `False` |
| typical server | Gunicorn sync workers | Uvicorn event loop |

The rule for the day: **WSGI returns an iterable of byte chunks after calling `start_response`; ASGI sends a start event, then body events until `more_body` is false. An async server helps only while every handler awaits instead of blocking.**

**Independent practice** Write a WSGI app that yields `b"op"` and `b"en"` from a generator instead of returning a list, and check that the harness still joins `b'open'`. Then extend `assemble` to reject a body event that arrives before the start, and a second start event. Write one assertion for each of: the status, the event order and the assembled bytes.

## 6 · Exit ticket

In two or three sentences: **Name the two WSGI arguments and the three ASGI arguments. Recommend one gateway for a service with many cooperative waits, and explain which blocking operation could undermine the choice.** Save your answer to `submissions/lesson_088_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [WSGI reference utilities](https://docs.python.org/3.12/library/wsgiref.html), the `wsgiref` module. Read the example application near the end of the page and the `wsgiref.validate` checker, and find where it insists on a list of header tuples and byte-string body chunks. Pairs with Sections 1 and 2.

**Coming up:** HW-033, response envelope checks, is due **{date:homework-HW-033}, 11:59 p.m. CT**; its `unpack` grows out of today's `assemble`. On {date:class-L089}, continue with [Lesson 089: keep request context separate](class_089.html).

Python 3.12 · WSGI reference utilities | https://docs.python.org/3.12/library/wsgiref.html
