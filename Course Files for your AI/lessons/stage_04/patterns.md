# W6 · Did the receipt print twice?

After [L078](../week_26/class_078.html) · Course extension · 100 flexible minutes

A Meridian clerk presses Print twice. The screen should show the current status both times. The local printer should receive one job. How much structure does this small workflow need?

Run the three examples separately or trace them on paper. Everything happens in one process on one thread. A list stands in for a printer. Nothing is sent outside the exercise.

## 1 · Which object should I use? (20 minutes)

A **Factory** chooses how to construct a product. A **Singleton** controls how many instances a caller gets through a particular construction path. Ask whether two clients should share state before choosing either.

```python
class Settings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.prefix = "M"
        return cls._instance

class Slip:
    def __init__(self, prefix):
        self.prefix = prefix

    def render(self, number):
        return f"{self.prefix}-{number:03d}"

def make_slip(branch):
    suffix = {"west": "W", "east": "E"}[branch]
    return Slip(Settings().prefix + suffix)

one = make_slip("west")
Settings().prefix = "X"
two = make_slip("west")
print(Settings() is Settings(), one is two)
print(one.render(7), two.render(7))
```

Trace when the prefix is copied. Both Settings calls return the same instance. Each slip keeps the string it received when it was created. A changed setting can leak from one test to another. This example gives no coordination across processes or simultaneous constructors.

**Try it.** Replace the Settings lookup with an explicit factory parameter. How would two branches supply different prefixes without resetting shared state? Predict the failure for an unknown branch.

## 2 · Where should a duplicate stop? (25 minutes)

A **Proxy** accepts the same call as the object it represents and controls access. A **Façade** gives a caller one operation that coordinates several steps. A **Command** packages a request so a different part of the program can run it later.

```python
from dataclasses import dataclass

class Printer:
    def __init__(self):
        self.jobs = []

    def send(self, key, text):
        self.jobs.append((key, text))
        return True

class Once:
    def __init__(self, printer):
        self.printer = printer
        self.sent = {}

    def send(self, key, text):
        if key in self.sent:
            if self.sent[key] != text:
                raise ValueError("conflicting retry")
            return False
        accepted = self.printer.send(key, text)
        if accepted:
            self.sent[key] = text
        return accepted

class Desk:
    def __init__(self, output):
        self.output = output
        self.history = []

    def issue(self, key, number):
        text = f"Receipt {number:03d}"
        accepted = self.output.send(key, text)
        self.history.append((key, accepted))
        return accepted

@dataclass(frozen=True)
class Issue:
    key: str
    number: int

    def execute(self, desk):
        return desk.issue(self.key, self.number)

printer = Printer()
desk = Desk(Once(printer))
request = Issue("A", 7)
queue = [request, request]
print([job.execute(desk) for job in queue])
print(printer.jobs, desk.history)
```

The desk records both attempts. Only the first adds a print job. The command keeps its inputs stable while it waits. The proxy keeps the memory of previous calls. Constructing a fresh proxy for each attempt would lose that memory.

**Trace three changes.** Reuse A with number 8. Then use key B with number 7. Finally imagine a restart after the printer accepted A but before the proxy recorded it. Explain why a list and dictionary in one process cannot guarantee exactly one physical print after a crash.

## 3 · What should change on screen? (25 minutes)

In **Model–View–Controller (MVC)** the model owns behavior and data, the view renders a result and the controller translates an input into an action. **State** delegates a decision to an object representing the current phase. **Observer** lets interested listeners subscribe to changes.

```python
class Waiting:
    label = "waiting"

    def confirm(self, ticket):
        ticket.phase = Printed()
        return True

class Printed:
    label = "printed"

    def confirm(self, ticket):
        return False

class Ticket:
    def __init__(self):
        self.phase = Waiting()
        self.listeners = []

    def confirm(self):
        if self.phase.confirm(self):
            for listener in tuple(self.listeners):
                listener(self.phase.label)

def display(ticket):
    return f"Status = {ticket.phase.label}"

def handle(ticket, action):
    if action == "confirm":
        ticket.confirm()
    elif action != "show":
        raise ValueError(action)
    return display(ticket)

ticket = Ticket()
events = []
ticket.listeners.append(events.append)
for action in ("show", "confirm", "confirm"):
    print(handle(ticket, action))
print(events)
```

Here confirmation represents a successful printer acknowledgment. The model changes its phase before informing listeners. The controller returns the view on every valid action. A second confirmation reaches Printed, which leaves the model alone. Iterating a tuple gives the current notification a stable listener list. A listener exception could still interrupt delivery to later listeners.

**Try it.** Attach a second list as an observer. Predict both lists. Then replace the assignment to ticket.phase with a bare construction of Printed. Which observations now contradict one another? When would a single boolean be easier to maintain?

## 4 · Transfer to a return desk (30 minutes)

Implement a small offline return desk. Use **Command**, **Observer** and either a State object or an explicit transition table. Explain why you chose that representation. Skip any other patterns that add no value.

- Each desk starts empty. An unknown item is pending. A verify command moves it to verified. A close command moves a verified item to closed.
- Repeating verify on a verified item or close on a closed item returns False. A successful transition returns True. Closing a pending item, verifying a closed item or using an unknown action raises ValueError. Invalid actions leave the desk unchanged.
- Commands store an item ID and action and can be replayed. On each successful change, notify two independent list observers with the same immutable pair of item ID and new status. Assume these listeners never raise.
- Replay verify A, verify A, verify B, close A, close A. Then try close C and verify A separately. Create another desk to check isolation.

Put together the implementation, predicted and observed states, both event logs, and tests for repeats and errors. Include a short decision note identifying all eight patterns in the examples. Explain which one would make independent desks particularly difficult to test and how you would recover after a lost printer acknowledgment without blindly resending. Then compare with the answer notes.

Return to the [workshops](README.md).
