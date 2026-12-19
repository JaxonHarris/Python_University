---
format: deep
prereq: Lesson 043 (closures and `nonlocal`), Lesson 031 (importing a module) and Lesson 073 (slots and conversion hooks).
recall-answer: `bytes(book)` returns **`b'BK-009'`**, because `__bytes__` formats the current number with the same `label` rule each time. A slotted `Book` has **no** instance dictionary: `hasattr(book, "__dict__")` is `False`, yet the `number` slot can still be reassigned.
recall-check: ["BK-009|009", "no|not|false|without|none"]
---
**What you'll be able to do after this lesson**

- Locate the binding a bare name uses, through the local, enclosing, global and built-in scopes.
- Explain why an assignment anywhere in a function makes the name local in the whole function.
- Predict `UnboundLocalError`, and repair it with `nonlocal` or `global`.
- Build independent counters with a closure and `nonlocal`.
- Weigh a deferred `import` inside a function, and avoid name collisions between imports.

**Recall · 2 minutes** In Lesson 073, after `book.number = 9`, what does `bytes(book)` return? Does the slotted `Book` have an instance dictionary?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: which zone wins?

Meridian's code has a module default, an enclosing branch setting and a temporary desk override, and all three use the name `zone`. A bug report says that a receipt printed the wrong zone. Before you change anything, you need to know which of the three bindings each function actually reads.

Recall that each call to a function gets its own **frame**, with its own local variables. Today you'll locate the binding used by a function, explain why reading a name can fail even when another binding exists, and see why a deferred import can fail long after the program starts.

## 1 · Locate a name

A **namespace** associates names with objects. In an ordinary nested function, a bare name is looked up in four places, in this order:

- **L**ocal: names bound in the current function call.
- **E**nclosing: names bound in the functions this function is written inside.
- **G**lobal: names bound at the top level of the module.
- **B**uilt-in: names such as `print` and `len`.

The initials spell **LEGB**. The search follows where the function was **defined**, not where it is called from: a local named `zone` in some unrelated caller never replaces the global `zone` that the callee sees.

Python decides at compile time which names are local. An **assignment** to a name anywhere in a function, such as `zone = "desk"`, makes that name local throughout the whole function, even on the lines before the assignment. Reading such a local before it has a value raises `UnboundLocalError`. Two declarations change the target of an assignment:

- `global zone` makes assignments in the function rebind the **module** binding.
- `nonlocal zone` makes them rebind an **existing** binding in the nearest enclosing function.

**Predict.**

```quiz
A module sets `zone = "main"`. A function `def f(): zone = "desk"` is called once. What is the module's `zone` afterwards?
- `"desk"`: the function changed it
* `"main"`: the assignment created a new local inside `f`
- `UnboundLocalError` is raised during the call
```

```quiz
Which scope is searched right after the local scope of a nested function?
- The global scope of the module
- The scope of whichever function called it
* The scope of the function it was written inside
```

## 2 · Trace three bindings

Predict what each diagnostic reports. The first line in show creates a new local name. It does not replace the enclosing value.

```python
zone = "main"
def make_reader():
    zone = "annex"
    def read():
        return zone
    def show():
        zone = "desk"
        print(locals()["zone"], read(), globals()["zone"])
    show()
    return read
reader = make_reader()
print(reader(), zone)
```

The first line prints `desk annex main`. Inside `show`, the assignment makes `zone` a local, so `locals()["zone"]` is `desk`. Its sibling `read` has no `zone` of its own, so it finds the **enclosing** one from `make_reader`: `annex`. `globals()["zone"]` reads the module binding, `main`.

The second line prints `annex main`. The returned `reader` still reaches `annex` after `make_reader` has returned, because a closure keeps the enclosing binding alive. The module's `zone` was never touched.

Use `locals()` and `globals()` only for small inspections like this one. Printing a whole namespace can expose everything a module has loaded, including private configuration.

**Predict.**

```quiz
Inside `show`, which `zone` does `read()` return?
- `desk`, because `show` called it
* `annex`, the binding where `read` was defined
- `main`, because `read` has no local `zone`
```

## 3 · Explain a delayed failure

On paper, insert `print(zone)` just before the assignment inside `show`. The assignment still makes `zone` local in the **whole** body of `show`, so the new line reads a local that has no value yet, and the call raises `UnboundLocalError: cannot access local variable 'zone' where it is not associated with a value`. The enclosing `annex` can't rescue the read: Python never looks past the local scope for a name it has already classified as local.

Now remove the `print`, add `nonlocal zone` as the first line of `show`, and replace `locals()["zone"]` with a direct `zone`. The assignment now rebinds the **enclosing** variable, so `show` prints `desk desk main`, and the final line prints `desk main`: `read` and the returned `reader` see the change because they share that binding.

The same failure appears with globals. A function that does `total = total + 1` on a module-level `total`, without `global total`, raises `UnboundLocalError` on its first call. Prefer returning a new value, or a closure with `nonlocal`, over many functions rebinding one module global.

**Predict.**

