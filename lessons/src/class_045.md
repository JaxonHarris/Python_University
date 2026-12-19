---
format: deep
prereq: Lesson 044 (decorators, `*args` and `**kwargs`), Lesson 043 (closures and f-strings) and Lesson 030 (raising and handling exceptions).
recall-answer: `return wrapper`, at the end of `trace`, runs **once**, at decoration, and hands Python the replacement function. `return value`, inside `wrapper`, runs on **every call** and hands the caller the original function's result.
recall-check: ["wrapper", "value|result"]
---
**What you'll be able to do after this lesson**

- Write a **decorator factory**: a function that takes settings and returns a decorator.
- Read `@frame("desk")` as an expression that produces a decorator.
- Predict the order of **make**, **apply** and **enter** events when decorators are stacked.
- Explain which stacked layer is outermost, and what that means for the result.
- Choose the stacking order that produces the result you want.

**Recall · 2 minutes** In Lesson 044's `trace`, which `return` sends a function back to Python, and which sends a lookup result to the caller?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: two frames for one title

A display card for the title `map` should show it in capitals, inside a `book(...)` frame, inside a `desk(...)` frame: `desk(book(MAP))`. Each frame is the same decorator with a different mark. How can one decorator take a setting?

With one more layer: a function that takes the setting and **returns** a decorator. Today you'll configure two wrappers for a library display and predict the exact order of events.

## 1 · Add configuration

A **decorator factory** accepts settings and returns a decorator. That decorator receives a function and returns a wrapper, and the wrapper accepts the eventual call. Three layers, three jobs:

- `frame(mark)` runs first, and keeps `mark` in its closure.
- `decorate(fn)` runs once for each function it decorates.
- `wrapper(*args, **kwargs)` runs on every call.

So read `@frame("desk")` as an **expression**: Python calls `frame("desk")`, and the decorator it returns is what gets applied. `mark` stays available to both nested functions. Moving the factory call inside the wrapper would rebuild the configuration on every call.

**Predict.**

```quiz
What does `frame("desk")` return?
* A decorator: the function `decorate`
- A wrapped title
- The string `"desk"`
```

```quiz
A function with a single `@frame("desk")` line is called three times. How many times does `apply desk` print?
* Once, when the function is decorated
- Three times, once per call
- Never
```

## 2 · Predict the trace

Draw three columns headed make, apply and enter. Start with the expressions as written, then trace the layers around the original `title` function.

```python
from functools import wraps
def frame(mark):
    print("make", mark)
    def decorate(fn):
        print("apply", mark)
        @wraps(fn)
        def wrapper(*args, **kwargs):
            print("enter", mark)
            text = fn(*args, **kwargs)
            return f"{mark}({text})"
        return wrapper
    return decorate
@frame("desk")
@frame("book")
def title(name):
    return name.upper()
print("ready")
print(title(name="map"))
```

Python **evaluates** the decorator expressions from the top down, so `make desk` prints before `make book`. Then it **applies** them from the bottom up: the book decorator wraps `title` first, and the desk decorator wraps that result. Only then does `ready` print.

At the call, the caller enters the **outermost** wrapper first: `enter desk`, then `enter book`. The original returns `MAP`, the book wrapper adds its frame, and the desk wrapper finishes the job: `desk(book(MAP))`.

**Predict.**

```quiz
If `print(title(name="atlas"))` ran next, which lines would it print?
* `enter desk`, `enter book`, then `desk(book(ATLAS))`
- Every line again, starting from `make desk`
- Only `desk(book(ATLAS))`
```

```quiz
Which line prints first: `apply book` or `ready`?
* `apply book`: decoration finishes before the program goes on
- `ready`
- They print on the same line
```

## 3 · Move one layer

Swap the two decorator lines, and write the revised make and apply columns before you run it again. Now `make book` comes first, `apply desk` runs before `apply book`, and the result is `book(desk(MAP))`. Add a second call below `ready`: only the enter lines and the result repeat.

