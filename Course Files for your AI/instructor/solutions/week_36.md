# HW-039
## Shrink the budget for the second read
Labels: common
The name `budget` always means "the time that is left". After a timeout it gets smaller, and the last line works for the first and the second read in the same way. The first read needs no special case, because its limit is the full budget.
```python
def lookup(read, budget, pause):
    status, elapsed = read(budget)
    if status == "timeout":
        budget -= elapsed + pause
        if budget <= 0:
            return False
        status, elapsed = read(budget)
    return status == "ok" and elapsed <= budget
```
## Loop over the attempts
The loop says how many attempts there are, so the rule "at most once more" is easy to change. Any answer except a timeout ends the function inside the loop. If the loop is over or the time is used up, the answer is `False`.
```python
def lookup(read, budget, pause):
    left = budget
    for attempt in range(2):
        status, elapsed = read(left)
        if status != "timeout":
            return status == "ok" and elapsed <= left
        left -= elapsed + pause
        if left <= 0:
            break
    return False
```
## Call the function again with less time
A second attempt is the same task with a smaller budget and one retry less. So the function can call itself. `retries=1` is a default value, and callers do not need to know it. Every recursive function needs an end. Here it is the check for `retries == 0`.
```python
def lookup(read, budget, pause, retries=1):
    status, elapsed = read(budget)
    if status != "timeout":
        return status == "ok" and elapsed <= budget
    left = budget - elapsed - pause
    if retries == 0 or left <= 0:
        return False
    return lookup(read, left, pause, retries - 1)
```

# LAB-36
## Remember three facts
Labels: common
Three names hold everything the breaker must remember: until when it is open, whether a call is running and how many failures came in a row. `until is None` means closed. A skipped arrival changes none of them, and that is the rule that people forget most often.
```python
def decisions(events):
    until = None
    busy = False
    streak = 0
    labels = []
    for event in events:
        kind, now = event[:2]
        if kind == "arrive":
            if busy or (until is not None and now < until):
                labels.append("skip")
                continue
            labels.append("normal" if until is None else "probe")
            busy = True
        else:
            busy = False
            if event[2]:
                streak = 0
                until = None
            else:
                streak += 1
                if streak >= 2:
                    until = now + 5
    return labels
```
## Put the breaker into a class
The object keeps the state, and each kind of event has its own method. `decisions` only passes the events on. In a real service, this is the usual form, because the breaker lives for a long time and many parts of the program ask it.
```python
class Breaker:
    def __init__(self):
        self.failures = 0
        self.open_until = None
        self.busy = False

    def arrive(self, now):
        if self.busy:
            return "skip"
        if self.open_until is None:
            self.busy = True
            return "normal"
        if now < self.open_until:
            return "skip"
        self.busy = True
        return "probe"

    def finish(self, now, success):
        self.busy = False
        if success:
            self.failures = 0
            self.open_until = None
        else:
            self.failures += 1
            if self.failures >= 2:
                self.open_until = now + 5


def decisions(events):
    breaker = Breaker()
    labels = []
    for event in events:
        if event[0] == "arrive":
            labels.append(breaker.arrive(event[1]))
        else:
            breaker.finish(event[1], event[2])
    return labels
```
## Name every state
Instead of several facts that must fit together, there is one state with a name. The four states cover every situation, so you can draw them on paper with arrows and check each arrow in the code. `Enum` protects you from spelling mistakes: a wrong name is an error, a wrong text would not be.
```python
from enum import Enum


class State(Enum):
    IDLE = 1
    CALLING = 2
    OPEN = 3
    PROBING = 4


def decisions(events):
    state, failures, retry_at = State.IDLE, 0, 0
    labels = []
    for event in events:
        kind, now = event[0], event[1]
        if kind == "arrive":
            if state is State.IDLE:
                state = State.CALLING
                labels.append("normal")
            elif state is State.OPEN and now >= retry_at:
                state = State.PROBING
                labels.append("probe")
            else:
                labels.append("skip")
        elif event[2]:
            state, failures = State.IDLE, 0
        else:
            failures += 1
            if failures >= 2:
                state, retry_at = State.OPEN, now + 5
            else:
                state = State.IDLE
    return labels
```
