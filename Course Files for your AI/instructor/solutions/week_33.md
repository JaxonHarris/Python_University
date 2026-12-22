# HW-036
## Read the clock before and after
Labels: common
One line for each step, in the order in which things happen. That makes it hard to put the wrong thing between the two clock readings. If `read` raises an error, the function stops there and the second reading never happens. A plain `/` keeps the fraction of a millisecond.
```python
def timed_read(code, read, clock):
    start = clock()
    result = read(code)
    end = clock()
    return result, (end - start) / 1_000_000
```
## Rely on the order inside a tuple
Python works out the parts of a tuple from left to right. So `read(code)` runs first and the second `clock()` after it. This is correct and short, but the order is easy to miss. If somebody swaps the two parts, the time is wrong and there is no error message.
```python
def timed_read(code, read, clock):
    start = clock()
    return read(code), (clock() - start) / 1_000_000
```
## Separate timing from units
`time_call` measures any piece of work and knows nothing about readers or milliseconds. The `lambda` packs the call so that it runs later, between the two clock readings. With such a helper you can time other functions too, and the conversion stands in one place.
```python
NS_PER_MS = 1_000_000


def time_call(work, clock):
    start = clock()
    result = work()
    return result, clock() - start


def timed_read(code, read, clock):
    result, elapsed = time_call(lambda: read(code), clock)
    return result, elapsed / NS_PER_MS
```

# LAB-33
## Check, sort, then pick the numbers
Labels: common
The checks come first, so the arithmetic below never meets a bad value. After sorting, the largest value is simply the last one, and the 95th percentile stands at its rank. The rank counts from 1 and the list counts from 0, which explains the `- 1`.
```python
def summary(times):
    if not times:
        raise ValueError("need at least one observation")
    for value in times:
        if type(value) is not int or value < 0:
            raise ValueError("times must be whole numbers from 0 up")
    ordered = sorted(times)
    rank = ceil(95 * len(ordered) / 100)
    slow = sum(value > 100 for value in times)
    return len(times), mean(times), ordered[rank - 1], ordered[-1], slow


def report(groups):
    return {
        "hit": summary(groups["hit"]),
        "miss": summary(groups["miss"]),
        "all": summary(groups["hit"] + groups["miss"]),
    }
```
## Collect everything in one loop
The loop checks each value and updates the sum, the maximum and the number of slow waits. You see how `sum` and `max` work inside. Three running values in one loop are fast, but there is more to get wrong, for example a start value that you forget.
```python
def summary(times):
    total, longest, slow = 0, 0, 0
    for value in times:
        if type(value) is not int or value < 0:
            raise ValueError("times must be whole numbers from 0 up")
        total += value
        if value > longest:
            longest = value
        if value > 100:
            slow += 1
    count = len(times)
    if count == 0:
        raise ValueError("need at least one observation")
    rank = ceil(95 * count / 100)
    return count, total / count, sorted(times)[rank - 1], longest, slow


def report(groups):
    result = {}
    for name in ("hit", "miss"):
        result[name] = summary(groups[name])
    result["all"] = summary(groups["hit"] + groups["miss"])
    return result
```
## Give the percentile its own function
`nearest_rank` works for any percentage, so a 99th percentile would be one more call. Adding 99 before `//` rounds up without `ceil` and without fractions. The report first adds the group `all` and then treats all three groups the same way.
```python
def nearest_rank(ordered, percent):
    rank = (percent * len(ordered) + 99) // 100
    return ordered[rank - 1]


def summary(times):
    if not times or any(type(value) is not int or value < 0 for value in times):
        raise ValueError("need whole numbers from 0 up")
    slow = [value for value in times if value > 100]
    return len(times), sum(times) / len(times), nearest_rank(sorted(times), 95), max(times), len(slow)


def report(groups):
    pooled = {**groups, "all": groups["hit"] + groups["miss"]}
    return {name: summary(times) for name, times in pooled.items()}
```
