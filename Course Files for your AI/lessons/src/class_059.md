---
format: deep
prereq: Lesson 058 (HTTP methods and resources), Lesson 054 (HTML text and JSON exports), Lesson 038 (exception order and cleanup) and Lesson 034 (type hints and validation).
recall-answer: **204 No Content** means the update worked and there is deliberately **no body**. There is nothing to decode: `json.loads("")` raises `JSONDecodeError` and `json.loads(None)` raises `TypeError`, so the client would report a failure for a request that succeeded. Read the status first.
recall-check: ["no content|no body|empty|nothing|none|jsondecodeerror|decode|error"]
---
**What you'll be able to do after this lesson**

- Write a small JSON contract: which shape, which keys, which types and which range.
- Tell malformed text (400) apart from well-formed JSON that breaks the contract (422).
- Explain why `True` passes `isinstance(value, int)` and how an exact type check excludes it.
- Change state only after every check passes, so that a rejected request leaves the record alone.
- Show with a test that repeating a valid update is idempotent.

**Recall · 2 minutes** In Lesson 058, a client receives `204 No Content` after a PUT. Why shouldn't it call `json.loads` on the body?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: decoded, but still wrong

Meridian's catalog service now accepts updates to the number of copies a branch holds. A client sends a JSON **list** where a book object was expected. Can the decoder succeed? Yes: `[]` is perfectly good JSON. Can the request still be wrong? Also yes: the service wanted an object with a `copies` field.

Today you'll separate two kinds of failure, **malformed text** and an **unacceptable record**, and make sure that neither one changes the stored state.

## 1 · Define the contract

Meridian's update endpoint accepts a small Unicode string that represents a JSON **object** with exactly one key, `copies`. Its value must be an **integer from 0 through 9**. Our local policy:

- text that isn't valid JSON gets **400 Bad Request**,
- valid JSON that violates the contract gets **422 Unprocessable Content**,
- success updates one existing record and returns **204** with no body.

`json.loads` decodes text into Python values: a JSON object becomes a `dict`, an array a `list`, a string a `str`, `true` and `false` become `True` and `False`, `null` becomes `None`, and a number becomes an `int` or, if it has a decimal point or an exponent, a `float`. So `json.loads("3.0")` is the float `3.0`, not the integer 3. The contract has to be checked **after** decoding, on these Python values.

**Predict.**

```quiz
Under this policy, what status does the text `[]` get?
* 422: it decodes to an empty list, which isn't the required object
- 400: it isn't valid JSON
- 204: there is nothing to reject
```

```quiz
What Python value does `json.loads('{"copies": 3.0}')` give for `copies`?
- The integer `3`
* The float `3.0`, which the contract rejects
- The string `"3.0"`
```

## 2 · Trace the write

Predict the status and the stored count after each attempt. Watch for the difference between a JSON boolean and an integer.

```python
import json
def update(text, record):
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return 400, None
    if not isinstance(data, dict) or set(data) != {"copies"}:
        return 422, None
    count = data["copies"]
    if type(count) is not int or not 0 <= count <= 9:
        return 422, None
    record["copies"] = count
    return 204, None
book = {"copies": 4}
for text in ['{', '[]', '{"copies":true}', '{"copies":0}']:
    status, body = update(text, book)
    print(status, body, book["copies"])
```

It prints `400 None 4`, `422 None 4`, `422 None 4` and `204 None 0`. The lone `{` can't be decoded, so it gets 400. `[]` decodes, but it isn't a dictionary, so it gets 422. `{"copies":true}` has the right shape, but its value is `True`.

That third case is the subtle one. In Python, `bool` is a subclass of `int`, so `isinstance(True, int)` is `True`, and `True <= 9` holds as well. An `isinstance` check would accept it and store `True` as a copy count. `type(count) is not int` asks for **exactly** `int`, so it rejects booleans. Zero passes, because the range `0 <= count <= 9` includes both ends.

The first three calls leave the count at 4, because `record["copies"] = count` runs only after the **last** check. There is no half-finished update to undo. And the `except` clause names `json.JSONDecodeError`, not `Exception`: a typo elsewhere in the function would still raise its own error instead of quietly becoming a 400.

**Predict.**

```quiz
Why does the listing use `type(count) is not int` instead of `not isinstance(count, int)`?
- `isinstance` doesn't work on values from `json.loads`
- `type` is faster, and the result is the same
* `bool` is a subclass of `int`
? `isinstance` would accept `True`.
```

```quiz
A teammate replaces the range check with `if not count or count > 9:`. Which request now gets the wrong status?
* `{"copies":0}`
- `{"copies":9}`
- `{"copies":10}`
? Zero is falsy, so it gets 422 instead of 204.
```

## 3 · Challenge the boundary

Predict, then try each of these texts on a fresh `{"copies": 4}`: `{"copies": 9}` gets 204, because the upper limit is inclusive. `{"copies": 10}` gets 422. `{"copies": 3.0}` gets 422, because the value is a float. `{"copies": "3"}` gets 422, because a quoted digit is a string. Now add a second key to an otherwise valid object, `{"copies": 3, "note": "x"}`: the set comparison `set(data) != {"copies"}` rejects it, because the decoded key set must be **exactly** `{"copies"}`.

