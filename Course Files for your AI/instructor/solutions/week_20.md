# HW-023
## Turn requests away one by one
Labels: common
The order follows the task: first the path, then the method. Each problem returns its own answer at once, so the last lines can build the good answer. `json.dumps` takes care of quotes inside a title.
```python
def lookup(method, path, books):
    if path not in books:
        return 404, {}, None
    if method != "GET":
        return 405, {"Allow": "GET"}, None
    body = json.dumps({"title": books[path]})
    return 200, {"Content-Type": "application/json"}, body
```
## One chain, one return
Status, headers and body are set in one `if` / `elif` / `else` chain and returned together at the end. A single `return` is useful when something must happen for every answer, for example writing a log line just before it.
```python
def lookup(method, path, books):
    headers = {}
    body = None
    if path not in books:
        status = 404
    elif method != "GET":
        status = 405
        headers["Allow"] = "GET"
    else:
        status = 200
        headers["Content-Type"] = "application/json"
        body = json.dumps({"title": books[path]})
    return status, headers, body
```
## Try the lookup, use the named codes
`books[path]` raises `KeyError` for an unknown path, and the `except` turns that into 404. `HTTPStatus` gives every code a readable name, and `.value` is the plain number the task asks for.
```python
from http import HTTPStatus


def lookup(method, path, books):
    try:
        title = books[path]
    except KeyError:
        return HTTPStatus.NOT_FOUND.value, {}, None
    if method == "GET":
        return HTTPStatus.OK.value, {"Content-Type": "application/json"}, json.dumps({"title": title})
    return HTTPStatus.METHOD_NOT_ALLOWED.value, {"Allow": "GET"}, None
```

# LAB-20
## Decide the status, then write one log line
Labels: common
Reading and checking happen in `read_count`. `put_stock` turns each outcome into a status. `JSONDecodeError` stands first because it is a special kind of `ValueError`. The log line is written in one place, after the decision, so every call logs exactly once.
```python
def read_count(text):
    data = json.loads(text)
    if not isinstance(data, dict) or set(data) != {"available"}:
        raise ValueError("send exactly the field available")
    count = data["available"]
    if type(count) is not int or not 0 <= count <= 50:
        raise ValueError("available must be a whole number from 0 to 50")
    return count


def put_stock(text, stock, log):
    try:
        count = read_count(text)
    except json.JSONDecodeError:
        status = 400
    except ValueError:
        status = 422
    else:
        stock["available"] = count
        status = 204
    if status == 204:
        log.info("stock %d", status)
    else:
        log.warning("stock %d", status)
    return status, None
```
## Finish each case where it happens
Every branch logs and returns by itself. You can read one case from start to end without looking at the others. In `read_count` the good number returns first, and one `raise` at the end covers everything else.
```python
def read_count(text):
    data = json.loads(text)
    if isinstance(data, dict) and list(data) == ["available"]:
        count = data["available"]
        if type(count) is int and count in range(51):
            return count
    raise ValueError("send only available, with a whole number from 0 to 50")


def put_stock(text, stock, log):
    try:
        count = read_count(text)
    except json.JSONDecodeError:
        log.warning("stock %d", 400)
        return 400, None
    except ValueError:
        log.warning("stock %d", 422)
        return 422, None
    stock["available"] = count
    log.info("stock %d", 204)
    return 204, None
```
## Choose the logging function
Functions are values, so `write` can point to `log.warning` or `log.info`. It starts as a warning and changes only when the update worked. The checks in `read_count` stand one per line, each with its own message.
```python
def read_count(text):
    data = json.loads(text)
    if not isinstance(data, dict):
        raise ValueError("send a JSON object")
    if len(data) != 1 or "available" not in data:
        raise ValueError("send exactly the field available")
    count = data["available"]
    if isinstance(count, bool) or not isinstance(count, int):
        raise ValueError("available must be a whole number")
    if count < 0 or count > 50:
        raise ValueError("available must be 0 to 50")
    return count


def put_stock(text, stock, log):
    write = log.warning
    try:
        stock["available"] = read_count(text)
    except json.JSONDecodeError:
        status = 400
    except ValueError:
        status = 422
    else:
        status = 204
        write = log.info
    write("stock %d", status)
    return status, None
```
