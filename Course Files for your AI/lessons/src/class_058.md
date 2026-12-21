---
format: deep
prereq: Lesson 057 (statement and branch coverage), Lesson 054 (HTML text and JSON exports), Lesson 016 (totals by key) and Lesson 014 (tuples and unpacking).
recall-answer: A set such as **5 and 12** (or 0 and 100) reaches every line and both outcomes, yet `changed` agrees with the rule on both counts. Add the boundary, **ten**, with the expected value **3** taken from the written rule, and the `>` mistake fails.
recall-check: ["10|ten|boundar|threshold"]
---
**What you'll be able to do after this lesson**

- Name the parts of an HTTP request and response, and tell a resource from a representation.
- Choose among GET, POST, PUT, PATCH and DELETE, and say which ones are idempotent.
- Read a status code by its first digit, and explain 200, 201, 204, 404 and 405.
- Simulate a small endpoint in memory that returns a status, headers and a body.
- Check the status before you use a response body.

**Recall · 2 minutes** In Lesson 057, which test set reaches both outcomes of `slots` but misses the `>` mistake, and which input would you add to catch it?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: one title, two desks

Meridian Library is planning a small catalog service. The front desk needs one book's title so that it can print a slip. The cataloging desk wants to **change** that title after a correction. Both desks talk about the same book, so they should use the same address, `/books/7`. What tells the service whether a desk wants to read the title or replace it?

Today you'll model a request as a **method** and a **path**, pick the right method for each job and read the **status** before you touch the response body. Everything runs in memory: no network, no server, no packets.

## 1 · Map a resource

On the web, a **client** sends an HTTP **request** to a **server**, and the server sends back a **response**. A URL such as `https://catalog.example/books/7` names a scheme, a host, an optional port and a **path**. Our simulation keeps only the method and the path.

A **resource** is the thing being addressed, such as book 7. A **representation** is the data sent about it, such as `{"title": "Atlas"}`. **REST** is an architectural style built on a few constraints: a uniform interface, separate client and server responsibilities, stateless requests, cacheable responses and layers. *Stateless* means that each request carries everything needed to process it. The server can still store books; it just doesn't remember a conversation between requests.

The method says what the client wants done to the resource:

- **GET** retrieves a representation, and changes nothing.
- **POST** asks a resource to process the supplied content, often to create a new member of a collection such as `/books`.
- **PUT** creates or replaces the whole state at a target the client chose.
- **PATCH** applies a partial change.
- **DELETE** removes the association between the target and its current state.

A method is **idempotent** when repeating an identical request has the same intended effect as sending it once. GET, PUT and DELETE are idempotent. POST is not: sending the same POST twice may create two entries.

**Predict.**

```quiz
The cataloging desk knows the path `/books/7` and wants to replace the book's whole record. Which method fits?
* PUT
- POST
- GET
```

```quiz
A network error hides the reply, so a client resends the same request. Which repeat could create a second book?
- `PUT /books/7`
* `POST /books`
- `GET /books/7`
```

## 2 · Read three responses

This function simulates a read-only endpoint in memory. It returns a tuple of three parts: a status, a dictionary of headers and a body. Predict the status, headers and body for each request.

```python
from http import HTTPStatus
books = {"/books/7": "Atlas"}
def dispatch(method, path):
    if path not in books:
        return HTTPStatus.NOT_FOUND, {}, None
    if method != "GET":
        return HTTPStatus.METHOD_NOT_ALLOWED, {"Allow": "GET"}, None
    return HTTPStatus.OK, {}, books[path]
for request in [("GET", "/books/7"), ("GET", "/books/9"), ("PUT", "/books/7")]:
    status, headers, body = dispatch(*request)
    print(status.value, headers, body)
```

It prints `200 {} Atlas`, then `404 {} None`, then `405 {'Allow': 'GET'} None`. The existing book returns **200 OK** with its title as the body. The missing path returns **404 Not Found**. The PUT asks for an operation that this resource doesn't support, so it gets **405 Method Not Allowed**, and the `Allow` header lists the methods it does support. HTTP requires a 405 response to include `Allow`, so that the client knows what it may try instead.

`dispatch(*request)` unpacks each pair into the `method` and `path` parameters, and the loop unpacks the returned tuple into three names. `HTTPStatus` members are integers with names, so `HTTPStatus.OK == 200` is `True`. The example prints `status.value` because `print(status)` shows `HTTPStatus.OK` on Python 3.9 and 3.10, but `200` on 3.11 and later. Asking for `.value` gives the same output everywhere.

The order of the checks matters. The path is checked first, so a PUT to a book that doesn't exist gets 404, not 405.

**Predict.**

```quiz
What does `dispatch("DELETE", "/books/7")` return?
- 404, `{}` and `None`
- 200, `{}` and `'Atlas'`
* 405, `{'Allow': 'GET'}` and `None`
```

```quiz
What does `dispatch("PUT", "/books/9")` return?
* 404, because the path check comes first
- 405, because PUT isn't allowed
- 200, because PUT creates the book
```

## 3 · Choose the next step

The first digit of a status code groups the responses:

- **1xx** informational, such as 100 Continue,
- **2xx** success, such as 200 OK, 201 Created and 204 No Content,
- **3xx** redirection, such as 301 Moved Permanently,
- **4xx** a client error, such as 404 and 405,
- **5xx** a server error, such as 500 Internal Server Error.

A client should read the status **before** it uses the body. **201 Created** means that a new resource exists, and its `Location` header can give the new resource's path. **204 No Content** means that the request worked and there is deliberately no body.

