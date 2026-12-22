# HW-033
## Check the start, then every body
Labels: common
The first line makes sure that there is a start event and at least one body. After that, the loop only deals with bodies. Only the last one may finish the response, so `more_body` and `is_last` must always be different. If they are equal, the flag is wrong.
```python
def unpack(events):
    if len(events) < 2 or events[0]["type"] != "http.response.start":
        raise ValueError("expected a start event and a body")
    chunks = []
    for index in range(1, len(events)):
        event = events[index]
        if event["type"] != "http.response.body":
            raise ValueError("unexpected event")
        is_last = index == len(events) - 1
        if event.get("more_body", False) == is_last:
            raise ValueError("more_body does not fit the position")
        chunks.append(event["body"])
    return events[0]["status"], b"".join(chunks)
```
## Remember where you are
This version never asks for the length or a position. `status` says whether the response has started, and `finished` says whether it is over. So it would also work with events that arrive one by one. That is closer to what a real server does.
```python
def unpack(events):
    status = None
    body = b""
    finished = False
    for event in events:
        if finished:
            raise ValueError("an event after the final body")
        if status is None:
            if event["type"] != "http.response.start":
                raise ValueError("the start event must come first")
            status = event["status"]
        elif event["type"] == "http.response.body":
            body += event["body"]
            finished = not event.get("more_body", False)
        else:
            raise ValueError("unexpected event")
    if not finished:
        raise ValueError("the response never finished")
    return status, body
```
## Write down how it should look
The code builds the list of types and the list of flags that a correct response must have, and compares them with the real ones. There is no loop with special cases. The rules are short to read, but the error cannot tell you which event was wrong.
```python
def unpack(events):
    bodies = events[1:]
    types = [event["type"] for event in events]
    if not bodies or types != ["http.response.start"] + ["http.response.body"] * len(bodies):
        raise ValueError("expected one start event and then only bodies")
    flags = [event.get("more_body", False) for event in bodies]
    if flags != [True] * (len(bodies) - 1) + [False]:
        raise ValueError("only the last body may finish the response")
    return events[0]["status"], b"".join(event["body"] for event in bodies)
```

# LAB-30
## Wrap send with an inner function
Labels: common
`current.set` returns a token, and `reset` with this token brings the old value back. The `finally` makes sure that this happens after an error too. `dict(event, headers=kept)` builds a new dictionary, so the event of the app stays as it was.
```python
async def wrap(app, scope, receive, send):
    token = current.set(scope["request_id"])

    async def forward(event):
        if event["type"] == "http.response.start":
            kept = [(name, value) for name, value in event.get("headers", [])
                    if name != b"x-request-id"]
            kept.append((b"x-request-id", current.get().encode("ascii")))
            event = dict(event, headers=kept)
        await send(event)

    try:
        await app(scope, receive, forward)
    finally:
        current.reset(token)
```
## Handle the simple event first
Every event except the start event is passed on at once, and the function is done. The rest of the code is not indented and does one step per line. The header is prepared once at the top. It does not change while this request runs.
```python
async def wrap(app, scope, receive, send):
    request_id = scope["request_id"]
    id_header = (b"x-request-id", request_id.encode("ascii"))

    async def send_with_id(event):
        if event["type"] != "http.response.start":
            await send(event)
            return
        headers = []
        for name, value in event.get("headers", []):
            if name != b"x-request-id":
                headers.append((name, value))
        headers.append(id_header)
        changed = event.copy()
        changed["headers"] = headers
        await send(changed)

    token = current.set(request_id)
    try:
        await app(scope, receive, send_with_id)
    finally:
        current.reset(token)
```
## Change the event in a plain function
`with_request_id` takes an event and returns a new one. It does not wait for anything, so you can test it without `await` and without an app. It copies the event first and then replaces the headers in the copy. Splitting off such plain functions often makes async code easier to check.
```python
def with_request_id(event, request_id):
    headers = [pair for pair in event.get("headers", []) if pair[0] != b"x-request-id"]
    headers.append((b"x-request-id", request_id.encode("ascii")))
    changed = dict(event)
    changed["headers"] = headers
    return changed


async def wrap(app, scope, receive, send):
    async def forward(event):
        if event["type"] == "http.response.start":
            event = with_request_id(event, current.get())
        await send(event)

    token = current.set(scope["request_id"])
    try:
        await app(scope, receive, forward)
    finally:
        current.reset(token)
```