One case gets through: `{"copies": 12, "copies": 3}`. The default decoder keeps the **last** value for a repeated key, so `json.loads` returns `{'copies': 3}`, and the update succeeds with 3. By the time your checks run, the first value is gone. A check on the resulting dictionary can't tell whether a key appeared twice in the text. If your contract must reject duplicates, check during decoding: the `object_pairs_hook` argument of `json.loads` receives every key-value pair, repeats included.

**Predict.**

```quiz
What does `update('{"copies": 12, "copies": 3}', book)` return, and what is stored?
- 422, because 12 is out of range
* 204, and the count becomes 3
- 400, because duplicate keys are invalid JSON for `json.loads`
```

```quiz
Which text gets 400 rather than 422?
- `{"copies": "3"}`
- `{}`
* `{"copies": 3`
```

## 4 · Worked example: a strict contract and a loose one

`update` is the strict version from Section 2. `loose` is a version a hurried teammate might write: it uses `isinstance`, a truthiness check and no key-set check. Each text starts from a fresh record with 4 copies. Then one record receives the same valid update twice, followed by an invalid one. Predict all nine lines, then press **Show example output**.

```runbox
# Worked example: a strict contract and a loose one
import json

def update(text, record):
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return 400, None
    if not isinstance(data, dict) or set(data) != {"copies"}:
        return 422, None
    count = data["copies"]
    if type(count) is not int or not 0 <= count <= 9:
        return 422, None
    record["copies"] = count
    return 204, None

def loose(text, record):
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return 400, None
    count = data.get("copies") if isinstance(data, dict) else None
    if not count or not isinstance(count, int) or count > 9:
        return 422, None
    record["copies"] = count
    return 204, None

for text in ['{"copies": 0}', '{"copies": true}', '{"copies": 9, "x": 1}',
             '{"copies": 10}', '{"copies": "3"}', '[4]']:
    strict_book, loose_book = {"copies": 4}, {"copies": 4}
    strict_status = update(text, strict_book)[0]
    loose_status = loose(text, loose_book)[0]
    print(f"{text:<22} strict {strict_status} {strict_book['copies']!r:<5}",
          f"loose {loose_status} {loose_book['copies']!r}")

book = {"copies": 4}
for text in ['{"copies": 7}', '{"copies": 7}', '{"copies": 12}']:
    print(update(text, book), book)
```

```output
{"copies": 0}          strict 204 0     loose 422 4
{"copies": true}       strict 422 4     loose 204 True
{"copies": 9, "x": 1}  strict 422 4     loose 204 9
{"copies": 10}         strict 422 4     loose 422 4
{"copies": "3"}        strict 422 4     loose 422 4
[4]                    strict 422 4     loose 422 4
(204, None) {'copies': 7}
(204, None) {'copies': 7}
(422, None) {'copies': 7}
```

The loose version gets three of the first six rows wrong, in both directions. It **rejects** a valid zero, because `not 0` is `True`. It **accepts** `true` and stores the boolean `True` as a copy count. And it accepts an extra key it was never meant to allow. The two versions agree on the other three rows, so a test suite with only those rows would pass the loose version.

The last three lines show state over time. The same valid update applied twice leaves the same state as applying it once, which is what makes this update **idempotent**. The invalid request then gets 422 and leaves the 7 in place. Now add `'{"copies": 3.0}'` to the first list. Predict what each version does with it.

## 5 · JSON contracts on one card

**Predict.**

```quiz
When does `update` change `record`?
* Only after the text decodes and every contract check passes
- As soon as `json.loads` succeeds
- Before the range check, then it undoes the change on failure
```

| Request text | Decodes to | Status | Stored count |
|---|---|---|---|
| `{` | nothing: `JSONDecodeError` | 400 | unchanged |
| `[]` | an empty `list` | 422 | unchanged |
| `{"copies": true}` | `{'copies': True}`, a `bool` | 422 | unchanged |
| `{"copies": 3.0}` | a `float` | 422 | unchanged |
| `{"copies": 0}` | `{'copies': 0}` | 204 | 0 |
| `{"copies": 12, "copies": 3}` | `{'copies': 3}`: the last value wins | 204 | 3 |

The rule for the day: **decode first, then check the shape, the keys, the exact type and the range, and change state only after every check passes. A falsy value can still be a valid one.**

**Independent practice** Write a `unittest.TestCase` whose `setUp` creates a fresh record with 4 copies. In one test, apply a valid update and then an invalid one, and check both status codes and the final dictionary. In another, apply the same valid update twice, and check the state after each call. In a sentence, record why the second test illustrates an idempotent update.

## 6 · Exit ticket

In two or three sentences: **Give one example for each rejection category, 400 and 422. Explain why checking whether `count` is truthy would violate the written contract.** Save your answer to `submissions/lesson_059_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the [`json.loads`](https://docs.python.org/3/library/json.html#json.loads) entry, then the conversion table under "Encoders and Decoders" and the short section on repeated names within an object. Find which Python type a JSON number with a decimal point becomes, and what `object_pairs_hook` receives. Pairs with Sections 1 and 3.

**Coming up:** HW-023, the read-only catalog, is due **{date:homework-HW-023}, 11:59 p.m. CT**. On {date:class-L060}, finish the pack with [Lesson 060: log records and handlers](class_060.html), where each update leaves a record of its outcome.

Python Standard Library · json.loads | https://docs.python.org/3/library/json.html#json.loads
