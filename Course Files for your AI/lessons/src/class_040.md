---
format: deep
prereq: Lesson 039 (method lookup and `super()`), Lesson 038 (catching a specific exception) and Lesson 028 (subclasses and overriding).
recall-answer: `super()` continues at the **next class in the object's own MRO**, not at a fixed parent. The desk's MRO is `Desk`, `Trim`, `Stamp`, `Ticket`, so after `Trim` comes `Stamp`; a plain `Trim`'s MRO has no `Stamp` in it, so `Ticket` comes next.
recall-check: ["mro|resolution|order|next"]
---
**What you'll be able to do after this lesson**

- Define an **abstract base class** with `ABC` and `@abstractmethod`.
- Predict when Python refuses to create an object: at **construction**, not at the first call.
- Explain what a **decorator** line does in this lesson.
- Show a mistake that abstract methods **don't** catch, such as a wrong parameter list.
- Write a test that checks construction and behavior separately.

**Recall · 2 minutes** In Lesson 039, `super()` inside `Trim.label` continued at `Stamp` on the desk, but at `Ticket` on a plain `Trim`. Why?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a renderer that forgets its job

Meridian Library prints the same checkout count on a receipt and on a noticeboard, and both classes need a `render` method. If one class forgets that method, when would an ordinary caller discover the mistake?

Only when something finally calls `render` on it, perhaps weeks later at a busy desk. If the base class had a placeholder `render` whose body was just `pass`, it would be worse: the call would quietly return `None`. Today you'll move that failure earlier, to the moment the object is **constructed**, and identify one mistake that still slips through.

## 1 · Mark an unfinished operation

An **abstract base class** describes a family of related classes. Inherit from `ABC`, from the `abc` module, and put `@abstractmethod` directly above each method that every concrete member must supply. A line that begins with `@` is a **decorator**; here, it marks the method below it as abstract when Python defines the class.

The class definition itself succeeds. What fails is **constructing an instance** of a class that still has an abstract method. A subclass that doesn't supply the method stays abstract too, and a finished implementation can also be inherited from an intermediate class.

**Predict.**

```quiz
`Report` has an abstract `render`. What does `Report()` do?
- Creates a report whose `render` returns `None`
- Raises `AttributeError`
* Raises `TypeError`
? A class with an abstract method can't be instantiated.
```

```quiz
What does the `@abstractmethod` line do?
* Marks the method below it as one that concrete subclasses must supply
- Calls the method once, when the class is defined
- Makes the method private
```

## 2 · Try two implementations

```python
from abc import ABC, abstractmethod
class Report(ABC):
    @abstractmethod
    def render(self, count: int) -> str:
        pass
class Draft(Report):
    pass
class Receipt(Report):
    def render(self, count: int) -> str:
        return "Loans " + str(count)
try:
    Draft()
except TypeError:
    print("unfinished")
print(Receipt().render(3))
```

Expect `unfinished`, then `Loans 3`. `Draft` inherits the abstract `render` and supplies nothing, so constructing it raises `TypeError`, and the handler prints `unfinished`. `Receipt` supplies a concrete `render`, so it can be constructed and called.

Notice that `pass` on its own doesn't demand an override: a method whose body is `pass` is an ordinary method. The `ABC` base and the decorator together give it that meaning.

**Predict.**

```quiz
When does `Draft`'s mistake show up?
- When `class Draft(Report):` is defined
* When `Draft()` is constructed
- Only when `render` is called
```

```quiz
`class Slip(Receipt): pass`. What does `Slip().render(2)` return?
- `TypeError`, because `Slip` defines nothing
- `None`
* `'Loans 2'`, inherited from `Receipt`
```

## 3 · Find the limit

In a practice copy, replace the whole `Receipt.render` method with `def render(self): return "ready"`, and put construction and the call on separate lines. Predict which line fails.

Construction works, because the abstract name now has a concrete replacement: the check only looks at **names**. Then passing 3 raises `TypeError`, because the replacement accepts no count. A separate type checker could flag this incompatible override before the program runs; the abstract base can't.

