# Workshop 5 · Typed records and reliable cleanup

After [Pack 20](../week_20/README.md) · Python 3.11+ for the full exercise · Four 20-minute blocks and a 30-minute challenge. Work in memory with synthetic records. Predict the result before running each independent example. Spend the last ten minutes of each block on the change request.

Meridian needs a validated shelf measurement and a temporary report buffer. The model describes the values. A context manager controls how long the buffer remains usable.

## A · Describe the input

Annotations help editors suggest operations, help reviewers understand intent and let static checkers find incompatible calls. A runtime caller can still pass unexpected values.

```python
from typing import NamedTuple

class Row(NamedTuple):
    code: str
    count: int

def twice(count: int) -> int:
    return count * 2

rows: list[Row] = [Row("07", 4)]
print(rows[0].code, rows[0][1], twice(rows[0].count))
print(twice("4"))
```

The final call violates the annotation, yet string repetition succeeds. NamedTuple combines named fields with positional unpacking and tuple equality. Its positions are fixed. A mutable field can still change internally.

**Try it.** Annotate a function that takes a list of Row values and returns the sum of their counts. Describe a static warning for supplying a list of dictionaries. Decide where to validate data from a CSV reader before building the rows.

## B · Generate a model

The dataclass decorator can generate initialization, representation and equality methods from annotated fields. Generated equality compares matching class instances by participating fields. Field metadata carries information for tools. The dataclass does not interpret a unit label as validation.

```python
from dataclasses import dataclass, field, fields, FrozenInstanceError

@dataclass(kw_only=True, slots=True, frozen=True)
class Shelf:
    code: str
    width: int = field(metadata={"unit": "cm"})
    usable: int = field(init=False)

    def __post_init__(self):
        if type(self.width) is not int or self.width < 2:
            raise ValueError("width")
        object.__setattr__(self, "usable", self.width - 2)

shelf = Shelf(code="07", width=10)
print(shelf, shelf == Shelf(width=10, code="07"))
print(fields(Shelf)[1].metadata["unit"], hasattr(shelf, "__dict__"))
try:
    shelf.width = 12
except FrozenInstanceError:
    print("blocked")
```

Keyword-only parameters keep similar values explicit. The generated initializer calls the post-init hook. A derived field excluded from input can be assigned there with object.__setattr__ on a frozen instance. Frozen blocks ordinary field reassignment. Slots provide dedicated storage and can save memory by avoiding a per-instance dictionary. A base class can still supply a dictionary. Neither feature recursively freezes a list.

**Choose a model.** NamedTuple is useful for small positional values. A dataclass supports custom methods, generated behavior and explicit validation. A third-party Pydantic model can validate inputs and may convert values unless configured for strict handling. Consider that dependency and validation overhead when data crosses a service boundary. Measure on representative inputs before making performance claims. No third-party installation is needed here.

**Try it.** Predict positional construction, a Boolean width and an explicit usable argument. Add a new field with `field(default_factory=list)` in a scratch variant. Test appending to the list and assigning a replacement list separately.

## C · Release a resource

A with statement calls __enter__ and binds its return value. After successful entry, __exit__ receives the exception type, exception and traceback, or three None values on normal exit. A truthy exit result suppresses an active exception. AbstractContextManager supplies a default entry returning self and requires a concrete exit.

```python
from contextlib import AbstractContextManager
from io import StringIO

class Report(AbstractContextManager):
    def __enter__(self):
        self.buffer = StringIO()
        return self.buffer

    def __exit__(self, kind, value, traceback):
        self.buffer.close()
        print("closed", kind.__name__ if kind else "normal")
        return False

try:
    with Report() as stream:
        stream.write("Bay")
        raise ValueError("missing count")
except ValueError as error:
    print(str(error), stream.closed)
```

The caller sees the original error after the close. If entry itself fails, Python will not invoke this manager's exit. Release partially acquired resources during entry when necessary. A failure in cleanup can become the outward error and put the original in its context. Inspect both.

**Try it.** Remove the raise and print stream.closed after the block. Predict what would happen if exit returned True on the original path. Explain why swallowing a validation error could produce a misleading report.

## D · Manage a single yield

```python
from contextlib import contextmanager
from io import StringIO

@contextmanager
def report():
    buffer = StringIO()
    try:
        yield buffer
    finally:
        buffer.close()

for fail in (False, True):
    try:
        with report() as stream:
            stream.write("East")
            if fail:
                raise LookupError("branch")
            print(stream.getvalue())
    except LookupError:
        print("caught")
    print(stream.closed)
```

The generator yields exactly once per use. A body exception is thrown back at the yield point. Finally runs during both paths. If the generator catches the error just to log it, re-raise to preserve propagation. Falling through after catching it indicates suppression. Make a new manager for each use.

**Try it.** Sketch a manager that closes only after yield without a finally. Trace the path that skips close. Compare with the class version. Choose a generator for a short acquisition sequence or a class when the lifecycle requires explicit state and more operations.

## Transfer · Shelf cards

Submit S3-W5 as a module, tests and a design note.

1. Define a keyword-only frozen slotted dataclass Card with code (assume a string), capacity and held. Attach unit metadata "books" to capacity. Require exact integer counts and `0 <= held <= capacity`, raising ValueError otherwise. Derive free during post-init and exclude it from constructor arguments.
2. Annotate `line(card)` to return a string containing code, a slash and free. Compare your model with NamedTuple and Pydantic for this internal record.
3. Build CardBuffer with AbstractContextManager and a separate generator-based card_buffer. Each creates and yields or returns a fresh StringIO, closes on exit and allows failures to propagate.
4. Test generated equality, metadata, keyword-only input, a zero boundary, invalid counts, normal assignment rejection and both cleanup paths for each manager. Show that the exact exception object reaches the caller. Explain what would change if a manager suppressed that failure.

**Rubric · 20 points.** Five each for typed design, validation and derived fields, cleanup on both paths, and tests with design rationale. For recovery introduce a failing write and retest with a fresh fixture under [course policy](../../POLICIES.md).

References checked Dec 17, 2026. See [typing](https://docs.python.org/3/library/typing.html), [dataclasses](https://docs.python.org/3/library/dataclasses.html), [contextlib](https://docs.python.org/3/library/contextlib.html) and [Pydantic models](https://docs.pydantic.dev/latest/concepts/models/).
