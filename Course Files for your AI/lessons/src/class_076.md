---
format: deep
prereq: Lesson 040 (abstract base classes), Lesson 030 (raising and catching exceptions) and Lesson 075 (lazy module interfaces).
recall-answer: **No**: `__dir__` only lists names for discovery, and the module `__getattr__` builds `summary` later, on the first read that ordinary lookup can't satisfy. **`"summary" in vars(desk)`** checks the cache without building, while `hasattr(desk, "summary")` reads the attribute and can trigger the build.
recall-check: ["\\bno\\b|not|isn't|doesn't|unbuilt|never", "vars|__dict__|namespace"]
---
**What you'll be able to do after this lesson**

- Choose between an abstract base class (ABC) and a `typing.Protocol` for a caller's contract.
- Predict when an ABC refuses to build an instance, and when a broken override slips through.
- Explain why `isinstance` with a runtime-checkable protocol can say `True` for an object whose call then fails.
- Say what `ABC.register` changes and what it leaves alone.
- Decide whether a replacement method accepts every input the contract promises.

**Recall · 2 minutes** In Lesson 075, after a module's `__dir__` lists `summary`, must the summary already be computed? Which check tells you whether it is cached, without building it?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: what does a caller need?

Meridian Library wants one receipt printer that accepts labels from several departments. The printer does exactly one thing with a department's object, `source.label(7)`, and expects a string back. The circulation desk, the lobby signs and the children's corner each wrote their own provider, and none of them share a base class.

Lesson 040 used an ABC to tie a family of classes together. Today you'll compare that with a **protocol**, which describes what the caller needs without any inheritance, and you'll see why a runtime check can approve a provider whose call is broken.

## 1 · Choose a contract

There are two ways to write down "has a `label(count)` method that returns text":

- An **ABC** is a **nominal** contract: a class takes part by inheriting from it, by name. That fits when Meridian owns the whole family and wants to share code, such as a `receipt` method that every provider inherits. An abstract method or abstract property left unimplemented prevents instantiation, with `TypeError`.
- A **`typing.Protocol`** is a **structural** contract: it lists the members a caller uses. A static type checker, such as mypy, can compare an unrelated class against that structure, and accept it without the class ever naming the protocol. That fits independently developed providers.

Two limits matter at runtime. An ABC checks only that each abstract **name** has been replaced: an override with the wrong parameters still lets the class be built. And an annotation such as `source: Labels` does **nothing** when the program runs; only a static checker reads it. Decorating a protocol with `@runtime_checkable` allows a limited `isinstance` check, which you'll probe next.

**Predict.**

```quiz
The children's corner wrote `Corner` with a correct `label(self, count)` method, and doesn't inherit anything from Meridian. Which contract can describe it without changing its bases?
* A protocol: it compares structure, not inheritance
- An ABC, as long as `Corner` overrides every abstract method
- Neither: Python requires a shared base class for a common method
```

```quiz
An ABC declares an abstract method `label(self, count)`. A child overrides it as `label(self)`, with no `count`. What happens on `Child()`?
- `TypeError`: the signature doesn't match the abstract method
* The instance is built; the mismatch shows up only when `label(7)` is called
- `AttributeError`: `count` is missing
```

## 2 · Probe a false positive

Both implementations have a method called label. Predict the two instance checks and both method calls. The controlled exception handler keeps the example running.

```python
from typing import Protocol, runtime_checkable
@runtime_checkable
class Labels(Protocol):
    def label(self, count: int) -> str: ...
class Desk:
    def label(self, count: int) -> str:
        return f"Desk {count}"
class Sign:
    def label(self) -> str:
        return "Lobby"
for source in (Desk(), Sign()):
    print(isinstance(source, Labels))
    try:
        print(source.label(7))
    except TypeError:
        print("call failed")
```

The output is four lines: `True`, `Desk 7`, `True`, `call failed`. Neither class names `Labels`, yet both instance checks succeed. A runtime-checkable protocol's `isinstance` only asks whether each required **member exists**. It does not look at the parameter list, the annotations or the return type. `Sign` has a `label`, so it passes, but `Sign.label` takes no `count`, so `source.label(7)` raises `TypeError`.

This example isolates a known signature error. In real code, a `TypeError` could also come from inside a correct method, so catching it this way can hide bugs. Treat the `isinstance` result as "has the name", never as "is safe to call".

**Predict.**

```quiz
`Sign` had no `label` method at all. What would `isinstance(Sign(), Labels)` give?
- `True`, because `Labels` is runtime-checkable
- `TypeError`, because protocols can't be used with `isinstance`
* `False`: the required member is missing
```

```quiz
What does the runtime check compare for `Labels`?
* Only that `label` exists on the object
- The name and the number of parameters of `label`
- The name, the parameters and the `-> str` return annotation
```

## 3 · Review the evidence

On paper, write `source: Labels = Sign()`. A static checker reports that `Sign` doesn't match `Labels`, because its `label` lacks the `count` parameter the protocol promises. That's the check the runtime test couldn't do. Now imagine a provider with the **right** signature that always returns `"Desk 0"`. Every checker is happy, and only a **test** of the exact text, such as `assertEqual(Desk().label(7), "Desk 7")`, notices the wrong business result.

