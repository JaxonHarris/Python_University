---
format: deep
prereq: Lesson 043 (closures and factories), Lesson 030 (exceptions that reach the caller) and Lesson 014 (tuples and unpacking).
recall-answer: `ticket` **assigns** to `issued`, so without `nonlocal` Python treats `issued` as a new local name, and `issued += 1` fails with `UnboundLocalError`. `nonlocal` tells Python to rebind the enclosing factory's `issued`, the counter the closure keeps.
recall-check: ["local|assign|rebind|enclos|outer|unbound|kept|closure"]
---
**What you'll be able to do after this lesson**

- Explain what a **decorator** is: a function that takes a function and returns a replacement.
- Read `@trace` above a definition as `lookup = trace(lookup)`, and say when each part runs.
- Forward any arguments with `*args` and `**kwargs`, and return the original result.
- Use `functools.wraps` to keep the original name and docstring.
- Predict which trace lines print when the wrapped function raises.

**Recall · 2 minutes** In Lesson 043, why does `ticket` need the line `nonlocal issued`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: trace a lookup without changing it

Recall Lesson 043's factory: what would happen if `make_ticket` ended with `return ticket()` instead of `return ticket`? Now the desk wants every catalog lookup to log a line when it starts and another when it finds something, without changing how callers use the lookup.

`return ticket()` would call the inner function at once, without an item, and fail: a factory must return the function itself. Today you'll write a function that takes a lookup function and returns a **traced** replacement that callers can't tell apart from the original, apart from the log lines.

## 1 · Read the decoration

A function **decorator** receives a function and returns a replacement. Writing `@trace` directly above `def lookup` acts like defining `lookup` and then assigning `lookup = trace(lookup)`. The decoration happens **once**, when Python runs the definition. The replacement, called `wrapper` here, runs **later**, once per call, and its closure keeps a reference to the original function as `fn`.

The lookup uses two more new pieces of syntax. A string in triple quotes on a function's first line is its **docstring**, a description that tools can read as `__doc__`. A bare `*` in the parameter list makes every parameter after it **keyword-only**, so `branch` must be passed as `branch="Hill"`.

**Predict.**

```quiz
`@trace` sits above `def lookup`. When does `trace` itself run?
* Once, when Python runs the definition
- Every time `lookup` is called
- Never; `@trace` is only a label
```

```quiz
With `def lookup(code, *, branch):`, how must `branch` be passed?
* By keyword, as `branch="Hill"`
- By position, as the second argument
- Either way
```

## 2 · Follow the arguments

Write down what `args` and `kwargs` contain for the first call. Then predict which lines print on the failing path.

```python
from functools import wraps
def trace(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        print("start", fn.__name__)
        value = fn(*args, **kwargs)
        print("found")
        return value
    return wrapper
@trace
def lookup(code, *, branch):
    """Locate one title."""
    if not code:
        raise ValueError("missing code")
    return (branch, code)
print(lookup("M7", branch="Hill"))
try:
    lookup("", branch="Hill")
except ValueError as error:
    print(error)
print(lookup.__name__, lookup.__doc__)
```

In a definition, `*args` collects the positional arguments into a **tuple**, and `**kwargs` collects the keyword arguments into a **dictionary**. For the first call, `args` is `('M7',)` and `kwargs` is `{'branch': 'Hill'}`. At the call site, `fn(*args, **kwargs)` **expands** them again, so the original function receives exactly what the caller sent, and it still checks its keyword-only parameter.

The first result reaches `print` unchanged, because `wrapper` returns `value`. The second call raises inside `fn`, so it leaves the wrapper before `found` can print, and the caller's handler prints `missing code`. The last line shows the original name and docstring, thanks to `@wraps(fn)`.

**Predict.**

```quiz
For `lookup("A1", branch="Bay")`, what is `kwargs` inside `wrapper`?
* `{'branch': 'Bay'}`
- `('A1',)`
- `['branch', 'Bay']`
```

```quiz
On the failing call, which trace lines print?
* Only `start lookup`
- `start lookup`, then `found`
- Neither of them
```

## 3 · Check the label

