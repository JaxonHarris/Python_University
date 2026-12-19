# Workshop 8 · Follow a book through an API

After [Pack 20](../week_20/README.md) · Python 3.9+ · Four 20-minute blocks and a 30-minute challenge. Run each Python example separately. Predict requests and responses first. The examples construct objects and call local functions only. Use no network, accounts or additional packages.

## A · Identify the destination

A URI identifies a resource. A URL is a URI that also describes a way to locate it. Compare the name `urn:meridian:book:7` with a URL containing a scheme and network location. These are fictional identifiers. A domain name can resolve to network addresses. An IP address identifies a network interface in context, while a port helps select a service on the host. A protocol defines how the peers communicate.

```python
from urllib.parse import urlsplit
from urllib.request import Request

url = "https://catalog.invalid:8443/books/7?view=short#cover"
parts = urlsplit(url)
request = Request(url, headers={"Accept": "application/json"}, method="GET")
print(parts.scheme, parts.hostname, parts.port)
print(request.get_method(), request.selector, request.get_header("Accept"))
print(parts.fragment)
```

The client prepares a request. The server would interpret the path and query. The fragment is for the client and stays outside the request target. Constructing a Request performs no lookup or transmission. Compare the requested representation in Accept with Content-Type, which describes the actual content sent.

**Trace.** Mark the scheme, hostname, explicit port, resource path, query and fragment. Predict parts.port when the explicit port is omitted. The ordinary HTTPS default is 443 even though the parser reports no explicit value.

## B · Choose the operation

TCP establishes a connection and presents a reliable ordered byte stream. UDP sends datagrams without a built-in guarantee of delivery or order. HTTP/1.1 commonly uses persistent TCP connections and text-based message framing. HTTP/2 multiplexes binary streams over a connection. HTTP/3 uses QUIC over UDP, providing reliable streams above the datagram layer. Method and status meanings carry across these versions.

REST separates client and server responsibilities. A uniform interface lets clients act on resources through representations. Each request supplies the context needed to process it. A response should indicate whether it can be reused by a cache. A layered system can place intermediaries between the parties. A database can retain book state between otherwise stateless requests.

| Intended action | Example | Response to inspect |
|---|---|---|
| Create a book | POST /books | 201 with Location |
| Read it | GET /books/7 | 200 with a representation |
| Replace it | PUT /books/7 | 204 when this service returns no body |
| Modify selected fields | PATCH /books/7 | Check the agreed patch format and response |
| Remove it | DELETE /books/7 | 204 here, then a later GET can give 404 |

**Trace.** Classify 100, 200, 301, 404 and 503 by their first digit. Identify when the final response is still pending. Discuss why a lost response to POST leaves the client uncertain about creation. Repeating DELETE may produce a different status even though the book stays absent.

## C · Put the transport behind a function

This toy service models one slot. It accepts well-formed fixture bodies by assumption. The injected transport receives a method, path and optional text. Trace every change to the dictionary.

```python
import json
from http import HTTPStatus

def service():
    store = {}
    def send(method, path, body=None):
        if method == "POST" and path == "/books":
            if store:
                return 409, {}, None
            store["/books/7"] = json.loads(body)
            return 201, {"Location": "/books/7"}, None
        if path not in store:
            return 404, {}, None
        if method == "GET":
            return 200, {"Content-Type": "application/json"}, json.dumps(store[path])
        if method == "PUT":
            store[path] = json.loads(body)
            return 204, {}, None
        if method == "DELETE":
            del store[path]
            return 204, {}, None
        return 405, {"Allow": "GET, PUT, DELETE"}, None
    return send

send = service()
status, headers, _ = send("POST", "/books", json.dumps({"title": "Map"}))
if status != HTTPStatus.CREATED:
    raise ValueError("create failed")
path = headers["Location"]
print(status, path)
print(json.loads(send("GET", path)[2])["title"])
print(send("PUT", path, json.dumps({"title": "Bay"}))[0])
print(json.loads(send("GET", path)[2])["title"])
print(send("DELETE", path)[0], send("GET", path)[0])
```

The two direct reads assume success in a fixed trace. A real client must check both. A malformed success body is a separate failure from a missing resource. Never decode an absent 204 body as JSON.

**Change request.** Insert a second POST before deletion. Check whether it overwrites the first title. Try PATCH and inspect Allow. Explain why a client should follow a documented Location instead of predicting the next identifier.

## D · Compare client interfaces on paper

With urllib, a request object represents the outgoing operation. A real HTTP response supplies a status and bytes from read. A caller must handle HTTPError and transport failures. With third-party Requests a response has status_code, headers and a json method. Check status before decoding, because a valid JSON document may describe a failure. In either library plan finite timeouts and distinguish transport failures from invalid records.

This optional Requests example is for reading only. Preparing the object serializes the payload without sending it.

```text
from requests import Request
draft = Request("PUT", "https://catalog.invalid/books/7",
                json={"title": "Bay"}).prepare()
print(draft.method, draft.headers["Content-Type"])
```

The prepared method is PUT and the JSON body is labeled application/json. The course uses an injected send function to test behavior with no third-party dependency. Draw the adapter that would turn a response into our three-field tuple. Identify where to handle a timeout and where to reject a missing title.

## Transfer · A book client

Submit S3-W8 as one module and tests. Use the local service above or a recording substitute with the same signature. Never contact a real host.

1. Implement `cycle(send)`. Create the title Map. Require 201 and the exact local Location /books/7. Read it, replace it with Bay, read again, delete and confirm absence. Return the two observed titles as a tuple.
2. Require status 200 and Content-Type exactly application/json for both reads. Require a JSON object with exactly the expected title field and value. Require 204 with body None for replacement and deletion, and 404 on the final read.
3. On any unexpected response raise ValueError immediately. Let a TimeoutError from send reach the caller. Never retry a failed creation automatically. Assume response tuples contain an integer, a header dictionary and either text or None.
4. Check the exact method and path sequence, serialized payloads, unexpected Location, invalid JSON, wrong title, an unexpected body and a timeout. Explain the difference between a timeout and 404.

**Rubric · 20 points.** Five each for method choice, response checks, stopping on failure, and independent evidence with explanation. Reassess with a different path and two changed titles under [course policy](../../POLICIES.md).

References checked Dec 17, 2026. See [URI terminology](https://www.rfc-editor.org/rfc/rfc3986#section-1.1.3), [HTTP evolution](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Evolution_of_HTTP), [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html), [urllib requests](https://docs.python.org/3/library/urllib.request.html#urllib.request.Request) and [Requests preparation](https://requests.readthedocs.io/en/latest/user/advanced/#prepared-requests).
