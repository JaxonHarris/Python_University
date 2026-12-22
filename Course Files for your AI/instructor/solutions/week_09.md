# HW-012
## Refuse first
Labels: common
Each method starts with the case it must refuse and leaves with `return False`. The rest of the method can then be sure that the request is fine. The rule and the change stand close together.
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
```
## Both cases side by side
`if` and `else` show the two outcomes next to each other: accepted or refused. The answer is kept in `accepted`, so each method has one `return` at the end. It is a little longer, and every path is easy to see.
```python
class Room:
    def __init__(self, label):
        self.label = label
        self.reserved = False

    def reserve(self):
        if not self.reserved:
            self.reserved = True
            accepted = True
        else:
            accepted = False
        return accepted

    def release(self):
        if self.reserved:
            self.reserved = False
            accepted = True
        else:
            accepted = False
        return accepted
```
## Remember how it was before
After `reserve()` the room is always reserved, whether the request worked or not. So the method can set the state without asking. The answer depends only on how the room was before, and that is saved first. Two short methods, no `if`.
```python
class Room:
    def __init__(self, label):
        self.label = label
        self.reserved = False

    def reserve(self):
        was_free = not self.reserved
        self.reserved = True
        return was_free

    def release(self):
        was_reserved = self.reserved
        self.reserved = False
        return was_reserved
```
## Let Python write the first method
Labels: preview L095
`@dataclass` reads the two lines at the top of the class and writes the `__init__` method for you. `label: str` means that a room has a label, which should be a text. A new room starts with `reserved = False`. You also get a readable text when you print a room. The other two methods stay as they are. This is popular for classes that mainly hold data.
```python
from dataclasses import dataclass


@dataclass
class Room:
    label: str
    reserved: bool = False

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
```

# LAB-09
## Refuse first, then change and record
Labels: common
Both methods refuse the wrong request at the top. `replay` keeps one True/False value, `accepted`, for each event. It stays False when the tag or the action is unknown, so those cases need no extra code.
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
    desk = {"M1": Device("M1"), "M2": Device("M2")}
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
```
## One rule for both directions
Checking out and returning follow the same rule: act only when the state really changes. `change` holds that rule once, and the two methods call it with their own values. A fix in `change` fixes both. The loop rejects unknown requests early with `continue`.
```python
class Device:
    branch = "Bay"

    def __init__(self, tag):
        self.tag = tag
        self.available = True
        self.history = []

    def change(self, available, word):
        if self.available == available:
            return False
        self.available = available
        self.history.append(word)
        return True

    def check_out(self):
        return self.change(False, "out")

    def return_device(self):
        return self.change(True, "in")


def replay(events):
    desk = {tag: Device(tag) for tag in ["M1", "M2"]}
    rejected = 0
    for tag, action in events:
        if tag not in desk or action not in ["out", "in"]:
            rejected += 1
            continue
        device = desk[tag]
        if action == "out":
            accepted = device.check_out()
        else:
            accepted = device.return_device()
        if not accepted:
            rejected += 1
    return desk, rejected
```
## Count the successes
The methods put the accepted case first. `replay` counts what worked and subtracts at the end: every event that was not accepted was rejected. `desk.get(tag)` gives `None` for an unknown tag, so there is no `KeyError`.
```python
class Device:
    branch = "Bay"

    def __init__(self, tag):
        self.tag = tag
        self.available = True
        self.history = []

    def check_out(self):
        if self.available:
            self.available = False
            self.history.append("out")
            return True
        return False

    def return_device(self):
        if not self.available:
            self.available = True
            self.history.append("in")
            return True
        return False


def replay(events):
    desk = {}
    for tag in ["M1", "M2"]:
        desk[tag] = Device(tag)

    accepted = 0
    for tag, action in events:
        device = desk.get(tag)
        if device is None:
            continue
        if action == "out" and device.check_out():
            accepted += 1
        if action == "in" and device.return_device():
            accepted += 1
    return desk, len(events) - accepted
```