Remove `@wraps(fn)` from a scratch copy and compare the final line: it becomes `wrapper None`, the inner function's own name and its missing docstring. Restore it, and inspect `lookup.__wrapped__.__name__`. `wraps` copies selected details, such as the name and docstring, and keeps a reference to the original function.

Forwarding the arguments and returning the value remain **your** job. Remove just `return value` and predict what the caller receives: `None`, because a function that ends without `return` returns `None`, as you saw in Lesson 012.

**Predict.**

```quiz
Without `@wraps(fn)`, what does `print(lookup.__name__)` show?
* `wrapper`
- `lookup`
- `trace`
```

```quiz
With `return value` removed from `wrapper`, what does `print(lookup("M7", branch="Hill"))` show last?
* `None`
- `('Hill', 'M7')`
- `found`
```

## 4 · Worked example: what the wrapper receives

One decorator, `show`, wraps two functions and prints exactly what each call hands over. In `shelf_label`, `prefix="Shelf"` gives the parameter a **default**, used when the caller leaves it out. Predict all eight lines, then press **Show example output**.

```runbox
# Worked example: see exactly what the wrapper receives
from functools import wraps

def show(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        print(fn.__name__, "got", args, kwargs)
        return fn(*args, **kwargs)
    return wrapper

@show
def lookup(code, *, branch):
    return (branch, code)

@show
def shelf_label(code, prefix="Shelf"):
    return prefix + " " + code

print(lookup("M7", branch="Hill"))
print(shelf_label("A1"))
print(shelf_label("A1", prefix="Bin"))
print(shelf_label("B2", "Case"))
```

```output
lookup got ('M7',) {'branch': 'Hill'}
('Hill', 'M7')
shelf_label got ('A1',) {}
Shelf A1
shelf_label got ('A1',) {'prefix': 'Bin'}
Bin A1
shelf_label got ('B2', 'Case') {}
Case B2
```

The wrapper sees exactly what each **caller** wrote, not what the function ends up using. The default `prefix` never appears in `kwargs`, because no caller passed it; the original function fills it in. `"Case"` arrives in `args` because it was passed by position. Either way, `fn(*args, **kwargs)` hands everything on unchanged.

Now add `print(lookup("M7", "Hill"))` at the end, and predict both what prints and what happens next.

## 5 · Decorators on one card

**Predict.**

```quiz
A decorated function raises an exception that the wrapper doesn't catch. Where can it be handled?
* In the caller: it propagates out through the wrapper
- Inside the decorator, automatically
- Nowhere; decorated functions can't raise
```

| Piece | Code | Meaning |
|---|---|---|
| decorator | `def trace(fn): ... return wrapper` | takes a function and returns a replacement |
| decoration | `@trace` above `def lookup` | same as `lookup = trace(lookup)`, once, at definition |
| collect | `def wrapper(*args, **kwargs):` | positional arguments in a tuple, keywords in a dictionary |
| expand | `fn(*args, **kwargs)` | hands every argument on unchanged |
| keep the result | `return value` | the caller gets what the original returned |
| keep the label | `@wraps(fn)` | copies the name and docstring, and sets `__wrapped__` |

The rule for the day: **a decorator must forward every argument, return the original's result, and keep its label with `@wraps`.**

**Independent practice** Create a decorator that appends the function's name to a scratch list before each attempt. Apply it to a function with a default keyword and an explicit failure case. Check one default call, one override and one error. Verify the list's length, both results, the exception that reaches the caller, and the name that help tools see.

## 6 · Exit ticket

In two or three sentences: **Why does `fn(args, kwargs)` change the lookup call? Identify the two `return` statements in `trace`, and explain when each one runs.** Save your answer to `submissions/lesson_044_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`functools.wraps`](https://docs.python.org/3/library/functools.html#functools.wraps), then **Unpacking Argument Lists** in the Python tutorial at [docs.python.org/3/tutorial/controlflow.html](https://docs.python.org/3/tutorial/controlflow.html#unpacking-argument-lists). Pairs with Sections 2 and 3.

**Coming up:** HW-018 is due **{date:homework-HW-018}, 11:59 p.m. CT**. On {date:class-L045}, finish the pack with [Lesson 045: decorator factories and stacking](class_045.html).

Python Standard Library · functools.wraps | https://docs.python.org/3/library/functools.html#functools.wraps
