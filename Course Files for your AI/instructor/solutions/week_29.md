# HW-032
## Check every message as it arrives
Labels: common
The set answers "do I know this ID?" and the dictionary answers "did I see it before?". A wrong message stops the work at once, and the text of the error names the batch. After the loop, only one thing can still be wrong: a result is missing.
```python
def reconcile(expected, messages):
    known = set(expected)
    received = {}
    for batch_id, subtotal in messages:
        if batch_id not in known:
            raise ValueError(f"unknown batch: {batch_id}")
        if batch_id in received:
            raise ValueError(f"second result for batch: {batch_id}")
        received[batch_id] = subtotal
    if len(received) != len(known):
        raise ValueError("at least one result is missing")
    return [received[batch_id] for batch_id in expected]
```
## Cross names off a waiting list
The set starts with every expected ID and gets smaller with each message. An ID that is not waiting is either unknown or came twice. Whatever is left at the end is missing, so the error can list exactly those names. One set does the work of all three checks.
```python
def reconcile(expected, messages):
    waiting = set(expected)
    subtotals = {}
    for batch_id, subtotal in messages:
        if batch_id not in waiting:
            raise ValueError(f"unknown or repeated batch: {batch_id}")
        waiting.discard(batch_id)
        subtotals[batch_id] = subtotal
    if waiting:
        raise ValueError(f"still missing: {sorted(waiting)}")
    return [subtotals[batch_id] for batch_id in expected]
```
## Compare two sorted lists
If the sorted IDs are the same on both sides, nothing is unknown, missing or doubled. One comparison covers all the rules. `list(messages)` comes first, because an iterator can be read only once. The error cannot say which batch is wrong, and the check waits until all messages have arrived.
```python
def reconcile(expected, messages):
    rows = list(messages)
    if sorted(batch_id for batch_id, _ in rows) != sorted(expected):
        raise ValueError("the received batches are not the expected ones")
    subtotals = dict(rows)
    return [subtotals[batch_id] for batch_id in expected]
```
## Subtract one counter from another
Labels: preview L102
A `Counter` is a dictionary that counts things. Subtracting two of them shows what one side has too much. So this version finds unknown, repeated and missing IDs with two minus signs, and the error can list them all by name.
```python
from collections import Counter


def reconcile(expected, messages):
    rows = list(messages)
    received = Counter(batch_id for batch_id, _ in rows)
    extra = received - Counter(expected)
    missing = Counter(expected) - received
    if extra or missing:
        raise ValueError(f"extra: {sorted(extra)}, missing: {sorted(missing)}")
    subtotals = dict(rows)
    return [subtotals[batch_id] for batch_id in expected]
```

# LAB-29
## Ask through an inner function
Labels: common
`ask` handles one request, and `gather` runs all of them together. The inner function can use `gate` and `fetch` without extra arguments. `async with` takes a permit and gives it back on every way out, even after an error. `gather` keeps the order of the requests.
```python
async def collect(codes, fetch, limit):
    if limit < 1:
        raise ValueError("the limit must be at least 1")
    gate = asyncio.Semaphore(limit)

    async def ask(code):
        async with gate:
            try:
                return code, await fetch(code)
            except LookupError:
                return code, None

    return await asyncio.gather(*(ask(code) for code in codes))
```
## Collect the values, then add the codes
The helper stands outside and returns only a value, so you can test it alone. `gather` answers in the order of the calls. That is why `zip` can put each code and its value together at the end. It is safe only because `gather` promises that order.
```python
async def value_or_none(code, fetch, gate):
    try:
        async with gate:
            return await fetch(code)
    except LookupError:
        return None


async def collect(codes, fetch, limit):
    if limit < 1:
        raise ValueError("the limit must be at least 1")
    gate = asyncio.Semaphore(limit)
    calls = []
    for code in codes:
        calls.append(value_or_none(code, fetch, gate))
    values = await asyncio.gather(*calls)
    return list(zip(codes, values))
```
## Sort out the errors afterwards
With `return_exceptions=True`, `gather` puts errors into the list of results instead of raising them. A normal loop then decides: a `LookupError` becomes `None`, and any other error is raised. One difference matters. This version reports an unexpected error only after all requests have finished.
```python
async def collect(codes, fetch, limit):
    if limit < 1:
        raise ValueError("the limit must be at least 1")
    gate = asyncio.Semaphore(limit)

    async def ask(code):
        async with gate:
            return await fetch(code)

    results = await asyncio.gather(*(ask(code) for code in codes), return_exceptions=True)
    pairs = []
    for code, result in zip(codes, results):
        if isinstance(result, LookupError):
            result = None
        if isinstance(result, Exception):
            raise result
        pairs.append((code, result))
    return pairs
```
