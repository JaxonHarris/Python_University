---
format: deep
prereq: Lesson 040 (abstract methods), Lesson 038 (exception classes and handlers) and Lesson 035 (testing a boundary from both sides).
recall-answer: The abstract check only looks for the method's **name**: once `render` has a concrete replacement, construction succeeds. The wrong parameter list shows up only when `render(3)` is **called**, so it takes a test of real behavior to catch it.
recall-check: ["name|call|signature|parameter|argument|test"]
---
**What you'll be able to do after this lesson**

- Put a sequence of steps in one base method and delegate a single step to subclasses: the **Template Method** pattern.
- Show that a rejected value never reaches the subclass's step.
- Read a leading underscore as "internal helper", and explain what calling it directly would bypass.
- Catch two anticipated exception types with one tuple.
- Explain why `True` passes `isinstance(..., int)` but fails `type(...) is int`.

**Recall · 2 minutes** In Lesson 040, a `Receipt` whose `render` took no count could still be constructed. Why didn't the abstract base catch that mistake?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: one rule, many renderers

Two renderers once disagreed about whether zero checkouts was valid: the receipt accepted it, and the board rejected it. Recall Lesson 035: a boundary like zero needs tests on both sides. But where should the rule itself **live**?

In one place, shared by every renderer, so the receipt and the board can't drift apart. Today you'll put validation in a shared base method, and show that a rejected value never reaches the formatting step.

## 1 · Fix the sequence

The **Template Method** pattern puts the sequence of steps in a base-class method and delegates one particular step to a method that each subclass implements. Here, the base `render` does three things in order: check the input, ask the subclass for a body, and attach the library name. Subclasses supply only `_body`.

A leading underscore, as in `_body`, marks an **internal helper** by convention. Clients should call the public method, `render`. Nothing stops a caller from calling `_body` directly, but that bypasses the shared checks.

**Predict.**

```quiz
In this design, which method should a desk program call?
- `_body`, because it does the formatting
- Either one; they give the same result
* `render`, the public method with the checks
```

```quiz
A caller writes `board._body(-5)`. What happens?
* It returns `'-5 loans'`
- It raises `ValueError`
- Python refuses to call a name that starts with `_`
? Calling the helper directly skips the checks.
```

## 2 · Trace both paths

```python
from abc import ABC, abstractmethod
class Report(ABC):
    def render(self, count: int) -> str:
        if type(count) is not int:
            raise TypeError("integer required")
        if count < 0:
            raise ValueError("negative count")
        return "Meridian | " + self._body(count)
    @abstractmethod
    def _body(self, count: int) -> str:
        pass
class Board(Report):
    def _body(self, count: int) -> str:
        return str(count) + " loans"
board = Board()
for value in [0, -1, True, 4]:
    try:
        print(board.render(value))
    except (TypeError, ValueError) as error:
        print(type(error).__name__)
```

Read the four results in order. Zero produces a full report, `Meridian | 0 loans`. `-1` raises `ValueError` in the shared check. `True` raises `TypeError`, for a reason Section 3 explains. `4` produces another full report. `except (TypeError, ValueError) as error` catches **either** anticipated failure, because a tuple of exception types matches any of them. Any other exception would still propagate.

**Predict.**

```quiz
What would `board.render(12)` return?
- `'12 loans'`
* `'Meridian | 12 loans'`
- It raises `ValueError`
```

```quiz
What would `board.render("4")` do?
- Return `'Meridian | 4 loans'`
- Raise `ValueError`
* Raise `TypeError`
? `"4"` isn't a plain `int`.
```

## 3 · Test the exact type rule

Python treats `bool` as a **subclass** of `int`: in arithmetic, `True` behaves like 1 and `False` like 0. So `isinstance(True, int)` is `True`, while `type(True) is int` is `False`, because `True`'s exact type is `bool`. This printer accepts only **plain** integers, so it uses the exact check, which excludes `True`, `False` and every other `int` subclass. Decide whether that's what you want before you reuse the check elsewhere.

