# HW-027
## Fix the comparison
Labels: common
"Reaches or exceeds" means `>=`. That one character is the whole difference from `original`. `enumerate` gives the position and the value together, and the function returns at the first match.
```python
def first_crossing(sizes, limit):
    for i, value in enumerate(sizes):
        if value >= limit:
            return i
    return None
```
## Walk with your own counter
The loop runs as long as the queues are still below the limit. When it stops, there are two possibilities: `i` points at the first match, or the list is finished. The order in the condition matters. The check of the length must come first, or `sizes[i]` could run past the end.
```python
def first_crossing(sizes, limit):
    i = 0
    while i < len(sizes) and sizes[i] < limit:
        i += 1
    if i == len(sizes):
        return None
    return i
```
## Take the first match from a generator
The expression in brackets describes all matching positions, but works out only as many as you ask for. `next` asks for the first one and stops there. Its second value, `None`, is the answer when there is no match.
```python
def first_crossing(sizes, limit):
    matches = (i for i, value in enumerate(sizes) if value >= limit)
    return next(matches, None)
```

# LAB-24
## Add up in a dictionary
Labels: common
The first loop reads each row once and keeps a running total for each branch. After that, every request is a quick lookup. `.get(code, 0)` does two jobs: it starts a new total at 0, and it answers 0 for a branch without rows.
```python
def summarize(rows, requests):
    totals = {}
    for code, count in rows:
        totals[code] = totals.get(code, 0) + count
    return [totals.get(code, 0) for code in requests]
```
## Prepare only what was asked for
The dictionary starts with a 0 for every requested branch. Rows of other branches are ignored, so it never grows larger than the list of requests. That helps when there are thousands of branches and only a few questions.
```python
def summarize(rows, requests):
    totals = {code: 0 for code in requests}
    for code, count in rows:
        if code in totals:
            totals[code] += count
    return [totals[code] for code in requests]
```
## Group first, add up later
Each branch gets a list of its counts. The totals are worked out only when they are needed. This takes more memory, but the single deliveries are still there, for example to show the largest one or the number of deliveries.
```python
def summarize(rows, requests):
    deliveries = {}
    for code, count in rows:
        if code not in deliveries:
            deliveries[code] = []
        deliveries[code].append(count)
    result = []
    for code in requests:
        result.append(sum(deliveries.get(code, [])))
    return result
```
## A dictionary that starts at zero
Labels: preview L133
`defaultdict(int)` creates a missing entry with the value 0 the moment you use it. So the loop needs no `.get()`. Watch out for one side effect: asking for an unknown branch with square brackets also adds it to the dictionary.
```python
from collections import defaultdict


def summarize(rows, requests):
    totals = defaultdict(int)
    for code, count in rows:
        totals[code] += count
    return [totals[code] for code in requests]
```
