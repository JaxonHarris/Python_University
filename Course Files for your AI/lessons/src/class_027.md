---
format: deep
prereq: Lesson 026 (methods, early returns and results versus state), Lesson 025 (`__init__` and `self`) and Lesson 013 (two names for one list).
recall-answer: So a rejected request leaves the device **exactly as it found it**. The early `return False` ends the call before any change can happen, and its result reports that this request failed, separately from the device's state.
recall-check: ["before|early|first|unchang|untouch|leave|same|found|no change|nothing"]
---
**What you'll be able to do after this lesson**

- Tell a **class attribute**, shared by every instance, apart from an **instance attribute**, one per object.
- Predict where Python finds `a.branch`: on the instance first, then on its class.
- Use `is` to test whether two names refer to the very same object, and explain why `==` can't.
- Fix a shared-history bug by making a fresh list in `__init__`.
- Test independence after every step, not just on the final values.

**Recall · 2 minutes** In Lesson 026, why does `check_out` test availability and return `False` *before* it sets `self.available = False`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: one loan, two records

Recall Lesson 013: if two names refer to one list and you append through the first, what does the second show? Now picture two devices at the Bay branch, each with a borrowing history. Device A goes out once. Device B has never left the shelf. What should B's history show?

It should be empty. Today you'll diagnose a bug that puts A's loan on B's record, fix it, and prove that two devices can record events independently.

## 1 · Decide what belongs together

A class body runs once, when Python defines the class. An assignment directly in the class body, outside any method, makes a **class attribute**: one value, stored on the class and shared by every instance. A shared branch name is useful. A shared borrowing history would put one device's activity on another's record.

When you read an attribute, Python looks on the **instance first**, then on its **class**. So `a.history.append("out")` *reads* `a.history`, finds the class's list, and changes that list. It doesn't make a list on the instance.

**Predict.**

```quiz
A class body contains `branch = "Bay"`. After making three devices, how many `branch` values exist?
- Three, one per device
* One, stored on the class and shared by all three
- None until `__init__` runs
```

```quiz
`a` has no `history` of its own, but its class does. What does `a.history` give?
- `AttributeError`
- A new empty list for `a`
* The class's list
```

## 2 · Reproduce the fault

```python
class Device:
    branch = "Bay"
    history = []
a = Device()
b = Device()
a.history.append("out")
print(b.branch, b.history)
print(a.history is b.history)
```

The idle device B shows `Bay ['out']`: A's loan appears on B's record. The `is` operator tests whether two expressions refer to the **very same object**, and here it prints `True`: there is only one history list, and it lives on the class. Equality alone can't diagnose this, because two separate empty lists also compare equal with `==`.

**Predict.**

```quiz
What do `[] == []` and `[] is []` give?
* `True`, then `False`
- `True`, then `True`
- `False`, then `False`
? Equal contents, but two separate lists.
```

```quiz
After the code above, what does `print(Device.history)` show?
- `[]`
* `['out']`
- `AttributeError`
```

## 3 · Change when the list is made

```python
class Device:
    branch = "Bay"
    def __init__(self):
        self.history = []
    def record(self, event):
        self.history.append(event)
a = Device()
b = Device()
print(a.history == b.history, a.history is b.history)
a.record("out")
print(a.history, b.history)
```

Now `__init__` runs once per device, and each run makes a **fresh** list. Expect `True False`: the two histories are equal, both empty, but they aren't the same list. Then `['out'] []`: A's loan stays on A's record. `branch` is still a class attribute, which is fine, because it really is shared.

Now assign `b.branch = "Hill"`. Assigning through an instance always creates or changes an attribute **on that instance**. So `b.branch` is `"Hill"`, while `a.branch` and `Device.branch` are still `"Bay"`: the lookup for `b.branch` stops at the instance.

**Predict.**

```quiz
After `b.branch = "Hill"`, what does `print(a.branch, Device.branch)` show?
- `Hill Hill`
- `Bay Hill`
* `Bay Bay`
```

```quiz
In the fixed class, what does `a.record("out")` change?
* Only `a.history`, the list made during `a`'s own `__init__` call
- Both histories, because both devices share a class
- Nothing until `b` records an event too
```

## 4 · Worked example: check after every step

The same steps run on two classes: one with a shared class list, one with a fresh list per device. Each device borrows once. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: the same steps on a shared list and on fresh lists
class SharedDevice:
    history = []
    def record(self, event):
        self.history.append(event)

class FreshDevice:
    def __init__(self):
        self.history = []
    def record(self, event):
        self.history.append(event)

a = SharedDevice()
b = SharedDevice()
a.record("out")
print("shared", a.history, b.history)
b.record("out")
print("shared", a.history, b.history, a.history == b.history)

c = FreshDevice()
d = FreshDevice()
c.record("out")
print("fresh ", c.history, d.history)
d.record("out")
print("fresh ", c.history, d.history, c.history == d.history)
```

```output
shared ['out'] ['out']
shared ['out', 'out'] ['out', 'out'] True
fresh  ['out'] []
fresh  ['out'] ['out'] True
```

Compare the two final lines. Both end with **equal** histories, so a check that only compares the final lists with `==` would pass the broken class. Checking after each step catches it: after A's first loan, the shared version already shows a loan on B, and every device's history has two loans by the end.

Now add `print(a.history is b.history, c.history is d.history)` as the last line, and predict it before you run it.

## 5 · Class or instance?

**Predict.**

```quiz
Which attribute should a device class make in `__init__`?
- `branch`, when every device is at the same branch
* `history`, a list that must be separate for every device
- Neither; both belong in the class body
```

| Kind | Made by | Shared? | Good for |
|---|---|---|---|
| class attribute | an assignment directly in the class body | yes, by every instance | a value that really is the same for all, such as `branch = "Bay"` |
| instance attribute | `self.name = ...` in `__init__` or another method | no, one per object | each device's own state, such as `history` or `available` |

Reading `a.x` looks on the instance first, then on the class. Assigning `a.x = ...` always sets the attribute on the instance.

The rule for the day: **anything one object can change for itself belongs on `self`, made fresh in `__init__`. Check independence after every step, and use `is` to ask whether two names share one object.**

**Independent practice** Combine the `check_out` method from Lesson 026 with a fresh history list per device. Record only **successful** checkouts. Try two checkouts on A before touching B, then borrow B. Write the exact histories after each step. Then explain why checking only that the final lists are equal could hide a shared-list error.

## 6 · Exit ticket

In two or three sentences: **Show how one append can expose a shared list even when the two devices are separate objects. Name one attribute that makes sense on this class and one that belongs on each instance.** Save your answer to `submissions/lesson_027_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **Class and Instance Variables** in the Python tutorial at [docs.python.org/3/tutorial/classes.html](https://docs.python.org/3/tutorial/classes.html#class-and-instance-variables). Its `tricks` example is today's bug, with dogs instead of devices. Pairs with Sections 2 and 3.

**Coming up:** HW-012 is due **{date:homework-HW-012}, 11:59 p.m. CT**. The Pack 9 lab, a device desk that replays a list of requests, and the Pack 9 quiz are on **{date:lab-Week-9}**. Pack 10 starts on {date:class-L028} with [Lesson 028: inheritance and overriding](../week_10/class_028.html).

Python Tutorial · Class and Instance Variables | https://docs.python.org/3/tutorial/classes.html#class-and-instance-variables