```quiz
With `print(zone)` inserted before `zone = "desk"` in `show`, what happens when `show()` runs?
- It prints `annex`, then assigns `desk`
- It prints `main`, the global value
* It raises `UnboundLocalError`, because `zone` is local throughout `show`
```

```quiz
With `nonlocal zone` added to `show`, what does the final `print(reader(), zone)` show?
* `desk main`
- `annex main`
- `desk desk`
```

## 4 · Worked example: counters and a deferred import

Each counter below keeps its own `count` in the enclosing call that made it. `make_broken` is the same idea without `nonlocal`. Predict all three lines, then press **Show example output**.

```runbox
# Worked example: independent counters, and one that forgot nonlocal
def make_counter(branch):
    count = 0
    def advance():
        nonlocal count
        count += 1
        return f"{branch} {count}"
    return advance

def make_broken():
    count = 0
    def advance():
        count += 1
        return count
    return advance

east = make_counter("East")
west = make_counter("West")
print(east(), east(), west())
print(east.__code__.co_freevars)
try:
    make_broken()()
except UnboundLocalError as error:
    print(type(error).__name__, "-", error)
```

```output
East 1 East 2 West 1
('branch', 'count')
UnboundLocalError - cannot access local variable 'count' where it is not associated with a value
```

Each call to `make_counter` creates a fresh enclosing scope, so `west` starts at 1 no matter how often `east` has run. `co_freevars` lists the enclosing names that `advance` uses. In `make_broken`, `count += 1` is an assignment, so `count` is local to the inner `advance` and the read half of `+=` fails. If both counters shared one module global instead, every branch would advance the same number.

An `import` statement is an assignment too: it binds a name in the current scope. Placed inside a function, it is **deferred** until the function runs. The first import runs the module's top-level code and caches the module in `sys.modules`; later imports reuse the cached module. Predict the three lines below.

```runbox
# Deferred imports: the cost and the failure both wait for the call
import sys

def receipt(total):
    from decimal import Decimal
    return Decimal(total).quantize(Decimal("0.01"))

def barcode(code):
    import meridian_barcodes
    return meridian_barcodes.draw(code)

print("decimal" in sys.modules)
print(receipt("3.5"), "decimal" in sys.modules)
try:
    barcode("BK-007")
except ModuleNotFoundError as error:
    print("failed at call time:", error.name)
```

```output
False
3.50 True
failed at call time: meridian_barcodes
```

`decimal` is loaded only when the first receipt is printed, which can save startup work if the feature is rare. The price shows in `barcode`: defining it succeeded even though the fictional `meridian_barcodes` doesn't exist, and the failure appears only when a customer first needs a barcode. A test that calls each deferred path before release finds that failure first.

Imports can also collide. If two modules each provide `render`, then `from labels import render` followed by `from receipts import render` leaves only the second binding; the same happens with `from labels import *` followed by `from receipts import *`. Import the modules instead, under distinct names, and call them qualified: `import labels as lab`, `import receipts as rec`, then `lab.render(...)` and `rec.render(...)`. Remember too that importing a module **runs its code**, so review where every imported module comes from.

## 5 · Scopes on one card

**Predict.**

```quiz
After `from labels import *` and then `from receipts import *`, and both define `render`, which `render` is bound?
- The one from `labels`, because it was imported first
- Python raises `ImportError` for the duplicate name
* The one from `receipts`: the later import rebinds the name
```

| Code | What it does |
|---|---|
| bare `zone` | looked up local, enclosing, global, then built-in |
| `zone = ...` in a function | makes `zone` local in the whole function |
| read before that assignment | `UnboundLocalError` |
| `nonlocal zone` | assignments rebind the nearest enclosing function's `zone` |
| `global zone` | assignments rebind the module's `zone` |
| `import x` inside a function | binds `x` locally, loads the module on the first call |
| `import labels as lab` | one module, one name, qualified calls such as `lab.render` |

The rule for the day: **where a function is written decides what its bare names mean, and one assignment makes a name local everywhere in that function. Use `nonlocal` or `global` only on purpose, and test every deferred import before release.**

**Independent practice** Write `make_tally(start)` that returns a function `add(n)` which advances an enclosing total with `nonlocal` and returns it. Create two tallies, call them in an interleaved order, and check that they stay independent. Then write one test that calls a function containing a deferred import, so a missing dependency fails in the test run instead of at the desk.

## 6 · Exit ticket

In two or three sentences: **Predict the effect of assigning to a global name inside a function without a `global` declaration. Suggest a test that exercises a rarely used deferred import before release.** Save your answer to `submissions/lesson_074_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Resolution of names](https://docs.python.org/3.12/reference/executionmodel.html#resolution-of-names) in the execution model. Find the sentence that explains why a name bound anywhere in a block is local throughout that block, and the paragraphs on `global` and `nonlocal`. Pairs with Sections 1 and 3.

**Coming up:** HW-028, the shelf label protocol, is due **{date:homework-HW-028}, 11:59 p.m. CT**. On {date:class-L075}, finish the pack with [Lesson 075: design a lazy module interface](class_075.html).

Python 3.12 · Resolution of names | https://docs.python.org/3.12/reference/executionmodel.html#resolution-of-names
