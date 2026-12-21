---
format: deep
prereq: Lesson 031 (importing a module), Lesson 074 (scopes and deferred imports) and Lesson 073 (slots and conversion hooks).
recall-answer: Reading `zone` before `zone = "desk"` raises **`UnboundLocalError`**: the assignment makes `zone` local in the whole function, and the local has no value yet. To make an inner function advance a counter in its enclosing function, declare **`nonlocal`**, so the assignment rebinds the existing enclosing variable instead of creating a new local.
recall-check: ["unbound", "nonlocal|non-local|non local"]
---
**What you'll be able to do after this lesson**

- Tell apart three module features: the export list `__all__`, a module `__dir__` and a module `__getattr__`.
- Build a module attribute on first access and store it, so the second read does no work.
- Choose an observation, such as `vars(module)`, that does not trigger the build you're trying to watch.
- Explain why a wildcard import or `hasattr` can build an expensive value.
- Decide when a cached value is stale, and refresh it by deleting it.

**Recall · 2 minutes** In Lesson 074, a function reads `zone` on the line before `zone = "desk"`. What exception is raised, and why? Which declaration lets an inner function advance a counter that belongs to its enclosing function?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a small public surface

Each Meridian branch gets a small Python module that callers use like this: `desk.status` says whether the branch is open, and `desk.summary` describes its catalog. The status is cheap. The summary costs real work, because it has to look through every book code at the branch, and most callers never ask for it.

Lesson 074 showed that a bare name such as `zone` is looked up through scopes. Today's names are **qualified**: `desk.summary` is an attribute read on a module object, and a module can take part in that read. You'll design an interface that lists its public names, builds the summary only when someone asks for it, and still reports a misspelled name as an error.

## 1 · Three different questions

A module answers three separate questions, and each one has its own tool:

- **What does `from desk import *` copy?** The list `__all__`. If a module defines it, a wildcard import copies exactly the names listed, and every listed name must be available when the import asks for it. A name **left out** of `__all__` is still an ordinary attribute: `desk.helper` works as usual. `__all__` is a promise about wildcard imports, not a lock, so it can't keep anything confidential.
- **What does `dir(desk)` show?** A module-level `__dir__` function, taking **no** arguments, can return the list of names to show for discovery. Listing a name does not produce its value.
- **What happens when `desk.summary` isn't there?** When ordinary lookup of a module attribute fails, Python calls a module-level `__getattr__` with the missing name, a string. It either returns a value or raises `AttributeError`.

Both hooks are plain functions stored **in the module**. Neither receives a `self` argument: `__getattr__` gets only the name, and `__dir__` gets nothing.

The fallback applies to **attribute** reads from outside, such as `desk.summary` or `getattr(desk, "summary")`. Code inside the module that uses the bare global name `summary` doesn't go through attribute access, so it gets a `NameError`, not the hook. Ordinary clients should prefer explicit imports, such as `from desk import status`, over wildcards.

**Predict.**

```quiz
A module defines `helper` normally but leaves it out of `__all__`. What does `desk.helper` give?
- `AttributeError`, because `helper` isn't exported
- `None`
* The `helper` function: `__all__` only controls wildcard imports
```

```quiz
`desk.__dir__` returns `["status", "summary"]`, and `summary` hasn't been built. Does `dir(desk)` build it?
- Yes: `dir` reads every name it lists
* No: listing a name and producing its value are separate hooks
- No, but it raises `AttributeError` for `summary`
```

## 2 · Trace a lazy attribute

This module exists only in memory. ModuleType gives us a module object without creating files. Predict the first result and how many builds happen across the two reads. Both hooks are ordinary functions assigned to the module.

```python
from types import ModuleType
desk = ModuleType("desk")
desk.status = "open"
desk.__all__ = ["status", "summary"]
events = []
def missing(name):
    if name != "summary":
        raise AttributeError(name)
    events.append("built")
    desk.summary = "3 titles"
    return desk.summary
desk.__getattr__ = missing
desk.__dir__ = lambda: list(desk.__all__)
print(dir(desk), events)
print(desk.summary, desk.summary, events)
```

