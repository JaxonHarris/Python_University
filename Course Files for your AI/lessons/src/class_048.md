---
format: deep
prereq: Lesson 047 (cooperative subclass hooks), Lesson 046 (building classes with type) and Lesson 039 (`super()` and the method resolution order).
recall-answer: `object.__init_subclass__` accepts **no** keyword arguments, so an option that no hook takes, such as a misspelled `colour="blue"`, raises **`TypeError`** while the `class` statement runs, and the class is never created.
recall-check: ["TypeError|type error|error|raise|fail|reject|exception"]
---
**What you'll be able to do after this lesson**

- Explain what a metaclass is: the class of a class.
- Write a metaclass `__new__` that checks and edits a class namespace before the class exists.
- Trace the class body, the metaclass and a parent hook in order.
- Say which layer consumes each class keyword, and why `metaclass=` reaches neither.
- Choose between a parent hook and a metaclass for a rule.

**Recall · 2 minutes** In Lesson 047, what happens when a class keyword that no hook takes reaches `object.__init_subclass__`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: reserve a field

A parent receives `branch` through `__init_subclass__`, but by the time that hook runs, the class already exists. Meridian now wants to **reserve** an attribute named `stamp`, so that no card class can define its own, and to supply it from an `edition` keyword before any parent hook can inspect the new class.

That means acting one step earlier than Lesson 047's hooks. Today you'll trace that earlier step.

## 1 · Locate the metaclass

A **metaclass** is the class of a class. For ordinary classes it is `type`: `type(Branch)` is `type`, just as `type(ticket)` was `EastLabel` in Lesson 046. For a `class` statement, Python:

- picks a compatible metaclass, from a `metaclass=` keyword or from the bases,
- prepares a namespace and runs the class body in it,
- calls the metaclass with the name, the bases, the filled namespace and the other class keywords.

A metaclass that subclasses `type` can override `__new__` to check that namespace **before** delegating to `type.__new__`, which builds the class. The `metaclass=` keyword itself is consumed by Python's machinery, so neither `__new__` nor any subclass hook receives it.

**Predict.**

```quiz
What is the metaclass of an ordinary class such as `class Label:`?
- `object`
* `type`
- It has none
```

```quiz
Which class keyword does Python keep for itself, so that no hook receives it?
- `edition=`
- `branch=`
* `metaclass=`
```

## 2 · Stamp the namespace

Predict which message comes first. Identify which layer consumes `edition`, and which consumes `branch`.

```python
class Stamp(type):
    def __new__(mcls, name, bases, namespace, *, edition, **options):
        print("before", name)
        if "stamp" in namespace:
            raise ValueError("reserved")
        namespace["stamp"] = edition
        result = super().__new__(mcls, name, bases, namespace, **options)
        print("after", name)
        return result
class Branch:
    def __init_subclass__(cls, *, branch, **options):
        super().__init_subclass__(**options)
        cls.branch = branch
        print("hook", cls.stamp)
class Card(Branch, metaclass=Stamp, edition=2, branch="Bay"):
    print("body")
print(type(Card).__name__, Card().branch)
```

The body runs first, so `body` prints before anything else. Then Python calls `Stamp`: its `__new__` takes `edition`, prints `before Card` and writes the edition into the namespace **before** delegating. During that delegation, `type` creates `Card` and triggers the parent hook, which takes `branch` and already sees a stamp of 2. Then `Stamp` finishes with `after Card`, and the final line reports `Stamp` and `Bay`.

Always forward the original namespace, edited but intact: Python may have put special entries in it, such as the one that lets `super()` work inside the class's methods.

**Predict.**

```quiz
If `Card`'s body printed `"body end"` on a second line, where would it appear?
* Right after `body`, before `before Card`
- After `after Card`
- Between `hook 2` and `after Card`
```

```quiz
What happens if `Stamp` writes `namespace["stamp"] = edition` after its `super().__new__(...)` call instead of before it?
- `hook 2` prints, slightly later
* The hook fails with `AttributeError`
- `hook None` prints
? `Card` has no `stamp` yet when the hook runs.
```

## 3 · Break the contract

Add `stamp = 9` to `Card`'s body. Does the parent hook run? Restore the example, then remove `**options` from the delegation call only, and trace why the required `branch` disappears. Repair the call before you continue.

