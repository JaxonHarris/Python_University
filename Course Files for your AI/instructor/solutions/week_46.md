# HW-049
## Allow three cases and reject the rest
Labels: common
The function lists the combinations that are allowed. Everything else reaches the last line and raises an error. That is the safe way round: if you forget a strange combination, it is rejected and not accepted. `final is None` is checked before the pages are compared.
```python
def disposition(original, final, reason):
    if original not in ("H", "L"):
        raise ValueError("unknown original page")
    if final is None and reason == "conflict":
        return "escalated"
    if final in ("H", "L"):
        if final == original and reason == "match":
            return "confirmed"
        if final != original and reason == "mismatch":
            return "corrected"
    raise ValueError("the reason does not fit the pages")
```
## Write the contract as a table
There are only six valid combinations, so the table can show all of them. A reviewer who does not write code can check it line by line. If the combination is not in the table, it is not valid. With ten pages instead of two, the table would be too long.
```python
RESULTS = {
    ("H", "H", "match"): "confirmed",
    ("L", "L", "match"): "confirmed",
    ("H", "L", "mismatch"): "corrected",
    ("L", "H", "mismatch"): "corrected",
    ("H", None, "conflict"): "escalated",
    ("L", None, "conflict"): "escalated",
}


def disposition(original, final, reason):
    review = (original, final, reason)
    if review not in RESULTS:
        raise ValueError("this combination is not allowed")
    return RESULTS[review]
```
## Work out the reason that would fit
The pages alone already decide which reason is correct. So the function works out the expected reason and compares it with the given one. The error can then tell the reviewer what would have been right. That is helpful in a form that people fill in by hand.
```python
def disposition(original, final, reason):
    if original not in ("H", "L") or final not in ("H", "L", None):
        raise ValueError("unknown page")
    if final is None:
        expected, answer = "conflict", "escalated"
    elif final == original:
        expected, answer = "match", "confirmed"
    else:
        expected, answer = "mismatch", "corrected"
    if reason != expected:
        raise ValueError(f"the reason should be {expected}")
    return answer
```

# LAB-46
## Ask the table before each move
Labels: common
The table `MOVES` holds all the rules, so the loop has no special cases. After a decision, the table has no more moves, and a later event is rejected by the same line. In `summary`, the list of last states is made once and then counted several times.
```python
def state(events):
    current = "offered"
    for event in events:
        if (current, event) not in MOVES:
            raise ValueError(f"{event} is not possible in state {current}")
        current = MOVES[current, event]
    return current


def summary(histories):
    latest = [state(events) for events in histories.values()]
    corrected = latest.count("corrected")
    decided = corrected + latest.count("confirmed")
    unresolved = len(latest) - decided - latest.count("offered")
    fraction = corrected / decided if decided else None
    return decided, corrected, unresolved, fraction
```
## Try the move and catch the miss
The loop takes the next state from the table directly, and a `KeyError` means that the move is not allowed. In `summary`, a `Counter` counts all states in one pass. The three open states are added by name. A new state would not be counted by accident, but you must also remember to add it.
```python
from collections import Counter


def state(events):
    current = "offered"
    for event in events:
        try:
            current = MOVES[current, event]
        except KeyError:
            raise ValueError(f"{event} is not possible now") from None
    return current


def summary(histories):
    states = Counter(state(events) for events in histories.values())
    decided = states["confirmed"] + states["corrected"]
    unresolved = states["queued"] + states["assigned"] + states["escalated"]
    if decided == 0:
        return 0, 0, unresolved, None
    return decided, states["corrected"], unresolved, states["corrected"] / decided
```
## Let reduce walk through the events
`move` does a single step, and `reduce` repeats it for the whole list, beginning with `"offered"`. This shows what a state machine is: one rule for one step, used again and again. Many programmers find the loop easier to read, so use `reduce` with care.
```python
from functools import reduce


def move(current, event):
    if (current, event) not in MOVES:
        raise ValueError(f"{event} is not possible in state {current}")
    return MOVES[current, event]


def state(events):
    return reduce(move, events, "offered")


def summary(histories):
    decided = corrected = unresolved = 0
    for events in histories.values():
        latest = state(events)
        if latest in ("confirmed", "corrected"):
            decided += 1
            if latest == "corrected":
                corrected += 1
        elif latest != "offered":
            unresolved += 1
    return decided, corrected, unresolved, corrected / decided if decided else None
```
