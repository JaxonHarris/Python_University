# Pack 9 · Private assessment guide

Keep keys private. Discuss homework only after an attempt and quiz solutions only after complete submission.

## HW-012 · 20 points

```python
class Room:
    def __init__(self, label):
        self.label = label
        self.reserved = False

    def reserve(self):
        if self.reserved:
            return False
        self.reserved = True
        return True

    def release(self):
        if not self.reserved:
            return False
        self.reserved = False
        return True

def room_trace():
    bay = Room("Bay")
    hill = Room("Hill")
    for request in [bay.reserve, bay.reserve, bay.release, bay.release, hill.reserve]:
        print(request(), bay.reserved, hill.reserved)
```

Setup 4 for label and initial state. Each operation earns 2 for success, 2 for unchanged rejection. Award 1 per trace row. Results are T F T F T. Bay is T T F F F and Hill F F F F T. Reasoning 3 for prediction, observation and explanation of shared identity. Aliasing makes both state columns T T F F T.

## Lab · 40 points

```python
class Device:
    branch = "Bay"

    def __init__(self, tag):
        self.tag = tag
        self.available = True
        self.history = []

    def check_out(self):
        if not self.available:
            return False
        self.available = False
        self.history.append("out")
        return True

    def return_device(self):
        if self.available:
            return False
        self.available = True
        self.history.append("in")
        return True

def replay(events):
    desk = {tag: Device(tag) for tag in ["M1", "M2"]}
    rejected = 0
    for tag, action in events:
        accepted = False
        if tag in desk:
            if action == "out":
                accepted = desk[tag].check_out()
            elif action == "in":
                accepted = desk[tag].return_device()
        if not accepted:
            rejected += 1
    return desk, rejected

def report(events):
    desk, rejected = replay(events)
    for tag, device in desk.items():
        print(tag, device.available, device.history)
    print("Rejected", rejected)
```

Award 4 for branch/tag/status and 4 for independent histories. Each transition earns 2 for the guard, 2 for mutation and log, 1 for Boolean result. Routing earns 4 for dispatch, 4 for correct rejection count including unknowns and 2 for fresh state and preserved input. Award 2 each for sample, empty, repeated return and isolated checkout checks. Reserve 2 for explaining shared list mutation and 2 for a clear synthetic report. Sample M1 is available with out then in. M2 is unavailable with out only. Four rejected.

## Quiz · 20 points

Award one point for each answer and one for its justification or demonstration.

1. Pass, two instances. Each class call creates one.
2. Python supplies the new instance and the caller supplies "B".
3. No. Local reassignment creates no instance attribute and the class defines no code.
4. True then False, ["entry"]. The second call exits before append.
5. True and False. Only a and c refer to the scanned pass.
6. False. Retrieving the method defers work until `f()`.
7. True then False. Equal contents in distinct lists.
8. ["entry"]. Both lookups reach one shared class list.
9. Hill and Lake. The instance setting on a takes precedence.
10. `a.scan()` then `before = a.notes.copy()` then `print(a.scan(), a.notes == before)` gives False True. Copying protects the comparison from aliasing.

## Recovery

Check initialization (1–3), methods (4–6, 10) and ownership (7–9) separately against 85% using related practical evidence. For a gap, draw object boxes, walk one call or trace list identity. Practice with two lockers. Retest independently on two fictional cart passes with fresh labels, a rejected action and an alias. Keep attempt history under course policy.
