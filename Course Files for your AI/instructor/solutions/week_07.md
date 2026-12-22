# HW-010
## Count the probes, loop over the positions
Labels: common
`range(len(ids))` gives every position in order. `probes` goes up once for each position you look at. The first search returns inside the loop. The last search keeps the newest match and returns after the loop.
```python
def first_scan(ids, target):
    probes = 0
    for i in range(len(ids)):
        probes += 1
        if ids[i] == target:
            return i, probes
    return -1, probes


def last_scan(ids, target):
    found = -1
    probes = 0
    for i in range(len(ids)):
        probes += 1
        if ids[i] == target:
            found = i
    return found, probes
```
## One counter for two jobs
Before each look, the number of probes so far is also the next position: after 0 probes you look at index 0. So one variable is enough. A `while` loop makes that visible. Take care with the order: read the position first, then add 1.
```python
def first_scan(ids, target):
    probes = 0
    while probes < len(ids):
        if ids[probes] == target:
            return probes, probes + 1
        probes += 1
    return -1, probes


def last_scan(ids, target):
    found = -1
    probes = 0
    while probes < len(ids):
        if ids[probes] == target:
            found = probes
        probes += 1
    return found, probes
```
## Loop over the values
`for value in ids` hands you the IDs themselves, so the position has to come from the counter: it is one less than the probes so far. The last search collects every matching position and takes the last one, `matches[-1]`. An empty list means a miss.
```python
def first_scan(ids, target):
    probes = 0
    for value in ids:
        probes += 1
        if value == target:
            return probes - 1, probes
    return -1, probes


def last_scan(ids, target):
    matches = []
    probes = 0
    for value in ids:
        if value == target:
            matches.append(probes)
        probes += 1
    if matches:
        return matches[-1], probes
    return -1, probes
```
## Get position and value together
Labels: preview L100
`enumerate(ids)` hands you a pair on every pass: the position and the value. You no longer need `range(len(ids))` or `ids[i]`, and most Python programmers write loops like this one.
```python
def first_scan(ids, target):
    for i, value in enumerate(ids):
        if value == target:
            return i, i + 1
    return -1, len(ids)


def last_scan(ids, target):
    found = -1
    probes = 0
    for i, value in enumerate(ids):
        probes += 1
        if value == target:
            found = i
    return found, probes
```

# LAB-07
## Return as soon as you know
Labels: common
Both searches leave the function at the moment they find the target. In `binary`, the bounds `low` and `high` are both still possible positions, so the loop runs while `low <= high`, and `mid` itself is always left out of the next pass.
```python
def linear(ids, target):
    probes = 0
    for i in range(len(ids)):
        probes += 1
        if ids[i] == target:
            return i, probes
    return -1, probes


def binary(ids, target):
    low = 0
    high = len(ids) - 1
    probes = 0
    while low <= high:
        mid = (low + high) // 2
        value = ids[mid]
        probes += 1
        if value == target:
            return mid, probes
        if value < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, probes
```
## Remember the answer, return once
`found` starts at -1, the answer for a miss. The loops also stop when `found` changes, so each function has a single `return` at the end. That helps when you want to print or check something just before leaving.
```python
def linear(ids, target):
    found = -1
    probes = 0
    while probes < len(ids) and found == -1:
        if ids[probes] == target:
            found = probes
        probes += 1
    return found, probes


def binary(ids, target):
    found = -1
    low = 0
    high = len(ids) - 1
    probes = 0
    while low <= high and found == -1:
        mid = (low + high) // 2
        value = ids[mid]
        probes += 1
        if value < target:
            low = mid + 1
        elif value > target:
            high = mid - 1
        else:
            found = mid
    return found, probes
```
## Think in distances
`linear` stops with `break` and works out the result from what it knows. In `binary`, `high - low` is the distance between the bounds. Half of it, added to `low`, gives the same lower middle position. You will meet this form in other languages, where very large numbers can overflow.
```python
def linear(ids, target):
    probes = 0
    found = -1
    for value in ids:
        probes += 1
        if value == target:
            found = probes - 1
            break
    return found, probes


def binary(ids, target):
    low, high = 0, len(ids) - 1
    probes = 0
    while high - low >= 0:
        mid = low + (high - low) // 2
        value = ids[mid]
        probes += 1
        if target < value:
            high = mid - 1
        elif target > value:
            low = mid + 1
        else:
            return mid, probes
    return -1, probes
```
