---
format: deep
prereq: Lesson 078 (a class registry built with `__init_subclass__`), plus earlier work with iterators, generator functions with `yield`, and `try`/`except`/`finally`.
recall-answer: The dictionary changes when the **class statement** for `Badge` runs: the hook stores `formats["badge"] = Badge` at definition time, before any request. Two calls to `make("badge")` build **two separate instances**, so `a is b` is **False**; the registry stores the class, not a shared object.
recall-check: ["defin|class statement|class is created|creat|header|hook|when .*badge", "false|two|separate|different|not the same|new"]
---
**What you'll be able to do after this lesson**

- Read `count = yield total` in two halves: what goes out, and what comes back in.
- Prime a fresh generator with `next` or `send(None)`, and explain the `TypeError` you get otherwise.
- Use `send`, `throw` and `close`, and predict what each call returns.
- Trace `yield from`: which generator receives a sent value or a thrown exception, and where the subgenerator's `return` value ends up.
- Explain why cleanup in `finally` must not `yield`.

**Recall · 2 minutes** In Lesson 078, at what moment did the `formats` dictionary gain the `"badge"` entry? After `a = make("badge")` and `b = make("badge")`, what did `a is b` print, and why?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a counter that waits

Meridian Library counts incoming returns at the desk. A branch wants three things from one counter: the **current total** after each delivery, a way to **reset** it to zero, and a way to **close** it early at the end of a shift.

A generator already knows how to pause at `yield` and resume later, keeping its local variables. Until now, values only came **out** of a generator. Today you'll also send values **in**, inject an exception at the pause, and pass a whole conversation through a second generator with `yield from`.

## 1 · Read both sides of yield

Calling a generator function runs **none** of its body. It creates a generator object, an iterator, and the body starts only when you advance it. A `yield` used as an expression has two sides. Take `amount = yield total`:

- First, `total` travels **out** to the caller, as the result of `next(g)` or `g.send(...)`.
- Then the generator **pauses**. `amount` is not assigned yet.
- When the caller resumes it with `g.send(value)`, that `value` becomes the result of the `yield` expression, and only now is `amount` assigned. Resuming with `next(g)` is the same as `g.send(None)`.

That gives the start-up rule: a brand-new generator is not paused at any `yield`, so there's nowhere to put a sent value. `g.send(3)` on a fresh generator raises `TypeError: can't send non-None value to a just-started generator`. **Prime** it first with `next(g)` or `g.send(None)`, which runs the body to the first `yield`.

Two more methods act on a paused generator:

- `g.throw(exc)` raises `exc` **at the paused `yield`**. If a handler there catches it and the generator reaches another `yield`, `throw` returns that newly yielded value. If nothing catches it, the exception comes back out of the `throw` call.
- `g.close()` raises `GeneratorExit` at the pause. `finally` blocks run, and the generator ends.

**Predict.**

```quiz
`g` was just created from a generator function that starts with `value = yield 0`. What does `g.send(4)` do?
- Runs to the first `yield`, stores 4 in `value`, and returns 0
- Returns 4
* Raises `TypeError`: no `yield` is paused yet to receive the 4
```

```quiz
A primed generator is paused at `amount = yield total`, with `total` equal to 5. The caller runs `g.send(2)`. What is assigned to `amount`, and when?
- 5, as soon as `yield total` ran
* 2, when `send` resumes the generator
- `None`, because `send` only works with `next`
```

## 2 · Trace a delegated counter

The outer generator, `desk`, delegates to `counter` with `yield from`. The contract: an integer adds to the total, `ValueError` resets it, and `None` finishes the count. Predict all six printed lines, including where `counter closed` appears.

```python
def counter():
    total = 0
    try:
        while True:
            try:
                amount = yield total
            except ValueError:
                total = 0
                continue
            if amount is None:
                return total
            total += amount
    finally:
        print("counter closed")
def desk():
    final = yield from counter()
    yield ("final", final)
