---
format: deep
prereq: Lesson 041 (template methods and shared checks), Lesson 034 (type hints) and Lesson 027 (instance attributes made fresh in `__init__`).
recall-answer: `Rogue` overrode the public `render` method itself, so the shared checks in `Report.render` never ran for it. The template method protects only subclasses that leave `render` alone and supply just `_body`.
recall-check: ["overr|replac|own render|skip|bypass|never ran|didn.t run|check"]
---
**What you'll be able to do after this lesson**

- Describe a **protocol**: the operations a caller depends on, and nothing more.
- Explain **structural typing**: a class fits by having the right members, not by inheriting.
- Write a function that accepts any provider with a compatible `render`.
- Explain why a protocol describes **shape**, never **behavior**, and choose tests that check behavior.
- Choose between a shared base class and a protocol.

**Recall · 2 minutes** In Lesson 041, why did `Rogue` print `-1 loans` when `Board` rejected `-1`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a renderer from another team

A partner library already has a renderer with exactly the right behavior. But its class belongs to another team, and it doesn't inherit from our `Report`. Must they change their inheritance tree for our desk to use it?

No. Our desk only ever **calls** `render(count)` and uses the string it gets back, so any object that can do that will work. Today you'll write that requirement down as a small **protocol**, and test an independent implementation against the same expectations.

## 1 · Describe what the caller needs

A **protocol** describes the operations a caller depends on. With **structural typing**, a type checker recognizes a compatible implementation by its members, even when the class never inherits from the protocol. When the program actually runs, the call uses ordinary method lookup, as always.

Our desk needs exactly one operation: it supplies a count and expects a string. In the protocol below, the method's body is `...`, an ellipsis, which stands in for an implementation. The independent classes do the real work.

**Predict.**

```quiz
What does the `Renderer` protocol promise a caller?
* An object with a `render` method that takes a count and returns a string
- An object that inherits from `Renderer`
- A particular way of formatting the count
```

```quiz
Does `Compact` need to be written `class Compact(Renderer):` for `ticket` to accept it?
- Yes, or Python raises `TypeError`
* No
- Yes, or the protocol's `...` runs instead
? It fits by having a compatible `render` method.
```

## 2 · Switch providers

```python
from typing import Protocol
class Renderer(Protocol):
    def render(self, count: int) -> str:
        ...
class Compact:
    def render(self, count: int) -> str:
        return str(count)
class Partner:
    def render(self, count: int) -> str:
        return "Total " + str(count)
def ticket(provider: Renderer, count: int) -> str:
    return "[" + provider.render(count) + "]"
print(ticket(Compact(), 0))
print(ticket(Partner(), 5))
```

Expect `[0]` and `[Total 5]`. Neither class declares `Renderer` as a base, and both support the call. The hint `provider: Renderer` tells readers and type checkers what `ticket` needs; at runtime, Python simply looks up `render` on whatever object arrives.

An abstract base, as in Lessons 040 and 041, remains useful for a family that shares **validation code**. A protocol lets a consumer accept a **separate** family too, one that shares nothing with yours except the operation.

**Predict.**

```quiz
What would `ticket(Partner(), 0)` return?
- `'[0]'`
- `'Total 0'`
* `'[Total 0]'`
```

```quiz
You pass `ticket` an object with no `render` method at all. When does the problem appear?
* When `ticket` calls `provider.render(count)`, which raises `AttributeError`
- When the object is created
- Never, because the protocol supplies `render`
```

## 3 · Distinguish shape from behavior

In a practice copy, change `Partner` so its `render` always returns `"Total 1"`. Its signature and return type still fit the protocol perfectly. A weak test that tries only a count of 1 would pass, while two other inputs, such as 0 and 5, would expose the mistake.

The annotation itself runs no validation. An optional `@runtime_checkable` protocol lets `isinstance` check that the members **exist**, but it doesn't confirm their parameters or their results.

**Predict.**

