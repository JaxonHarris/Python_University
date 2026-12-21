# Workshop 2 · Contracts and failure reports

After [Pack 16](../week_16/README.md) · Four 20-minute blocks plus one 30-minute transfer. Use **Python 3.11 or newer** for this workshop. On an older interpreter, trace the examples on paper. The parser must support `except*` even if that branch never runs. Run each block independently. Spend five minutes predicting, five observing and ten explaining or changing a case.

Meridian Library receives shelf counts from several branches. A missing method should prevent a reader from starting. A bad row should carry its cause. Several bad rows should be visible together.

## A · Require two capabilities

An abstract base class can require an operation while still providing shared behavior. Combine two independent contracts. Each abstract method must have a concrete implementation before instantiation.

```python
from abc import ABC, abstractmethod

class Reader(ABC):
    @abstractmethod
    def read(self, text):
        pass

class Reporter(ABC):
    @abstractmethod
    def report(self, count):
        pass

    def summary(self, text):
        return self.report(self.read(text))

class Partial(Reader, Reporter):
    def read(self, text):
        return int(text)

class Desk(Partial):
    def report(self, count):
        return f"copies={count}"

try:
    Partial()
except TypeError:
    print(sorted(Partial.__abstractmethods__))
print(Desk().summary("7"))
```

Partial is a valid class object. Construction of an instance fails because report remains abstract. Desk supplies that method and reuses summary. ABC machinery does not test that the result is correct or that a replacement accepts the right arguments.

**Try it.** Remove count from the signature of the concrete report. Predict whether the failure moves to class definition, instantiation or invocation. Move summary to a joint base inheriting Reader and Reporter. Which interface assumptions become clearer?

## B · Inspect class creation

A metaclass can validate or supply facts before the new class becomes available. Here the version is needed by every class's reporting method. For a single class a constant would be simpler.

```python
class Version(type):
    def __new__(mcls, name, bases, namespace):
        namespace["revision"] = namespace.get("revision", 1)
        return super().__new__(mcls, name, bases, namespace)

class Form(metaclass=Version):
    revision = 4

    @classmethod
    def describe(cls):
        return cls.__name__, cls.revision

class Branch(Form):
    pass

print(Branch.__class__ is Version, type(Version) is type)
print(Branch.__bases__[0].__name__, "revision" in Branch.__dict__)
print(Form.describe(), Branch.describe())
```

The metaclass inspects the new body's namespace. Branch has no local revision at that point. Version supplies 1, shadowing Form's 4. The inherited class method reads through cls. Calling Branch() later makes an instance. Its type is Branch.

**Try it.** Build another subclass with `type("Annex", (Form,), {"revision": 8})`. Trace the selected metaclass and describe its result. Remove the default insertion in Version and compare Branch again. If a metaclass must combine with ABC, use a compatible subclass of ABCMeta.

## C · Keep the original failure

Exceptions are objects. A traceback links frames where a failure traveled. An implicit chain records the error being handled as context. An explicit cause tells readers which earlier failure explains the translated one. A diagnostic note can identify a synthetic row without exposing raw data.

```python
class BadCount(Exception):
    pass

def parse(mode):
    try:
        int("bad")
    except ValueError as source:
        error = BadCount("invalid count")
        error.add_note("row 4")
        if mode == "explicit":
            raise error from source
        if mode == "hidden":
            raise error from None
        raise error

for mode in ["implicit", "explicit", "hidden"]:
    try:
        parse(mode)
    except BadCount as error:
        print(mode, type(error.__context__).__name__,
              type(error.__cause__).__name__, error.__suppress_context__)
        tb = error.__traceback__
        while tb.tb_next:
            tb = tb.tb_next
        print(error.args[0], error.__notes__[0], tb.tb_frame.f_code.co_name)
```

All three retain the ValueError in context. Only the explicit case sets it as cause. The hidden case suppresses automatic context display, leaving the original available for inspection. A bare raise in the original handler would propagate that same exception. Throwing a new failure from cleanup can mask the useful diagnosis. Keep cleanup narrow and test the original error path.

**Try it.** Replace the hidden branch with a bare raise. Add a separate outer ValueError handler first. Which object carries the note? Explain why catching every exception and returning zero would corrupt an inventory.

## D · Route independent failures

A list can hold errors for inspection, but merely returning a list leaves every caller responsible for checking it. An ExceptionGroup can raise multiple failures as one structured exception. This can model independent batch jobs or concurrent tasks. The example is sequential. Each handler receives a matching subgroup, preserving the relevant nesting.

```python
def leaves(group):
    for part in group.exceptions:
        if isinstance(part, ExceptionGroup):
            yield from leaves(part)
        else:
            yield part

bad = ValueError("digits")
bad.add_note("row 2")
batch = ExceptionGroup("batch", [
    ExceptionGroup("east", [bad, TypeError("shape")]),
    ValueError("negative"),
    LookupError("branch")
])
try:
    try:
        raise batch
    except* ValueError as values:
        print(values.message, [str(e) for e in leaves(values)])
        print(next(leaves(values)).__notes__)
    except* TypeError as shapes:
        print([str(e) for e in leaves(shapes)])
except* LookupError as remaining:
    print(remaining.message, [str(e) for e in leaves(remaining)])
```

Both inner handlers run. The unmatched lookup failure propagates to the outer handler. A regular `except ValueError` would inspect the group object itself and miss its leaves. An ordinary except and an except-star clause cannot share one try statement. Use nested blocks when both are needed.

**Try it.** Call `batch.split(ValueError)` to get the matching and residual groups without raising. Compare leaf counts with top-level child counts. Predict what happens if the outer handler is removed. Decide when a list of validation messages would be enough and when the caller must be forced to handle failures.

## Transfer · Branch imports

Submit a scratch module, tests and a one-paragraph diagnosis as S3-W2.

1. Create abstract Reader and Reporter contracts for read(value) and report(counts). Implement Desk inheriting both. A compatible ABCMeta subclass must supply a default revision of 1 in each new namespace unless that body declares one. A class method should expose the actual class name and revision.
2. In read require a string. Raise TypeError for other input. Parse with int. Translate conversion failures into BadCount using an explicit cause. Raise BadCount directly for a negative result. In report return the sum.
3. Implement run(values) on Desk. Process all rows in order. Add a note of the form `row 1` using one-based positions to each BadCount or TypeError. Raise one ExceptionGroup with message `counts` if any failed. Otherwise return report's result. Unexpected exceptions should escape.
4. Test success, empty input, both bad-count paths, a non-string, retained causes, notes and subclass metadata. Demonstrate nested partial handling on a mixed batch. Explain why the outer handler still runs. Compare your behavior with returning only successful counts.

**Rubric · 20 points.** Five each for contracts and metadata, exception identity and cause, group structure and routing, and independent tests with explanation. Revisit a weak block and use a fresh batch for reassessment under [course policy](../../POLICIES.md).

## Sources

Python references checked Dec 17, 2026. See [ABCMeta](https://docs.python.org/3/library/abc.html#abc.ABCMeta), [class creation](https://docs.python.org/3/reference/datamodel.html#customizing-class-creation), [exception context](https://docs.python.org/3/library/exceptions.html#exception-context), [exception groups](https://docs.python.org/3/library/exceptions.html#exception-groups) and [except-star](https://docs.python.org/3/reference/compound_stmts.html#except-star).
