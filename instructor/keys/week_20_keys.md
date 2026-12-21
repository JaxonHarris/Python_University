# Pack 20 · Instructor only

## HW-023 · 20 points

Routing 6, headers and bodies 6, tests 6, rationale and evidence 2. The path check takes precedence here. The Allow field tells the client which methods are permitted for a known target.

```python
import json
import unittest


def lookup(method, path, books):
    if path not in books:
        return 404, {}, None
    if method != "GET":
        return 405, {"Allow": "GET"}, None
    body = json.dumps({"title": books[path]})
    return 200, {"Content-Type": "application/json"}, body


class LookupTests(unittest.TestCase):
    def setUp(self):
        self.books = {"/books/4": 'Atlas "Bay"'}
        self.before = self.books.copy()

    def tearDown(self):
        self.assertEqual(self.books, self.before)

    def test_read(self):
        for _ in range(2):
            status, headers, body = lookup("GET", "/books/4", self.books)
            self.assertEqual(status, 200)
            self.assertEqual(headers, {"Content-Type": "application/json"})
            self.assertEqual(json.loads(body), {"title": 'Atlas "Bay"'})

    def test_missing(self):
        for method in ["GET", "PUT"]:
            self.assertEqual(lookup(method, "/books/40", self.books),
                             (404, {}, None))

    def test_method(self):
        for method in ["get", "PUT"]:
            self.assertEqual(lookup(method, "/books/4", self.books),
                             (405, {"Allow": "GET"}, None))


if __name__ == "__main__":
    unittest.main()
```

## Lab · 40 points

Parsing 10, state and response 10, logging 8, boundary tests 10, explanation and evidence 2. JSONDecodeError must be handled first because it is a ValueError subclass. assertLogs installs a temporary handler. Verify the ordinary formatter independently with a stream and exact text.

```python
import json
import logging
import unittest


def read_count(text):
    data = json.loads(text)
    if not isinstance(data, dict) or set(data) != {"available"}:
        raise ValueError("fields")
    value = data["available"]
    if type(value) is not int or not 0 <= value <= 50:
        raise ValueError("count")
    return value


def put_stock(text, stock, log):
    try:
        value = read_count(text)
    except json.JSONDecodeError:
        status = 400
    except ValueError:
        status = 422
    else:
        stock["available"] = value
        status = 204
    if status == 204:
        log.info("stock %d", status)
    else:
        log.warning("stock %d", status)
    return status, None


class StockTests(unittest.TestCase):
    def setUp(self):
        self.stock = {"available": 8}
        self.log = logging.getLogger(self.id())

    def check_call(self, text, status, count):
        with self.assertLogs(self.log, level="INFO") as seen:
            result = put_stock(text, self.stock, self.log)
        self.assertEqual(result, (status, None))
        self.assertEqual(self.stock, {"available": count})
        self.assertEqual(len(seen.records), 1)
        event = seen.records[0]
        expected = "INFO" if status == 204 else "WARNING"
        self.assertEqual(event.levelname, expected)
        self.assertEqual(event.getMessage(), f"stock {status}")

    def test_bounds(self):
        for count in [0, 50, 50]:
            self.check_call(json.dumps({"available": count}), 204, count)

    def test_malformed(self):
        self.check_call("{", 400, 8)

    def test_shape(self):
        for data in [[], {}, None, {"available": 5, "other": 1}]:
            self.check_call(json.dumps(data), 422, 8)

    def test_bad_values(self):
        for value in [-1, 51, True, False, 1.0, "4"]:
            with self.subTest(value=value):
                self.check_call(json.dumps({"available": value}), 422, 8)

    def test_preserve(self):
        self.check_call('{"available":12}', 204, 12)
        self.check_call('{"available":99}', 422, 12)
        self.check_call("", 400, 12)


if __name__ == "__main__":
    unittest.main()
```

## Quiz · 20 points

Award one point each for a conclusion and a reason.

1. PUT. It is idempotent, so repeating the same replacement has the same intended effect.
2. 201 Created with Location pointing to the new resource.
3. 405 with Allow set to GET for the known target. The absent book gives 404.
4. 204 carries no content. There is no JSON document to decode.
5. The opening brace gives 400 and the empty list 422. Neither changes 6. Only the list decodes successfully.
6. 422 and 6. A JSON Boolean becomes a Python bool, which passes isinstance(value, int).
7. 204 and 0. Zero is valid despite being falsy.
8. Only ERROR. The logger excludes DEBUG and the handler excludes INFO.
9. Propagation can deliver the same event to both handlers. Use one handler in the hierarchy or stop propagation at the child.
10. The capture uses a temporary handler. Inspect exact output from the configured handler with an in-memory stream.

## Recovery

Use homework and Q1–4 for HTTP, lab and Q5–7 for validation, lab event checks and Q8–10 for logging. Below 85% on a skill, trace a new request through routing, validation, state and event capture. Retest with a new resource and different limits under course policy.