An inner wrapper runs only when the outer layer **calls** it. If the outer wrapper returned a fixed string before calling `fn`, the inner frame, and the original function, would never run at all.

**Predict.**

```quiz
With the two decorator lines swapped, what are the first four lines?
* `make book`, `make desk`, `apply desk`, `apply book`
- `make desk`, `make book`, `apply book`, `apply desk`
- `make book`, `apply book`, `make desk`, `apply desk`
```

```quiz
With the lines swapped, what does `print(title(name="map"))` show last?
* `book(desk(MAP))`
- `desk(book(MAP))`
- `book(MAP)`
```

## 4 · Worked example: a check layer and a frame layer

`limit(width)` is a second decorator factory: its wrapper rejects a result longer than `width` characters. Two cards stack the same two layers in opposite orders. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: the same two layers, stacked in both orders
from functools import wraps

def frame(mark):
    def decorate(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            return f"{mark}({fn(*args, **kwargs)})"
        return wrapper
    return decorate

def limit(width):
    def decorate(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            text = fn(*args, **kwargs)
            if len(text) > width:
                raise ValueError(f"over {width} characters")
            return text
        return wrapper
    return decorate

@limit(10)
@frame("desk")
def checked_after(name):
    return name.upper()

@frame("desk")
@limit(10)
def checked_before(name):
    return name.upper()

for card in [checked_after, checked_before]:
    for name in ["map", "atlas"]:
        try:
            print(card.__name__, card(name))
        except ValueError as error:
            print(card.__name__, error)
```

```output
checked_after desk(MAP)
checked_after over 10 characters
checked_before desk(MAP)
checked_before desk(ATLAS)
```

Both cards use the same two layers. In `checked_after`, the limit is the outer layer, so it measures the **framed** text: `desk(ATLAS)` has 11 characters and is rejected. In `checked_before`, the limit sits inside the frame and measures only `ATLAS`. Neither order is wrong in itself; the order decides which rule you've written. `card.__name__` still shows the original names, thanks to `@wraps`.

Now change both lines to `@limit(4)`, and predict all four lines before you run it.

## 5 · Decorator factories on one card

**Predict.**

```quiz
In the Section 2 stack, whose result reaches the caller?
* The desk wrapper's, because it's the outermost layer
- The book wrapper's
- The original `title`'s
```

| Layer | Code | When it runs |
|---|---|---|
| factory | `frame("desk")` | once per decorator line, from the top down |
| decorator | `decorate(fn)` | once per decorated function, from the bottom up |
| wrapper | `wrapper(*args, **kwargs)` | on every call, outermost first |
| stacked lines | `@frame("desk")` above `@frame("book")` | the line nearest `def` is the innermost layer |

The rule for the day: **factories run top to bottom, decorators apply bottom to top, and every call enters from the outside in.**

**Independent practice** Write a decorator that strips whitespace from a returned string. Combine it with one frame around a function that returns `" Map "`, and use `repr` to inspect both orders: in one, the spaces are protected inside the parentheses; in the other, the text is stripped before framing. Write one exact assertion per order, and pick the order that keeps the card compact.

## 6 · Exit ticket

In two or three sentences: **Give the nested-call equivalent of the Section 2 stack, using two already configured decorators. If `title` raises, which enter lines have printed, and which frames return a string? Explain your prediction.** Save your answer to `submissions/lesson_045_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **Function definitions** in the Python language reference at [docs.python.org/3/reference/compound_stmts.html](https://docs.python.org/3/reference/compound_stmts.html#function-definitions). Find the paragraph on decorators and its example of several decorators applied in nested fashion. Pairs with Sections 1 and 2.

**Coming up:** HW-018 is due **{date:homework-HW-018}, 11:59 p.m. CT**. The Pack 15 lab, Meridian display labels built with closures and stacked decorators, and the Pack 15 quiz are on **{date:lab-Week-15}**. Pack 16 starts on {date:class-L046} with [Lesson 046: building classes with type](../week_16/class_046.html).

Python Language Reference · Function definitions | https://docs.python.org/3/reference/compound_stmts.html#function-definitions