**Predict.**

```quiz
With `stamp = 9` in the body, which lines print before the error?
- `body`, `before Card` and `hook 9`
- None
* `body` and `before Card`
```

```quiz
Without `**options` in the delegation call, what goes wrong?
* `Branch`'s hook is called without `branch`, and raises `TypeError`
- `Card` is created without a branch
- `Stamp` raises `ValueError`
```

## 4 · Worked example: who sees which keyword

Each layer now prints the keywords it can see. `Mini` subclasses `Card` and names no metaclass. Predict all seven lines, then press **Show example output**.

```runbox
# Worked example: who sees which class keyword
class Stamp(type):
    def __new__(mcls, name, bases, namespace, *, edition, **options):
        print("Stamp sees", name, edition, sorted(options))
        namespace["stamp"] = edition
        return super().__new__(mcls, name, bases, namespace, **options)

class Branch:
    def __init_subclass__(cls, *, branch, **options):
        print("Branch sees", cls.__name__, branch, sorted(options))
        super().__init_subclass__(**options)
        cls.branch = branch

class Card(Branch, metaclass=Stamp, edition=2, branch="Bay"):
    pass

class Mini(Card, edition=3, branch="Pier"):
    pass

for cls in [Card, Mini]:
    print(cls.__name__, type(cls).__name__, cls.stamp, cls.branch)
print(issubclass(Stamp, type), isinstance(Mini, type))
```

```output
Stamp sees Card 2 ['branch']
Branch sees Card Bay []
Stamp sees Mini 3 ['branch']
Branch sees Mini Pier []
Card Stamp 2 Bay
Mini Stamp 3 Pier
True True
```

`Stamp` sees `branch` among the options it forwards, but never `metaclass`: Python consumed that keyword itself. `Branch` sees nothing left over, so `object` receives nothing. `Mini` names no metaclass, yet `Stamp` runs again: Python picks the metaclass from the bases, and `Card`'s metaclass is `Stamp`. The last line shows that `Stamp` is a kind of `type`, so `Mini` is still an ordinary class in every other way.

Now delete `edition=3` from `Mini`'s header. Predict which layer complains, and whether any line about `Mini` prints.

## 5 · Metaclasses on one card

**Predict.**

```quiz
Why does `Stamp.__new__` check the namespace before calling `super().__new__`?
- Because `type.__new__` empties the namespace
* So a bad class is rejected before `type` builds it and runs the parent hooks
- Because `__new__` can't raise an error after delegating
```

| Layer | Receives | Today's job |
|---|---|---|
| class body | a fresh namespace | runs first and fills the namespace |
| `Stamp.__new__` | name, bases, namespace and `edition` | reserves `stamp` and fills it in |
| `Branch.__init_subclass__` | the new class and `branch` | saves `branch` on the class |
| `object.__init_subclass__` | whatever is left | must receive nothing |

The rule for the day: **a metaclass checks the namespace before the class exists, and a parent hook works on the class once it does. Every layer forwards the options it doesn't own.**

**Independent practice** Require `edition` to be a positive integer, excluding booleans, and add the validation before delegation. Predict and check the results for `True`, `0` and `3`, and record which definitions reach the hook. If the only requirement were to save a branch name on future subclasses, explain how a parent hook alone could do it.

## 6 · Exit ticket

In two or three sentences: **Give the type of `Card` and the type of `Card()`. Name the precise operation during which `Branch` sees the new class.** Save your answer to `submissions/lesson_048_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Creating the class object](https://docs.python.org/3/reference/datamodel.html#creating-the-class-object) in the Python data model. Find the numbered steps that `type.__new__` runs after it creates the class object, and the paragraph on how it copies the namespace. Pairs with Sections 2 and 4.

**Coming up:** HW-019, the branch label factory, is due **{date:homework-HW-019}, 11:59 p.m. CT**. The Pack 16 lab, a Meridian card registry built with a metaclass and cooperative hooks, and the Pack 16 quiz are on **{date:lab-Week-16}**. Pack 17 starts on {date:class-L049} with [Lesson 049: search, match and fullmatch](../week_17/class_049.html).

Python Data Model · Creating the class object | https://docs.python.org/3/reference/datamodel.html#creating-the-class-object