Here is a common bug. A client always calls `json.loads(body)` on the reply. After a successful PUT the service answers 204 with no body, and the client crashes: `json.loads("")` raises `json.JSONDecodeError`, and `json.loads(None)` raises `TypeError`. The request succeeded, but the client reports a failure. To diagnose it, print the status and the body's `repr` before decoding. The fix is to decode only when the status says there is a representation, such as 200.

**Predict.**

```quiz
A client receives `204 No Content` after an update. What should it do with the body?
- Decode it with `json.loads` to read the new title
* Skip decoding: there is no content to decode
- Treat 204 as an error, because there is no body
```

```quiz
Which status would you expect after a POST that created `/books/8`?
- 200, with the path in the body
- 204, with no headers
* 201, with `Location: /books/8`
```

## 4 · Worked example: create, read, replace and refuse

This endpoint supports a little more: POST to the `/books` collection creates a book and returns 201 with a `Location`, GET returns a JSON representation and PUT replaces a book and returns 204. The `client` function decodes the body **only** for 200. Predict all eight lines, then press **Show example output**.

```runbox
# Worked example: create, read, replace and refuse
import json
from http import HTTPStatus

books = {"/books/7": {"title": "Atlas"}}

def dispatch(method, path, body=None):
    if path == "/books" and method == "POST":
        new_path = f"/books/{7 + len(books)}"
        books[new_path] = json.loads(body)
        return HTTPStatus.CREATED, {"Location": new_path}, None
    if path not in books:
        return HTTPStatus.NOT_FOUND, {}, None
    if method == "GET":
        return HTTPStatus.OK, {}, json.dumps(books[path])
    if method == "PUT":
        books[path] = json.loads(body)
        return HTTPStatus.NO_CONTENT, {}, None
    return HTTPStatus.METHOD_NOT_ALLOWED, {"Allow": "GET, PUT"}, None

def client(method, path, body=None):
    status, headers, text = dispatch(method, path, body)
    data = json.loads(text) if status == HTTPStatus.OK else None
    print(method, path, status.value, status.phrase, headers, data)
    return headers

where = client("POST", "/books", '{"title": "Bay"}')["Location"]
client("GET", where)
client("POST", "/books", '{"title": "Bay"}')
client("PUT", where, '{"title": "Bay Guide"}')
client("PUT", where, '{"title": "Bay Guide"}')
client("GET", where)
allowed = client("DELETE", "/books/7")
assert allowed == {"Allow": "GET, PUT"}
print(len(books), sorted(books))
```

```output
POST /books 201 Created {'Location': '/books/8'} None
GET /books/8 200 OK {} {'title': 'Bay'}
POST /books 201 Created {'Location': '/books/9'} None
PUT /books/8 204 No Content {} None
PUT /books/8 204 No Content {} None
GET /books/8 200 OK {} {'title': 'Bay Guide'}
DELETE /books/7 405 Method Not Allowed {'Allow': 'GET, PUT'} None
3 ['/books/7', '/books/8', '/books/9']
```

The client never guesses the new path: it reads `Location` from the 201 and uses it for the GET. Resending the identical POST created a **second** book, `/books/9`, which is why retrying a creation needs care. Sending the identical PUT twice left the same state as sending it once, and the final GET shows it. The two 204 responses carry no body, and the client didn't try to decode one. The DELETE gets 405 with an `Allow` header, which the `assert` checks.

`status.phrase` gives the standard reason phrase, such as `Created`. Now change the client so that it calls `json.loads(text)` for **every** response, and predict which line fails first and with which exception.

## 5 · Methods and statuses on one card

**Predict.**

```quiz
What is the difference between 404 and 405 in today's examples?
* 404: the path names no resource; 405: the resource exists but doesn't support that method
- 404: the method is wrong; 405: the path is wrong
- They mean the same thing, and 405 is just newer
```

| Status or method | Meaning | What the client does next |
|---|---|---|
| GET | read a representation | safe to repeat |
| POST to a collection | create a member | a repeat may create another |
| PUT to a known path | replace the whole state | a repeat leaves the same state |
| 200 OK | success with a body | decode the body |
| 201 Created | a new resource exists | follow `Location` |
| 204 No Content | success with no body | don't decode anything |
| 404 Not Found | no resource at that path | check the path |
| 405 Method Not Allowed | wrong method for a real resource | read `Allow` |

The rule for the day: **the path names the resource and the method says what to do with it. Read the status, and the headers it promises, before you use the body.**

**Independent practice** On paper, draw a POST to `/books` followed by a GET of the new path. Write the 201 response with its `Location`, and a representation for the second response. Then compare retrying the creation with retrying the read. Finally, in a scratch copy of the Section 2 listing, add an assertion that checks the `Allow` header of the 405 response, and a second one that checks that a PUT to a missing book still gets 404.

## 6 · Exit ticket

In two or three sentences: **Explain the difference between 404 and 405. Which part of the response would you inspect before displaying a title, and why?** Save your answer to `submissions/lesson_058_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the [`HTTPStatus`](https://docs.python.org/3/library/http.html#http.HTTPStatus) entry in the `http` documentation. Find the table of codes, and the `value`, `phrase` and `description` attributes. Then read the short section on [405 Method Not Allowed](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.6) in HTTP Semantics (RFC 9110), and find what it says about `Allow`. Pairs with Sections 2 and 3.

**Coming up:** HW-023, the read-only catalog, is due **{date:homework-HW-023}, 11:59 p.m. CT**. On {date:class-L059}, continue with [Lesson 059: JSON contracts and state](class_059.html), where a request body must pass a contract before it changes anything.

Python Standard Library · HTTPStatus | https://docs.python.org/3/library/http.html#http.HTTPStatus