The first line prints `['status', 'summary'] []`. `dir(desk)` called the module's `__dir__`, which returned a copy of `__all__`, and nothing was built. `list(...)` makes a fresh list each time, so a caller who changes the result can't change `__all__`.

The second line prints `3 titles 3 titles ['built']`: **one** build for two reads. The first `desk.summary` finds no such attribute, so Python calls `missing("summary")`. That function records the build, stores the result as an **ordinary** attribute and returns it. The second read finds that stored attribute and never reaches `missing`. The hook only runs when normal lookup fails.

Any other name, such as `desk.sumary`, reaches the first `if` and raises `AttributeError`. That matters: `hasattr`, `getattr(desk, name, default)` and the import system all rely on `AttributeError` meaning "no such attribute". A hook that returned a generic value for every unknown name would hide spelling mistakes, and would make every `hasattr` check say `True`.

**Predict.**

```quiz
After the two reads, how many times has `missing` run?
- Twice, once per read
* Once: the second read finds the stored attribute
- Never: `__dir__` already built it
```

```quiz
What does `desk.sumary`, with the typo, do?
- Returns `"3 titles"`, because the hook handles missing names
* Raises `AttributeError`
- Returns `None`
```

## 3 · Choose an observation

You want to test that nothing has been built yet. How you **look** matters:

- `hasattr(desk, "summary")` really reads the attribute, and turns an `AttributeError` into `False`. On a cold module the read reaches `missing`, so checking for the summary **builds** it.
- `"summary" in vars(desk)` looks in the module's namespace dictionary and never calls the hook. It's the observation that keeps a cold cache cold.

Imports are attribute reads too. `from desk import status` reads only `status`. `from desk import *` reads **every** name in `__all__`, including the expensive one, and a custom `__dir__` can't prevent that. The runbox registers the in-memory module in `sys.modules` so that the import statements can find it. Predict all four lines.

```runbox
# Which observations and imports build the summary?
import sys
from types import ModuleType

desk = ModuleType("desk")
desk.status = "open"
desk.__all__ = ["status", "summary"]
events = []
def missing(name):
    if name != "summary":
        raise AttributeError(name)
    events.append("built")
    desk.summary = "3 titles"
    return desk.summary
desk.__getattr__ = missing

print("summary" in vars(desk), events)
sys.modules["desk"] = desk
from desk import status
print(status, events)
names = {}
exec("from desk import *", names)
print(sorted(k for k in names if k != "__builtins__"), events)
del desk.summary
print(hasattr(desk, "summary"), events)
```

```output
False []
open []
['status', 'summary'] ['built']
True ['built', 'built']
```

Looking in `vars` and the explicit import of `status` build nothing. The wildcard import copies both listed names, so it builds the summary. After `del desk.summary` the cache is empty again, and `hasattr` answers `True`, but only by building a second time.

**Predict.**

```quiz
Which check tells you whether `summary` is cached, without building it?
* `"summary" in vars(desk)`
- `hasattr(desk, "summary")`
- `"summary" in dir(desk)`
```

## 4 · Worked example: when the cache goes stale

In the lab, each branch module is made by a function, and the summary counts the **distinct** book codes in a list that grows when deliveries arrive. Read `make_branch` and predict the five lines, paying attention to the third.

```runbox
# Worked example: a lazy summary, a stale read and a refresh
from types import ModuleType

def make_branch(name, codes, events):
    branch = ModuleType(name)
    branch.status = "open"
    branch.__all__ = ["status", "summary"]
    def missing(attr):
        if attr != "summary":
            raise AttributeError(f"module {name!r} has no attribute {attr!r}")
        events.append("built")
        branch.summary = f"{name}/{len(set(codes))}"
        return branch.summary
    branch.__getattr__ = missing
    branch.__dir__ = lambda: list(branch.__all__)
    return branch

codes = ["A", "B", "A"]
events = []
bay = make_branch("Bay", codes, events)
print(dir(bay), "summary" in vars(bay), events)
print(bay.summary, bay.summary, events)
codes.append("C")
print(bay.summary, events)
del bay.summary
print(bay.summary, events)
try:
    bay.sumary
except AttributeError as error:
    print("AttributeError:", error)
```