An ABC can also adopt an unrelated class as a **virtual subclass**, with a call such as `Source.register(Sign)`, where `Source` is an ABC like the one in Section 4. Registration changes only the answers of `isinstance` and `issubclass`. It does not install any of the ABC's methods on `Sign`, it does not put the ABC in `Sign`'s method resolution order, and it checks nothing about `Sign`'s methods. So registration alone can't repair `Sign`: it would only make one more check say `True`.

**Predict.**

```quiz
A provider has the right signature, but `label(7)` returns `"Desk 0"`. What catches it?
- A static checker comparing it with `Labels`
* A unit test that checks the exact text for a chosen count
- `isinstance(source, Labels)`
```

```quiz
After `Source.register(Sign)`, can a `Sign` instance call a concrete `receipt` method defined on `Source`?
- Yes: registration adds the ABC's methods to `Sign`
- Only if `Sign` already has every abstract method
* No: registration changes `isinstance` answers, not lookup
```

## 4 · Worked example: what an ABC checks

`Source` is an ABC that Meridian owns. It has an abstract property, `branch`, an abstract method, `label`, and one shared method, `receipt`. Three children each make a different choice. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: what an ABC checks, and what it doesn't
from abc import ABC, abstractmethod

class Source(ABC):
    @property
    @abstractmethod
    def branch(self): ...
    @abstractmethod
    def label(self, count): ...
    def receipt(self, count):
        return f"{self.branch}: {self.label(count)}"

class Half(Source):
    def label(self, count):
        return f"Half {count}"

class Lobby(Source):
    branch = "Lake"
    def label(self):
        return "Lobby"

class Wide(Source):
    branch = "Bay"
    def label(self, count: object) -> str:
        return f"Wide {count!s}"

for cls in [Half, Lobby, Wide]:
    try:
        item = cls()
    except TypeError as error:
        print(cls.__name__, "not built:", error)
        continue
    try:
        print(cls.__name__, "built, receipt:", item.receipt(7))
    except TypeError as error:
        print(cls.__name__, "built, call failed:", error)

class Sign:
    def label(self):
        return "Sign"

Source.register(Sign)
print(isinstance(Sign(), Source), Source in Sign.__mro__, hasattr(Sign(), "receipt"))
```

```output
Half not built: Can't instantiate abstract class Half without an implementation for abstract method 'branch'
Lobby built, call failed: Lobby.label() takes 1 positional argument but 2 were given
Wide built, receipt: Bay: Wide 7
True False False
```

`Half` left the abstract property abstract, so ordinary construction fails at once. `Lobby` replaced both abstract names, so it is built, and the wrong signature waits until `receipt` calls `self.label(7)`: the "2 arguments" are `self` and `7`. `Wide` works and inherits the shared `receipt`, which a protocol could never give it. The last line shows registration at work: `Sign` passes `isinstance`, but `Source` is not in its MRO and it has no `receipt`.

`Wide.label` accepts **any** object, which is wider than the `int` the contract promises. That's safe: every int a caller may pass is an object, so the replacement accepts every promised call. The direction matters. A method that accepted only `bool`, a subclass of `int`, would reject `label(7)`, a call the contract allows. On the result side it goes the other way: returning a more specific `str` subclass keeps the promise, while returning an arbitrary object breaks it. Type theory calls these **contravariant** inputs and **covariant** results.

Now give `Half` a class attribute `branch = "Hill"`, and predict its new line.

## 5 · Contracts on one card

**Predict.**

```quiz
The contract promises `label(count: int) -> str`. Which replacement can serve every caller?
* `def label(self, count: object) -> str`
- `def label(self, count: bool) -> str`
- `def label(self, count: int) -> object`
```

| Tool | What it checks | When |
|---|---|---|
| ABC with `@abstractmethod` | every abstract name is replaced | at instantiation |
| `Protocol` + static checker | names, parameters and types | before the program runs |
| `@runtime_checkable` + `isinstance` | each member exists | at runtime, names only |
| `SomeABC.register(cls)` | nothing; it changes `isinstance` answers | when called |
| a unit test | the exact result for chosen inputs | when the tests run |

The rule for the day: **an ABC shares behaviour through inheritance, and a protocol describes what a caller needs. A runtime `isinstance` check only proves a name exists, so test the call itself and its exact result.**

**Independent practice** Write a third provider, `Kiosk`, whose `label` accepts any object and returns `f"Kiosk {count}"`. Write two tests for it, with counts 1 and 12, that check both the exact text and that the result is a `str`. Then write one sentence on when requiring a shared ABC, rather than a protocol, would justify making the providers inherit from Meridian's class.

## 6 · Exit ticket

In two or three sentences: **Give one reason to use a protocol for independently developed providers. Explain the false positive in the worked example of Section 2, and give one independent check that catches it.** Save your answer to `submissions/lesson_076_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [`typing.runtime_checkable`](https://docs.python.org/3.12/library/typing.html#typing.runtime_checkable) in the typing documentation. Find the note on what an `isinstance` check against a runtime-checkable protocol does **not** verify. Pairs with Sections 1 and 2.

**Coming up:** HW-029, the receipt chain, is due **{date:homework-HW-029}, 11:59 p.m. CT**. On {date:class-L077}, continue with [Lesson 077: trace cooperative methods](class_077.html).

Python 3.12 · runtime_checkable | https://docs.python.org/3.12/library/typing.html#typing.runtime_checkable
