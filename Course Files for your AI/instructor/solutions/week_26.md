# HW-029
## Join the brackets with plus
Labels: common
`Frame` only knows its own job: one bracket before the text and one after it. `super()` decides who delivers the text in the middle. The class `Stamp` in the starter is written in the same style, so the two are easy to compare.
```python
class Frame(Base):
    def render(self, code):
        return "[" + super().render(code) + "]"
```
## Name the inner result first
The text from the next class gets a name before the brackets are added. That gives you a good place to look when a result surprises you. Print `inner` there, and you see exactly what the next class delivered.
```python
class Frame(Base):
    def render(self, code):
        inner = super().render(code)
        return f"[{inner}]"
```
## Write the long form of super
`super()` is short for `super(Frame, self)`: look for the next class after `Frame` in the order of this object. The long form shows that the order comes from `self`. In a `Desk`, the next class is `Stamp`. People normally write the short form, because the long one must be changed when the class gets a new name.
```python
class Frame(Base):
    def render(self, code):
        return "[{}]".format(super(Frame, self).render(code))
```

# LAB-26
## Remember the registry in the function
Labels: common
Every call to `new_family` creates its own `registry`, and both inner parts remember it. Nothing outside can reach it by accident. The two checks have separate messages, so the author of a new class sees at once what went wrong. `Broken` has the right method name, which is all that `isinstance` checks here.
```python
def new_family():
    registry = {}

    class Formatter:
        def __init_subclass__(cls, *, key, **rest):
            super().__init_subclass__(**rest)
            if key == "":
                raise ValueError("a key cannot be empty")
            if key in registry:
                raise ValueError(f"the key {key!r} is already taken")
            registry[key] = cls

    def make(key):
        return registry[key]()

    return Formatter, make


@runtime_checkable
class Renderer(Protocol):
    def render(self, code: str) -> str:
        ...


class Broken:
    def render(self):
        return "no code argument"
```
## Keep the registry on the base class
The dictionary is an attribute of `Formatter`. You can look at it while you debug, for example with `print(Formatter._registry)`. The underscore only asks others not to touch it. The code writes `Formatter._registry` and not `cls._registry`, so a subclass with an attribute of the same name cannot get in the way.
```python
def new_family():
    class Formatter:
        _registry = {}

        def __init_subclass__(cls, *, key, **rest):
            super().__init_subclass__(**rest)
            if not key or key in Formatter._registry:
                raise ValueError(f"cannot use the key {key!r}")
            Formatter._registry[key] = cls

    def make(key):
        cls = Formatter._registry[key]
        return cls()

    return Formatter, make


@runtime_checkable
class Renderer(Protocol):
    def render(self, code: str) -> str:
        """Return the text for one code."""


class Broken:
    def render(self, code, style):
        return style + code
```
## Move the rules into a helper
The hook only hands the class over, and `register` holds the rules for a key. The same helper could serve a class decorator later, without a second copy of the checks. For a small family like this one, the extra function is not necessary.
```python
def new_family():
    registry = {}

    def register(key, cls):
        if not key:
            raise ValueError("a key cannot be empty")
        if key in registry:
            raise ValueError(f"{key!r} belongs to {registry[key].__name__}")
        registry[key] = cls

    class Formatter:
        def __init_subclass__(cls, *, key, **rest):
            super().__init_subclass__(**rest)
            register(key, cls)

    def make(key):
        return registry[key]()

    return Formatter, make


@runtime_checkable
class Renderer(Protocol):
    def render(self, code: str) -> str:
        raise NotImplementedError


class Broken:
    def render(self, code):
        raise ValueError("this renderer never works")
```