```output
['status', 'summary'] False []
Bay/2 Bay/2 ['built']
Bay/2 ['built']
Bay/3 ['built', 'built']
AttributeError: module 'Bay' has no attribute 'sumary'
```

The codes hold two distinct values, so the first build gives `Bay/2`. When a delivery adds `C`, the summary is **stale**: ordinary lookup finds the stored `Bay/2` and the hook never runs, so nothing notices the new code. Deleting the stored attribute **invalidates** the cache, and the next read rebuilds `Bay/3`. The typo still raises `AttributeError`, now with a message in the same style as Python's own.

Notice that `missing` reaches `name`, `codes`, `events` and `branch` through the enclosing scope of `make_branch`: that's Lesson 074's closure at work. Each call to `make_branch` gives a new module with its **own** hook. If a second module's hook wrote to the first module instead, the second branch would rebuild on every read, and the first could show the wrong branch's summary.

Who should invalidate? The code that **accepts** a delivery knows the data changed, so it should delete the summary right after the change, or follow a stated refresh policy, such as rebuilding at most once a minute. Now remove `del bay.summary`, and predict the fourth line before you run it.

**Predict.**

```quiz
In `make_branch`, why does `bay.summary` grow from `Bay/2` to `Bay/3` only after `del bay.summary`?
- `len(set(codes))` was computed when `make_branch` ran
* The hook reads `codes` again, but only runs once the stored attribute is gone
- `codes.append` makes a new list that the hook can't see until it is deleted
```

## 5 · Module hooks on one card

**Predict.**

```quiz
A new record arrives after `summary` was built. Why does the next `desk.summary` still give the old value?
- `__getattr__` caches its last return value automatically
- `__dir__` keeps a copy of every listed value
* Ordinary lookup finds the stored attribute, so the hook never runs again
```

| Code | What it does |
|---|---|
| `__all__ = ["status", "summary"]` | the names a wildcard import copies; it hides nothing |
| `def __dir__():` | the names `dir(module)` shows; builds nothing |
| `def __getattr__(name):` | runs only when ordinary lookup fails; returns a value or raises `AttributeError` |
| `module.summary = value` inside the hook | stores the result, so later reads skip the hook |
| `"summary" in vars(module)` | checks the cache without building |
| `hasattr(module, "summary")` | reads the attribute, so it can build |
| `del module.summary` | invalidates; the next read rebuilds |

The rule for the day: **`__all__` says what a wildcard copies, `__dir__` says what to show, and `__getattr__` supplies what's missing. Store an expensive value once, observe it with `vars`, and delete it when its data changes.**

**Independent practice** Make two branch modules with `make_branch`, each with its own codes and its own events list, for example `["A", "B"]` and `["K"]`. Read each summary twice and check both events lists. Then write `invalidate(module)` that removes only a cached summary, does nothing when no summary is cached, and never triggers a build. Test it before any read, after a read, and twice in a row.

## 6 · Exit ticket

In two or three sentences: **Explain the separate roles of the export list, the directory hook and the missing-attribute hook. Which observation could verify that merely listing names leaves a catalog unbuilt?** Save your answer to `submissions/lesson_075_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Customizing module attribute access](https://docs.python.org/3.12/reference/datamodel.html#customizing-module-attribute-access) in the Python data model. Find what a module `__getattr__` must raise, and the sentence that says when it is called. Pairs with Sections 1, 2 and 4.

**Coming up:** HW-028, the shelf label protocol, is due **{date:homework-HW-028}, 11:59 p.m. CT**. The Pack 25 lab, Meridian branch modules, and the Pack 25 quiz are on **{date:lab-Week-25}**. Pack 26 starts on {date:class-L076} with [Lesson 076: check an interface contract](../week_26/class_076.html).

Python 3.12 · Customizing module attribute access | https://docs.python.org/3.12/reference/datamodel.html#customizing-module-attribute-access
