# HW-038
## Allow one bad event in 200
Labels: common
0.5 percent is one in 200, and `//` rounds down to full events. The balance shows how many bad events are still allowed, and below zero means that the target is missed. `type(...) is not int` also stops `True` and `False`, which `isinstance` would accept.
```python
def budget(total, bad):
    if type(total) is not int or type(bad) is not int:
        raise ValueError("counts must be whole numbers")
    if total <= 0 or not 0 <= bad <= total:
        raise ValueError("need at least one event and 0 <= bad <= total")
    allowed = total // 200
    balance = allowed - bad
    return allowed, balance, balance >= 0
```
## Keep the target as a number
The target of 99.5 percent stands at the top as 995 of 1000. If the target changes, you change one number. In the first version, somebody would have to work out the new "one in 200" first. The last value is written like the rule itself: are enough events good?
```python
TARGET = 995  # good events in 1000


def budget(total, bad):
    for count in (total, bad):
        if type(count) is not int or count < 0:
            raise ValueError("counts must be whole numbers from 0 up")
    if total == 0 or bad > total:
        raise ValueError("need at least one event and bad up to total")
    allowed = total * (1000 - TARGET) // 1000
    meets = (total - bad) * 1000 >= total * TARGET
    return allowed, allowed - bad, meets
```
## Count the good events
Here the question is turned around: how many good events are needed, and how many are there? The needed number must be rounded **up**. Adding 199 before `// 200` does that. Both ways of counting must give the same answer, so this is also a good way to check your work.
```python
def is_count(value):
    return type(value) is int and value >= 0


def budget(total, bad):
    if not is_count(total) or not is_count(bad) or total == 0 or bad > total:
        raise ValueError("need whole numbers, total above 0 and bad up to total")
    good = total - bad
    needed = (199 * total + 199) // 200
    return total - needed, good - needed, good >= needed
```

# LAB-35
## Count the bad ones with if
Labels: common
Incomplete data ends the function at once, before anything is counted. `expected != results.keys()` finds missing and unexpected IDs in one step. Then the loop counts and three branches name the decision. The order in `or` matters: `ms > 200` is asked only for an `ok`, because `None > 200` would be an error.
```python
def review(expected, results):
    if not expected or expected != results.keys():
        return "incomplete", None, None
    bad = 0
    for status, ms in results.values():
        if status != "ok" or ms > 200:
            bad += 1
    balance = len(expected) // 200 - bad
    if balance < 0:
        decision = "miss"
    elif balance == 0:
        decision = "hold"
    else:
        decision = "ready"
    return decision, bad, balance
```
## Describe a good answer once
`is_good` holds the rule for one request, in the same words as the instructions. `sum` can count `True` values, because `True` counts as 1. The decision stands in one line. Two `if` parts in one line are about the most that is still easy to read.
```python
def is_good(status, ms):
    return status == "ok" and ms <= 200


def review(expected, results):
    if not expected or set(results) != expected:
        return "incomplete", None, None
    good = sum(is_good(status, ms) for status, ms in results.values())
    bad = len(results) - good
    balance = len(results) // 200 - bad
    decision = "ready" if balance > 0 else "hold" if balance == 0 else "miss"
    return decision, bad, balance
```
## Keep the IDs, not only the numbers
The function collects which IDs are missing, unexpected or failed. The result is the same, but one `print` now tells you which requests to look at. This version is the best start if the team later asks for the list of failed requests.
```python
def review(expected, results):
    missing = expected - results.keys()
    unexpected = results.keys() - expected
    if missing or unexpected or not expected:
        return "incomplete", None, None
    failed = [request for request, (status, ms) in results.items()
              if status != "ok" or ms > 200]
    allowed = len(expected) // 200
    if len(failed) > allowed:
        decision = "miss"
    elif len(failed) == allowed:
        decision = "hold"
    else:
        decision = "ready"
    return decision, len(failed), allowed - len(failed)
```
