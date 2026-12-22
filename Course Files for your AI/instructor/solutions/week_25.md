# HW-028
## Test each specification in turn
Labels: common
`__format__` works through the known specifications and ends with a `ValueError` for everything else. `__bytes__` asks for the `tag` format, so the rule with the two digits exists only once. If the shelf label changes one day, the bytes change with it.
```python
class Shelf:
    __slots__ = ("aisle", "bay")

    def __init__(self, aisle, bay):
        self.aisle = aisle
        self.bay = bay

    def __format__(self, spec):
        if spec == "":
            return f"{self.aisle}{self.bay}"
        if spec == "tag":
            return f"{self.aisle}-{self.bay:02d}"
        raise ValueError(f"unknown shelf format: {spec!r}")

    def __bytes__(self):
        return format(self, "tag").encode("ascii")
```
## Keep the patterns in a dictionary
All formats stand in one table, and `__format__` only looks up the right pattern. A new format is one more line in the table. The table belongs to the class, not to each shelf, so it needs no place in `__slots__`.
```python
class Shelf:
    __slots__ = ("aisle", "bay")
    PATTERNS = {"": "{}{}", "tag": "{}-{:02d}"}

    def __init__(self, aisle, bay):
        self.aisle = aisle
        self.bay = bay

    def __format__(self, spec):
        if spec not in self.PATTERNS:
            raise ValueError(f"unknown shelf format: {spec!r}")
        return self.PATTERNS[spec].format(self.aisle, self.bay)

    def __bytes__(self):
        return bytes(f"{self:tag}", "ascii")
```
## Give the tag its own method
The tag text comes from a normal method, and both hooks call it. You can also call `shelf.tag()` directly, which is easier to find and to test than a format specification. The price is one more public method that you have to keep.
```python
class Shelf:
    __slots__ = ("aisle", "bay")

    def __init__(self, aisle, bay):
        self.aisle = aisle
        self.bay = bay

    def tag(self):
        return f"{self.aisle}-{self.bay:02d}"

    def __format__(self, spec):
        if spec not in ("", "tag"):
            raise ValueError("use an empty specification or 'tag'")
        if spec:
            return self.tag()
        return f"{self.aisle}{self.bay}"

    def __bytes__(self):
        return self.tag().encode("ascii")
```

# LAB-25
## Attach the hooks to the module
Labels: common
Python asks `module.__getattr__` only when it cannot find a name. The first read of `summary` builds the text and stores it as a normal attribute, so the next read never reaches the hook. `.pop` with a second value removes the stored text and stays silent when there is none.
```python
def make_branch(name, codes, events):
    module = ModuleType(name)
    module.branch = name
    module.__all__ = ["branch", "summary"]

    def load(key):
        if key != "summary":
            raise AttributeError(key)
        events.append(name)
        module.summary = f"{name}/{len(set(codes))}"
        return module.summary

    module.__getattr__ = load
    module.__dir__ = lambda: list(module.__all__)
    return module


def invalidate(module):
    vars(module).pop("summary", None)
```
## Write a class for branch modules
The hooks become methods, and the data they need are attributes instead of names from a surrounding function. This is easier to read when the module gets more hooks. `make_branch` stays as the simple way in. The `if` in `invalidate` looks into `vars`, because `hasattr` would build the summary.
```python
class BranchModule(ModuleType):
    def __init__(self, name, codes, events):
        super().__init__(name)
        self.branch = name
        self.__all__ = ["branch", "summary"]
        self._codes = codes
        self._events = events

    def __dir__(self):
        return list(self.__all__)

    def __getattr__(self, key):
        if key != "summary":
            raise AttributeError(key)
        self._events.append(self.branch)
        self.summary = f"{self.branch}/{len(set(self._codes))}"
        return self.summary


def make_branch(name, codes, events):
    return BranchModule(name, codes, events)


def invalidate(module):
    if "summary" in vars(module):
        del module.summary
```
## Fill the dictionary of the module
A module keeps its names in a dictionary, and `vars` gives you that dictionary. Writing into it is the same as setting attributes. It shows that a module is not magic. `invalidate` simply tries to delete the text and accepts that it may not be there.
```python
def make_branch(name, codes, events):
    module = ModuleType(name)
    names = vars(module)

    def load(key):
        if key == "summary":
            events.append(name)
            names["summary"] = "{}/{}".format(name, len(set(codes)))
            return names["summary"]
        raise AttributeError(f"{name} has no attribute {key}")

    def public_names():
        return ["branch", "summary"]

    names["branch"] = name
    names["__all__"] = public_names()
    names["__getattr__"] = load
    names["__dir__"] = public_names
    return module


def invalidate(module):
    try:
        del module.summary
    except AttributeError:
        pass
```