**Predict.**

```quiz
With `def render(self): return "ready"`, what does `Receipt()` do?
* Succeeds
- Raises `TypeError` straight away
- Raises `AttributeError`
? The abstract name has a concrete replacement.
```

```quiz
Then what does `.render(3)` do on that receipt?
- Returns `'ready'`
* Raises `TypeError`
- Returns `'Loans 3'`
? The method accepts no count.
```

## 4 · Worked example: when does each mistake surface?

Three subclasses of `Report` go through the same two steps: construct, then call. Classes are values, like functions in Lesson 023, so a loop can try each one, and `kind.__name__` gives each class's name. Predict all three lines, then press **Show example output**.

```runbox
# Worked example: when does each mistake surface?
from abc import ABC, abstractmethod

class Report(ABC):
    @abstractmethod
    def render(self, count: int) -> str:
        pass

class Forgot(Report):
    pass

class WrongShape(Report):
    def render(self):
        return "ready"

class Receipt(Report):
    def render(self, count: int) -> str:
        return "Loans " + str(count)

for kind in [Forgot, WrongShape, Receipt]:
    try:
        report = kind()
    except TypeError:
        print(kind.__name__, "fails at construction")
        continue
    try:
        print(kind.__name__, report.render(3))
    except TypeError:
        print(kind.__name__, "fails at the call")
```

```output
Forgot fails at construction
WrongShape fails at the call
Receipt Loans 3
```

Only one mistake is caught early. `Forgot` never gets built, so no desk could ever hold a half-finished report. `WrongShape` passes the construction check, because that check only looks for the name `render`, and then fails at the first real call. A test that actually calls `render(3)` is what catches it.

Now add a class `Plain(Receipt)` that defines nothing, add it to the list, and predict its line before you run it.

## 5 · Abstract base classes on one card

**Predict.**

```quiz
`class Middle(Report)` supplies `render`, and `class Last(Middle): pass`. What does `Last()` do?
- Raises `TypeError`, because `Last` defines nothing
- Raises `AttributeError`
* Succeeds: `Last` inherits a concrete `render` from `Middle`
```

| Piece | Code | Effect |
|---|---|---|
| abstract base | `class Report(ABC):` | describes a family; can't be built while anything is abstract |
| abstract method | `@abstractmethod` above `def render(...)` | concrete subclasses must supply `render` |
| still abstract | `class Draft(Report): pass` | `Draft()` raises `TypeError` |
| concrete | `class Receipt(Report):` with its own `render` | can be built and called |
| not checked | the replacement's parameters | a wrong signature fails only when it's called |

The rule for the day: **an abstract base moves "forgot to write it" to construction time. Only a test of real behavior catches "wrote it wrong".**

**Independent practice** Restore `Receipt`. Build `Board` so that a count of 3 produces `3 checked out`. Put one instance of each concrete class in a list and call `render` with 0 and 3, recording the four exact strings before you run it. Then write a `unittest` test that expects `TypeError` from constructing `Report`, keeping every `render` call outside that exception check so an argument error can't make it pass.

## 6 · Exit ticket

In two or three sentences: **A teammate says successful construction proves a renderer is correct. Give one counterexample, and a test that would reveal it. Explain when your abstract base actually helps.** Save your answer to `submissions/lesson_040_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`abc.abstractmethod`](https://docs.python.org/3/library/abc.html#abc.abstractmethod) in the `abc` documentation. Read its first paragraphs and example; the notes after them go further than this course needs. Pairs with Sections 1 and 2.

**Coming up:** HW-017 (a shared label rule) is due **{date:homework-HW-017}, 11:59 p.m. CT**; it uses an abstract method like today's, together with the shared rule from next class. On {date:class-L041}, continue with [Lesson 041: shared validation and template methods](class_041.html).

Python Standard Library · abc.abstractmethod | https://docs.python.org/3/library/abc.html#abc.abstractmethod
