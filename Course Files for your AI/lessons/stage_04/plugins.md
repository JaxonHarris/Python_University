# W5 · When does a plugin fail?

After [L078](../week_26/class_078.html) · Objectives 4.1–4.4 · CPython 3.12 · 110 flexible minutes

Meridian has a receipt formatter that passed an interface check and failed at the first call. Separate four questions. Can the class be defined? Can an instance be created? Will a checker accept the provider? Does the actual call work?

Use independent Python blocks with synthetic values or trace on paper. The type checker exercises are predictions. No checker or third-party plugin is needed.

## 1 · Compare three promises (25 minutes)

```python
from abc import ABC, abstractmethod
from typing import Protocol, runtime_checkable

class Provider(ABC):
    @property
    @abstractmethod
    def key(self) -> str: ...

    def label(self):
        return self.key.upper()

class Missing(Provider):
    pass

@runtime_checkable
class Renderer(Protocol):
    def render(self, count: int) -> str: ...

class Legacy:
    def render(self) -> str:
        return "old"

Provider.register(Legacy)
item = Legacy()
print(isinstance(item, Provider), hasattr(item, "label"))
print(isinstance(item, Renderer))
for attempt in (Missing, lambda: item.render(2)):
    try:
        attempt()
    except TypeError:
        print("failed")
```

Predict each line. Missing is a nominal subclass with an unimplemented abstract property. Its class exists, but calling it to create an instance fails. Registering Legacy makes it a virtual subclass. Registration neither inspects key nor inserts Provider into Legacy’s method resolution order. The protocol check sees render but does not verify its signature. The call supplies an extra argument.

For a related family needing the shared label implementation, choose inheritance. For independent providers that already render counts, a structural protocol describes the call without forcing a shared ancestor. Ordinary protocols support static checking. Add `@runtime_checkable` when a shallow runtime check serves a specific purpose. Preserve a behavioral test either way.

**Paper checker.** Assume each row is a method on a separate provider, with the same parameter name and calling convention as Renderer. Mark which assignments to `r: Renderer` a static checker such as mypy should accept and give a counterexample for each rejection.

| Provider | Input type for count | Result type |
|---|---|---|
| A | object | str |
| B | bool | str |
| C | int | object |
| D | int | FancyText, a subclass of str |

Parameters may widen because every promised input must still work. Results may narrow because each result still satisfies the caller. These are contravariant parameters and covariant results. For a writable field the caller can both read and assign. Explain why promising a writable object field is unsafe for an implementation that only accepts strings.

## 2 · Follow the next provider (20 minutes)

```python
class Base:
    def parts(self):
        return ["receipt"]

class Stamp(Base):
    def parts(self):
        return ["stamp"] + super().parts()

class Border(Base):
    def parts(self):
        return ["border"] + super().parts()

class Print(Stamp, Border):
    pass

print([cls.__name__ for cls in Print.mro()])
print(Print().parts())
```

C3 merges the parent orders [Stamp, Base, object], [Border, Base, object] and the local list [Stamp, Border]. Choose a head that occurs in no remaining tail and remove it from each head where it occurs. Stamp qualifies. Base must wait because it follows Border in the second list. The order after Print is Stamp, Border, Base, object. A call to super inside Stamp continues with Border for this instance.

Predict the effect of calling `Base.parts(self)` directly in Stamp. Then sketch a second class with the parent order reversed. Why would trying to inherit from both versions force inconsistent precedence?

## 3 · Observe class creation (30 minutes)

```python
events = []

class ReceiptMeta(type):
    @classmethod
    def __prepare__(mcls, name, bases):
        events.append("prepare")
        return {"edition": 1}

    def __new__(mcls, name, bases, namespace):
        events.append("meta new")
        if type(namespace["edition"]) is not int or namespace["edition"] < 1:
            raise TypeError("bad edition")
        return super().__new__(mcls, name, bases, namespace)

    def __init__(cls, name, bases, namespace):
        events.append("meta init")
        super().__init__(name, bases, namespace)

class Receipt:
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        events.append("subclass")

def reviewed(cls):
    events.append("decorator")
    return cls

@reviewed
class East(Receipt, metaclass=ReceiptMeta):
    events.append("body")
    def __new__(cls):
        events.append("instance new")
        return super().__new__(cls)
    def __init__(self):
        events.append("instance init")

print(events, East.edition)
East()
print(events[-2:])
```

Trace the list before reading on. The metaclass prepares a namespace and supplies a default. The body can replace it. The metaclass validates the completed namespace in its own new method. While `type.__new__` constructs East it calls the parent’s subclass hook. Metaclass initialization follows. The decorator then receives the finished class. A later call to East creates and initializes an instance. These are separate operations.

Try adding `edition = 0` to East on paper. Mark the last event and explain whether the decorator runs. Passing the original namespace onward also preserves Python’s class cell for zero-argument super.

**Conflict review.** Suppose two bases use unrelated metaclasses Alpha and Beta derived directly from type. Python needs a candidate metaclass that is a subtype of both. This can fail even when both metaclasses are empty. A combined metaclass inheriting from both may work if their hooks cooperate. Replacing one customization with a decorator or a subclass hook can avoid that dependency. Distinguish this problem from the C3 conflict in section 2.

## 4 · Build a registry (35 minutes)

Implement an independent Receipt base using only `__init_subclass__` and a dictionary. A class statement such as `class West(Receipt, key="west"): ...` should register the class and give it an attribute `key`. Have the base consume key and forward remaining class keywords cooperatively. Require a nonempty lowercase ASCII letter string, a unique key and a callable render defined in the new class’s own namespace. Reject invalid definitions with TypeError before changing the registry. A missing key should fail too.

Write a factory that creates a fresh instance by key and raises KeyError for an unknown key. West should format 3 as `west/3`. Demonstrate duplicate rejection without losing the original provider. Include a deliberately wrong method signature that passes your callable check and fails when called. Use only disposable fictional providers.

Put together the registry and evidence for each requirement, the paper checker table, the two method orders and the class event trace. In four sentences justify choosing a hook, a decorator or a metaclass for a framework that must supply names **before** its class bodies run. Explain one cost of your choice. Then compare with the answer notes.

See the [Pack 26 readings](../week_26/README.md) and [Python class creation steps](https://docs.python.org/3.12/reference/datamodel.html#customizing-class-creation). Return to the [workshops](README.md).
