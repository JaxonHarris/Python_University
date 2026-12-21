---
format: deep
prereq: Lesson 025 (classes, `__init__`, `self` and attributes), Lesson 012 (`return` versus `print`) and Lesson 005 (Boolean values and `not`).
recall-answer: Assignment doesn't copy the device; `desk = second` gives the **same** object a second name. Both names point to one box, so a change through either name shows through both. Only a call such as `Device("M2")` makes a new device.
recall-check: ["same|one (object|device|box)|alias|second name|another name|both (names|point|refer)|not a copy|no copy|n.t cop"]
---
**What you'll be able to do after this lesson**

- Define a **method** and call it through an instance, with Python supplying `self`.
- Write a method that accepts a valid change **once** and rejects a repeat.
- Use an **early return** so a failed request leaves the state untouched.
- Separate the **result** of a request from the **state** it leaves behind.
- Spot code that makes a second request when it meant to report the first.

**Recall · 2 minutes** In Lesson 025, after `desk = second`, why does a change made through `desk` show up in `second`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: one reader, two visitors

Two visitors ask for the same e-reader, one after the other. The first should get it. The second should be told no, and the reader's record shouldn't change. After each request, a desk worker needs two facts: *Did this request succeed?* and *Can the next visitor borrow this device?* Are those the same question?

They aren't: after the first request, the answers are "yes" and "no". Today you'll write a **method**, a function that belongs to the class, that accepts a valid change exactly once. You'll also explain how its return value differs from the state it leaves behind.

## 1 · Ask a device to act

A **method** is a function defined inside the class, which you call through an instance. `reader.check_out` gives you the method tied to `reader` (Python calls this a **bound method**); add parentheses to call it, and Python supplies `reader` as `self`. For this class, `reader.check_out()` has the same effect as `Device.check_out(reader)`. Use the first form: it reads as a request to this device.

Write the desk worker's two questions at the top of two columns: *succeeded?* and *available now?*. The method's **return value** answers the first. The **attribute** answers the second.

**Predict.**

```quiz
In `reader.check_out()`, what is `self` inside the method?
- The class `Device`
* `reader`, supplied by Python
- Nothing; the call has no arguments
```

```quiz
Which call has the same effect as `reader.check_out()`?
- `check_out(reader)`
- `reader.check_out`
* `Device.check_out(reader)`
```

## 2 · Trace a second request

```python
class Device:
    def __init__(self):
        self.available = True
    def check_out(self):
        if not self.available:
            return False
        self.available = False
        return True
reader = Device()
for attempt in [1, 2]:
    accepted = reader.check_out()
    print(attempt, accepted, reader.available)
```

The first row is `1 True False`: the request succeeded, and the reader is now unavailable. The second is `2 False False`. On the second call the `if` test is true, so the **early return** ends the call before it can change anything. A failed request still returns useful information: `False` tells the desk to say no.

**Predict.**

```quiz
If the list were `[1, 2, 3]`, what would the third row be?
* `3 False False`
- `3 True False`
- `3 False True`
```

```quiz
On the second call, which lines of `check_out` run?
- Every line, but `available` is already `False`
* The `if` test and `return False`, and nothing after them
- Only `return True`
```

## 3 · Catch a misleading observation

Start fresh, and replace the loop with `request = reader.check_out`. That line only **names** the method; nothing happens yet, and `reader.available` is still `True`. It changes when you call `request()`: the parentheses do the work.

Every call is a new request. Store the result with `accepted = reader.check_out()` and print `accepted`, and you report the request that really happened. Print `reader.check_out()` instead, and you make a **second** request. Its `False` would tell a visitor that their successful loan had failed.

**Predict.**

```quiz
On a fresh reader, after `request = reader.check_out`, what is `reader.available`?
- `False`
- `None`
* `True`
? Nothing has been called yet.
```

```quiz
On a fresh reader, `accepted = reader.check_out()` runs, then `print(reader.check_out())`. What prints?
* `False`, even though the visitor's loan succeeded
- `True`
- `None`
```

## 4 · Worked example: a desk log

The desk handles four requests for two devices and logs each one: the state before, the result, and the state after. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: log each request's result and the state it leaves
class Device:
    def __init__(self, tag):
        self.tag = tag
        self.available = True
    def check_out(self):
        if not self.available:
            return False
        self.available = False
        return True

reader = Device("E1")
tablet = Device("T1")
print("tag before result after")
for device in [reader, reader, tablet, reader]:
    before = device.available
    accepted = device.check_out()
    print(device.tag, before, accepted, device.available)
```

```output
tag before result after
E1 True True False
E1 False False False
T1 True True False
E1 False False False
```

Read across each row. Both rejected rows leave exactly the state they found: `False` before and `False` after. The tablet's request succeeds because the tablet has its own `available` attribute; the reader's loans don't touch it.

Now change the last line to print `device.check_out()` in place of `accepted`, and predict the four rows before you run it. Which rows now misreport a successful loan?

## 5 · Methods on one card

**Predict.**

```quiz
A rejected checkout must leave the device exactly as it found it. Which line makes sure of that?
- `self.available = True` at the start of the method
* `return False` inside the `if`, before `self.available = False` can run
- `return True` at the end
```

| Piece | Example | Meaning |
|---|---|---|
| method | `def check_out(self):` inside the class | a function that every instance can use |
| call | `reader.check_out()` | a request to this device; Python passes `reader` as `self` |
| bound method | `reader.check_out` | names the request without making it |
| early return | `if not self.available: return False` | rejects the request before anything changes |
| result vs state | `accepted` vs `reader.available` | did this request succeed? vs can the next visitor borrow it? |

The rule for the day: **the return value reports what happened to this request; the attributes describe what's true now. Reject early, before you change anything.**

**Independent practice** Write `return_device(self)` inside `Device`. A device already on the shelf should reject a return; otherwise, put it back and report success. On a new instance, try return, checkout, return, return. For each call, record the state before, the result and the state after. Check that both rejected requests leave the state they found.

## 6 · Exit ticket

In two or three sentences: **A teammate proposes returning availability as the result of every checkout. Give one request for which that would misreport success. Explain the role of the early return.** Save your answer to `submissions/lesson_026_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **Method Objects** in the Python tutorial at [docs.python.org/3/tutorial/classes.html](https://docs.python.org/3/tutorial/classes.html#method-objects). It explains why `x.f()` does the same as calling the class's function with `x` as the first argument. Pairs with Sections 1 and 3.

**Coming up:** HW-012 is due **{date:homework-HW-012}, 11:59 p.m. CT**; tasks 2 and 3 are methods like today's, with the same success convention. On {date:class-L027}, finish the pack with [Lesson 027: independent histories](class_027.html).

Python Tutorial · Method Objects | https://docs.python.org/3/tutorial/classes.html#method-objects