**Predict.**

```quiz
What does `isinstance(False, int)` give?
* `True`
- `False`
- `TypeError`
? `bool` is a subclass of `int`.
```

```quiz
What does `True + True` give?
- `True`
* `2`
- `TypeError`
```

## 4 · Worked example: who keeps the shared rule?

Two subclasses supply only a body. A third, `Rogue`, overrides `render` itself. Each one gets a valid count and a negative one. Predict all six lines, then press **Show example output**.

```runbox
# Worked example: one shared check, two bodies, and one class that skips it
from abc import ABC, abstractmethod

class Report(ABC):
    def render(self, count: int) -> str:
        if type(count) is not int:
            raise TypeError("integer required")
        if count < 0:
            raise ValueError("negative count")
        return "Meridian | " + self._body(count)
    @abstractmethod
    def _body(self, count: int) -> str:
        pass

class Board(Report):
    def _body(self, count: int) -> str:
        return str(count) + " loans"

class Receipt(Report):
    def _body(self, count: int) -> str:
        return "Loans: " + str(count)

class Rogue(Board):
    def render(self, count: int) -> str:
        return "Meridian | " + self._body(count)

for report in [Board(), Receipt(), Rogue()]:
    for value in [2, -1]:
        try:
            print(type(report).__name__, report.render(value))
        except ValueError:
            print(type(report).__name__, "rejected", value)
```

```output
Board Meridian | 2 loans
Board rejected -1
Receipt Meridian | Loans: 2
Receipt rejected -1
Rogue Meridian | 2 loans
Rogue Meridian | -1 loans
```

`Board` and `Receipt` share every check and differ only in their bodies, so a later policy change would be one edit to `Report.render`. `Rogue` overrides `render` itself, so the shared check never runs for it, and `-1 loans` reaches the page. The pattern protects only the classes that leave `render` alone.

Now add `True` to the inner list of values, and predict what happens before you run it. Which line would you change so the loop reports it instead?

## 5 · Template methods on one card

**Predict.**

```quiz
The library adds a rule that counts over 500 are rejected. With this design, how many methods need to change?
- One in every subclass
- None, because `_body` handles it
* One: the base class's `render`
```

| Piece | Code | Job |
|---|---|---|
| template method | `render` in the base class | fixes the order: check, body, library name |
| shared checks | `type(count) is not int` and `count < 0` | one rule for every subclass |
| step to supply | `@abstractmethod` above `def _body(...)` | each subclass formats its own body |
| internal helper | the leading `_` in `_body` | callers use `render`, not `_body` |
| two anticipated errors | `except (TypeError, ValueError) as error:` | one handler for either type |

The rule for the day: **put the sequence and the checks in one base method, and let subclasses fill in only the step that differs.**

**Independent practice** Create a `RecordingBoard` subclass of `Board` that starts a fresh `calls` list on each instance. Override `_body` to append the count it receives, then delegate to `Board`'s version with `super()`. Run the same four requests from Section 2, and compare the recorded list with the four outputs. Would a test that checked only the final text prove that the invalid calls never reached `_body`?

## 6 · Exit ticket

In two or three sentences: **Why would overriding `render` in each subclass make a later policy change harder? Explain which two tests protect the boundary.** Save your answer to `submissions/lesson_041_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`typing.final`](https://docs.python.org/3/library/typing.html#typing.final). The `@final` marker asks a type checker to warn when a subclass overrides a method such as `render`. Python itself still allows the override when the program runs, as `Rogue` showed. Pairs with Sections 1 and 4.

**Coming up:** HW-017 is due **{date:homework-HW-017}, 11:59 p.m. CT**; its `show` method is a template method like today's `render`. On {date:class-L042}, finish the pack with [Lesson 042: structural interfaces](class_042.html).

Python Standard Library · typing.final | https://docs.python.org/3/library/typing.html#typing.final