```quiz
`Partner.render` now always returns `"Total 1"`. Which single test would still pass?
- `ticket(Partner(), 0) == "[Total 0]"`
* `ticket(Partner(), 1) == "[Total 1]"`
- `ticket(Partner(), 5) == "[Total 5]"`
```

```quiz
What can a protocol describe, even with a type checker's help?
- That each result is correct
- That the class has been tested
* The shape
? Member names, parameters and types.
```

## 4 · Worked example: shape passes, behavior decides

This protocol is `@runtime_checkable`, so `isinstance` can check a provider's shape. Four providers go through the same steps: a shape check, then three tickets with known answers. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: a shape check, then examples with known results
from typing import Protocol, runtime_checkable

@runtime_checkable
class Renderer(Protocol):
    def render(self, count: int) -> str:
        ...

class Compact:
    def render(self, count: int) -> str:
        return str(count)

class Partner:
    def render(self, count: int) -> str:
        return "Total " + str(count)

class Stuck:
    def render(self, count: int) -> str:
        return "Total 1"

class Shelf:
    def label(self) -> str:
        return "A1"

def ticket(provider: Renderer, count: int) -> str:
    return "[" + provider.render(count) + "]"

for provider in [Compact(), Partner(), Stuck(), Shelf()]:
    name = type(provider).__name__
    if not isinstance(provider, Renderer):
        print(name, "has no render")
        continue
    tickets = []
    for count in [0, 1, 5]:
        tickets.append(ticket(provider, count))
    print(name, tickets)
```

```output
Compact ['[0]', '[1]', '[5]']
Partner ['[Total 0]', '[Total 1]', '[Total 5]']
Stuck ['[Total 1]', '[Total 1]', '[Total 1]']
Shelf has no render
```

The shape check sorts out `Shelf`, which has no `render` at all. It lets `Stuck` through, because `Stuck` has the right member; only the known results for 0 and 5 show that its count is wrong. With a count of 1 alone, `Stuck` would have looked exactly like `Partner`.

Now give `Shelf` a method `render(self)` with no count parameter, and predict what happens before you run it.

## 5 · Base class or protocol?

**Predict.**

```quiz
A family of renderers must all apply the same nonnegative check. Which tool lets them share that code?
* An abstract base class with a template method
- A protocol
- A type hint
```

| Question | Abstract base class | Protocol |
|---|---|---|
| must implementations inherit from it? | yes | no; matching members are enough |
| can it share code, such as validation? | yes, in its methods | no; it only describes |
| what does Python check at runtime? | abstract names, at construction | nothing, unless it's `@runtime_checkable` and you call `isinstance` |
| what catches a wrong result? | a test with known results | a test with known results |

The rule for the day: **describe the smallest promise the caller needs, accept anything with that shape, and test behavior with known results.**

**Independent practice** Build a `Recorder` with an instance list and a compatible `render` method that stores each count before returning its text. Call `ticket` twice with the same recorder, and check the exact output strings and the order of the recorded counts. Then create a second recorder and show that its history starts empty. Why would storing the history on the class spoil this test?

## 6 · Exit ticket

In two or three sentences: **State the smallest promise `ticket` needs. Give one failure a type checker could flag, and another that requires an example with a known result. When would you choose a shared implementation as well as a protocol?** Save your answer to `submissions/lesson_042_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`typing.Protocol`](https://docs.python.org/3/library/typing.html#typing.Protocol), then the one for [`runtime_checkable`](https://docs.python.org/3/library/typing.html#typing.runtime_checkable). Pairs with Sections 1 and 3.

**Coming up:** HW-017 is due **{date:homework-HW-017}, 11:59 p.m. CT**. The Pack 14 lab, checkout report providers built from an abstract base and a protocol, and the Pack 14 quiz are on **{date:lab-Week-14}**. Pack 15 starts on {date:class-L043} with [Lesson 043: higher-order functions and closures](../week_15/class_043.html).

Python Standard Library · typing.Protocol | https://docs.python.org/3/library/typing.html#typing.Protocol
