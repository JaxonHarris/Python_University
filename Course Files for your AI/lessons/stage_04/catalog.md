# W4 · What does the catalog expose?

After [L075](../week_25/class_075.html) · Objectives 3.1–3.4 · CPython 3.12 · 100 minutes

Meridian loads thousands of shelf records. A scanner needs a stable byte sequence, the desk needs a readable label and most callers never need a parser. Design each boundary separately. Run the Python blocks independently with synthetic data, or trace them on paper. No package installation is needed.

## 1 · Choose a representation (20 minutes)

```python
from dataclasses import dataclass

@dataclass(slots=True)
class Shelf:
    number: int

    def __post_init__(self):
        if type(self.number) is not int or not 0 <= self.number <= 255:
            raise ValueError("one octet required")

    def __format__(self, spec):
        if spec == "":
            return f"S{self.number:03d}"
        if spec == "hex":
            return f"{self.number:02X}"
        raise ValueError(spec)

    def __bytes__(self):
        return bytes([83, self.number])

shelf = Shelf(65)
print(f"{shelf} {shelf:hex}", bytes(shelf))
print(hasattr(shelf, "__dict__"), type(Shelf.number).__name__)
```

Predict the first line before running. The desk sees S065 and hex 41. The scanner gets two octets, 83 and 65, displayed as `b'SA'`. The conversion hooks belong to the type. Neither hook exposes a memory address or depends on the layout of the record. Compare `bytes([65])` with `bytes(65)`, which allocates 65 zero bytes.

Inspect the second line. The class descriptor manages a slot for the number. The instance lacks a dictionary for arbitrary attributes. The constructor checks the input once. What happens to this contract if another caller later assigns 300? Propose a change for a record that should never mutate.

## 2 · Measure the records (25 minutes)

An ordinary instance normally allows new attributes through a dictionary. Slots can reduce overhead for many uniform records. A subclass without its own slots can regain a dictionary. A base with a dictionary passes that flexibility on. Two unrelated bases with nonempty slot layouts can conflict at class creation. For a mixin that adds only methods, consider `__slots__ = ()`.

```python
from dataclasses import dataclass
from timeit import repeat
import tracemalloc

@dataclass
class Flexible:
    code: int

@dataclass(slots=True)
class Compact:
    code: int

class Extended(Compact):
    pass

class Fixed(Compact):
    __slots__ = ()

def measure(cls):
    cls(7)
    tracemalloc.start()
    try:
        rows = [cls(7) for _ in range(5000)]
        live, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    def read():
        return sum(row.code for row in rows)
    assert read() == 35000
    return live, peak, min(repeat(read, number=50, repeat=5))

print([hasattr(cls(7), "__dict__") for cls in (Flexible, Compact, Extended, Fixed)])
for cls in (Flexible, Compact):
    print(cls.__name__, measure(cls))
```

Use a fresh interpreter with tracing initially off. Repeat in reverse order. Compare live bytes, peak bytes and the fastest of five batches in seconds. The timer includes iteration and addition too. Keep the row count, values and lookup loop fixed. A shallow size of one object can miss its dictionary. This trace includes the list and traced allocations during construction. Neither measurement gives total process memory.

On paper use these **illustrative** rows instead. Flexible holds 442,000 bytes and takes 0.0070 seconds per batch. Compact holds 242,000 bytes and takes 0.0071 seconds. Compute the difference per record. Would you promise a speed increase? If you need vendor-specific annotations, compare a separate metadata table with keeping a dictionary on every record.

## 3 · Follow the name (15 minutes)

```python
label = "catalog"
def branch(label):
    def display(code):
        return locals()["code"], label, globals()["label"], len(code)
    return display

print(branch("west")("S065"))
```

Mark each lookup as local, enclosing, global or built-in. The closure captures the branch argument. A bare name follows scopes, while `catalog.label` asks a particular module for an attribute. Inspect `locals()` for clues rather than using writes to change local variables.

On paper, two packages export `display`. A wildcard import from each binds the second provider over the first in the caller. An update to an export list could silently change which formatter handles a record. Write two explicit, qualified calls. Explain what happens if a local assignment to `label` appears after an attempted read in display.

## 4 · Load only on demand (20 minutes)

```python
from types import ModuleType

catalog = ModuleType("catalog")
catalog.__all__ = ["parse"]
loads = []

def resolve(name):
    if name != "parse":
        raise AttributeError(name)
    loads.append(name)
    catalog.parse = int
    return catalog.parse

catalog.__getattr__ = resolve
catalog.__dir__ = lambda: list(catalog.__all__)
print(dir(catalog), "parse" in vars(catalog), len(loads))
print(catalog.parse("17"), catalog.parse("18"), len(loads))
```

The first discovery advertises parse without loading it. The first missing attribute lookup invokes the hook. The second read finds the cached function. `vars(catalog)` exposes the module dictionary directly. Reading a missing dictionary key would raise KeyError. A bare unresolved name inside the module would raise NameError. Neither triggers this hook.

For a real package with a sibling `_parser.py`, sketch this replacement on paper in `catalog/__init__.py`.

```text
__all__ = ["parse"]

def __dir__():
    return list(__all__)

def __getattr__(name):
    if name != "parse":
        raise AttributeError(name)
    from ._parser import parse
    globals()[name] = parse
    return parse
```

An import inside the hook defers loading the sibling until needed. This also defers import errors. A wildcard import can request every exported name and defeat that benefit. A leading underscore signals an internal name. Callers may still reach internal objects. Keep secrets outside this boundary.

## 5 · Transfer to the archive (20 minutes)

Build a slotted, frozen dataclass `Ticket` with a single integer field `code` in 0–99. Reject booleans and invalid values with ValueError. Format 7 as T07 by default and 07 for the spec `digits`. Reject unknown specs. For a scanner emit the single byte with value 7. Implement an in-memory module `archive` exposing only Ticket through discovery and wildcard exports. Simulate loading with a list recording each resolution of Ticket. Repeated reads must return the same class. Unknown names must raise AttributeError without adding to the list.

Put together the implementation, your measurement comparison, scope predictions and checks for 0, 7, 99, an invalid code, an unknown format, mutation and a missing attribute. Show discovery before the first load and after two reads. Explain where you would use a flexible record instead. Then compare with the answer notes.

Use the [Pack 25 readings](../week_25/README.md), [dataclass options](https://docs.python.org/3.12/library/dataclasses.html#dataclasses.dataclass) and [timeit trials](https://docs.python.org/3.12/library/timeit.html#timeit.repeat). Return to the [workshops](README.md).