g = desk()
print(next(g))
print(g.send(3))
print(g.throw(ValueError("reset")))
print(g.send(2))
print(g.send(None))
g.close()
```

Line by line:

- `next(g)` starts `desk`, which immediately enters `counter`. The first pause reports `0`.
- `send(3)` passes **through** `desk` straight into `counter`, so the delivery raises the total to `3`, and the next `yield` reports it.
- `throw(ValueError("reset"))` is also forwarded to `counter`, the generator that is actually paused. Its inner handler sets the total to zero, `continue` loops back, and the next `yield` reports `0`. That `0` is what `throw` returns.
- `send(2)` brings the total to `2`.
- `send(None)` makes `counter` execute `return total`. Its `finally` runs first, printing `counter closed`. The return value, `2`, becomes the value of the whole `yield from` expression, so `final` is `2`, and `desk` yields `("final", 2)`.
- `g.close()` ends `desk`, paused at its last `yield`. `desk` has no `finally`, so nothing prints.

Notice that `desk` never touches the integers. While delegation is active, `yield from` forwards every `send`, `throw` and `close` to the subgenerator, and passes every value the subgenerator yields back to the caller.

**Predict.**

```quiz
What does `g.throw(ValueError("reset"))` return in the trace above?
- The `ValueError` object
- `3`, the total before the reset
* `0`, the value `counter` yields after handling the exception
```

```quiz
When `counter` executes `return total`, where does the `2` go?
* It becomes the value of `yield from counter()`, so `final` is `2`
- The caller's `send(None)` returns `2` directly
- It's lost: a generator's return value is always ignored
```

## 3 · Follow a different ending

A subgenerator's `return` value is separate from the ordinary values it yields. A plain `for` loop over `counter()` would never see it; only `yield from` (or catching `StopIteration` and reading its `value`) collects it. After `desk` yields its final pair, one more `next(g)` would exhaust `desk` and raise `StopIteration`.

Now trace a fresh run that stops early: `g = desk()`, `next(g)`, `g.send(3)`, then `g.close()`. Delegation is still active, so closing the outer generator **closes the inner one too**: `GeneratorExit` is raised inside `counter` at its pause, its `finally` prints `counter closed`, and both generators end. The `("final", ...)` pair never appears, because `desk` never resumes past its `yield from`.

Cleanup code must accept that ending. If a generator **yields** while it's being closed, for example inside a `finally` that runs because of `GeneratorExit`, Python raises `RuntimeError: generator ignored GeneratorExit`. Release resources in `finally`, and let the generator finish.

**Predict.**

```quiz
A fresh `desk` is primed, sent `3`, then closed. Which of these appears?
- `('final', 3)` and then `counter closed`
* `counter closed` only
- Nothing: `close` skips `finally` blocks
```

```quiz
A generator's `finally` block contains `yield "bye"`. What happens when the paused generator is closed?
- `close()` returns `"bye"`
- The `yield` is skipped and the generator closes quietly
* `close()` raises `RuntimeError`, because the generator ignored `GeneratorExit`
```

## 4 · Worked example: one shift, two counts

This `shift` generator delegates to `counter` **twice**: once for the morning, once for the evening. Each counter labels its totals and returns its final count. Predict all nine lines, especially where the two `close` lines appear, then press **Show example output**.

```runbox
# Worked example: one shift, two delegated counts
def counter(label):
    total = 0
    try:
        while True:
            amount = yield f"{label} {total}"
            if amount is None:
                return total
            total += amount
    finally:
        print("close", label)

def shift():
    morning = yield from counter("am")
    evening = yield from counter("pm")
    yield ("day", morning, evening, morning + evening)

g = shift()
print("start", next(g))
for amount in [3, 4, None, 5, None]:
    print("send", amount, "->", g.send(amount))
g.close()
print("done", g.gi_frame is None)
```

```output
start am 0
send 3 -> am 3
send 4 -> am 7
close am
send None -> pm 0
send 5 -> pm 5
close pm
send None -> ('day', 7, 5, 12)
done True
```

The first `None` finishes the morning counter: its `finally` prints `close am` **during** the `send` call, before `print` can show the result. `shift` stores `7` in `morning` and immediately enters the second `yield from`, so that same `send` returns the evening counter's first value, `pm 0`. The second `None` returns `5`, and `shift` yields the day's summary. After `close`, the generator has no frame left: `gi_frame` is `None`.

Now change the list to `[3, None, None]` and predict every line before you run it.

## 5 · Generator methods on one card

**Predict.**

```quiz
In the desk contract, why does `next(g)` on a primed generator finish the count?
- `next` always closes a generator
* `next(g)` is the same as `g.send(None)`, and `None` is this contract's finish signal
- `next` skips the `yield` and runs `return`
```

| Call | What it does at the pause | What it returns |
|---|---|---|
| `next(g)` / `g.send(None)` | resumes; the `yield` expression gives `None` | the next yielded value |
| `g.send(value)` | resumes; the `yield` expression gives `value` | the next yielded value |
| `g.throw(exc)` | raises `exc` at the `yield` | the next yielded value, if handled |
| `g.close()` | raises `GeneratorExit`; `finally` runs | `None` |
| `x = yield from sub()` | forwards all of the above to `sub` | `x` gets `sub`'s `return` value |

The rule for the day: **a value leaves at `yield` before a sent value comes back in, so prime first. While `yield from` is active, every `send`, `throw` and `close` goes to the subgenerator, and its `return` value goes to the delegator.**

**Independent practice** Create a fresh `desk`, prime it, and throw a fictional `LookupError("shelf")` instead of `ValueError`. Catch it at the caller and record the order of the cleanup message and your handler's message; then try `next(g)` once more and record what happens. Repeat with a normal finish. Finally, compare this incremental counter with keeping every delivery in a list: give one reason to choose each, thinking about replaying earlier records and the memory needed during a long shift.

## 6 · Exit ticket

In two or three sentences: **Draw the path of one sent integer through `desk` and `counter`. Distinguish the next yielded total from the value returned by the subgenerator when it completes.** Save your answer to `submissions/lesson_079_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Generator-iterator methods](https://docs.python.org/3.12/reference/expressions.html#generator.send) in the Python language reference. Read `send`, `throw` and `close`, and the note on sending a non-`None` value to a just-started generator. Pairs with Sections 1 and 3.

**Coming up:** HW-030, a batch checkpoint generator, is due **{date:homework-HW-030}, 11:59 p.m. CT**; its `batch` generator uses today's `send`, `return` and `finally`. On {date:class-L080}, continue with [Lesson 080: group consecutive deliveries](class_080.html).

Python 3.12 · Generator methods | https://docs.python.org/3.12/reference/expressions.html#generator.send
