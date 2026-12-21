---
format: deep
prereq: Lesson 027 (class and instance attributes), Lesson 028 (inheritance and `__init__`) and Lesson 045 (decorator factories).
recall-answer: `frame("desk")` returns a **decorator**, the inner `decorate` function, and Python applies that decorator to the function below the `@` line. `make desk` prints **once**, when the `@` line is evaluated at definition time. The three calls print only their `enter` lines and results.
recall-check: ["decorat", "once|one time|only one|1 time"]
---
**What you'll be able to do after this lesson**

- Tell the two forms of `type` apart: one argument reports a class, three arguments create one.
- Build a class from a name, a tuple of bases and a dictionary of attributes.
- Explain how a function written outside any class becomes a bound method.
- Spot the missing comma that turns `(Label,)` into plain `Label`.
- Make one class per branch in a loop, without the loop-variable trap.

**Recall · 2 minutes** In Lesson 045, what does the expression `frame("desk")` produce? If a function decorated with `@frame("desk")` is then called three times, how many times does `make desk` print?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a class for each branch

A printed label says `East M7`. Every label from the East branch shares the branch, `East`, while the code, `M7`, belongs to one item. In Lesson 027 terms, the branch could be a **class attribute** and the code an **instance attribute** set in `__init__`. Sketch that class before you read on.

Meridian Library has a fixed list of approved branch names, and wants one label class per branch without writing a `class` statement for each one. Today you'll build that kind of class from a dictionary, with one call to `type`, and identify exactly when a class appears and when an instance appears.

## 1 · Two forms of type

With **one** argument, `type(value)` reports the object's class: `type("M7")` is `str`. With **three** arguments, `type(name, bases, namespace)` creates a brand-new class:

- `name` is a string, and becomes the class's `__name__`.
- `bases` is a tuple of parent classes: `(Label,)` means one parent, `Label`.
- `namespace` is a dictionary of class attributes. Its values can be data, such as a branch name, or ordinary functions.

A `class` statement does the same job for you: Python collects the body's names into a namespace, then builds the class from the name, the bases and that namespace. Lesson 048 shows where that step can be customized.

A function stored in a class's namespace becomes a method. When you look it up through an instance, Python **binds** that instance to it: it passes the instance in automatically as the first argument, `self`. So a function written outside any class can still become a method.

**Predict.**

```quiz
What does `type("Label", (), {})` return?
- The string `"Label"`
* A new class named `Label`, with `object` as its only base
- An instance of a class named `Label`
```

```quiz
`ticket` was made by calling a class. What does `type(ticket)` return?
- A new copy of that class
- The class's name, as a string
* That class
```

## 2 · Make a branch label

Mark three lines in the code below: the one that makes a class, the one that makes a label and the one that looks up a bound method. Then predict all three printed lines.

```python
class Label:
    def __init__(self, code):
        self.code = code
def render(self):
    return f"{self.branch} {self.code}"
fields = {"branch": "East", "show": render}
EastLabel = type("EastLabel", (Label,), fields)
ticket = EastLabel("M7")
print(type(ticket) is EastLabel, type(EastLabel) is type)
print(ticket.show(), isinstance(ticket, Label))
fields["branch"] = "West"
print(EastLabel.branch)
```

The `type` line makes a class, and nothing else: no label exists yet. `EastLabel("M7")` makes the first label. `EastLabel` has no initializer of its own, so Python finds `Label.__init__` through the bases, and it sets `code` on the new instance. `ticket.show` finds `render` in the class and binds `ticket` as `self`, so `self.branch` comes from the class and `self.code` from the instance.

Both identity checks print `True`: `ticket` is an `EastLabel`, and `EastLabel` is itself an object whose type is `type`. The last line still prints `East` after the dictionary entry changes, because `type` **copied** the namespace into the new class. The copy is shallow: a list stored in `fields` would still be shared by the dictionary and the class.

**Predict.**

```quiz
After `fields["branch"] = "West"`, what would `ticket.show()` return?
* `East M7`
- `West M7`
- An `AttributeError`
? The class kept its own copy of the namespace.
```

```quiz
When `ticket.show()` runs, where does `render` find `self.branch`?
- On the instance, set by `__init__`
* On the class
- In the `fields` dictionary, read again at each call
? `ticket` has no `branch` of its own.
```

## 3 · Diagnose a missing comma

In a scratch copy, replace `(Label,)` with `(Label)`, and predict the failure before you run it. Parentheses on their own only group an expression, so `(Label)` is just the class `Label`. The **comma** is what makes a one-element tuple. `type` checks its second argument and raises `TypeError`, saying that the argument must be a tuple.

Restore the comma, then give `EastLabel` a second instance with its own code. Change one label's code and print both: each call to `__init__` set `code` on its own `self`, so the other label keeps its value.

**Predict.**

```quiz
Without the comma, what is `(Label)`?
- A tuple holding `Label`
- An empty tuple
* The class `Label` itself, inside grouping parentheses
```

```quiz
With `second = EastLabel("K2")` added, what does `ticket.code = "M8"` change?
* Only `ticket`: `second.code` is still `K2`
- Both labels, because they share a class
- Nothing: `code` belongs to the class
```

## 4 · Worked example: classes made in a loop

The approved branches arrive as a list. This loop makes one class per branch, each with two methods: `show` reads `self.branch`, and `late` reads the loop variable `branch` directly. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: classes made in a loop, two ways to write show
class Label:
    def __init__(self, code):
        self.code = code

def render(self):
    return f"{self.branch} {self.code}"

made = []
for branch in ["Hill", "Lake", "Bay"]:
    def late(self):
        return f"{branch} {self.code}"
    fields = {"branch": branch, "show": render, "late": late}
    made.append(type(branch + "Label", (Label,), fields))

for cls in made:
    label = cls("A1")
    print(cls.__name__, label.show(), "|", label.late())
print(made[0] is made[1], issubclass(made[2], Label))
```

```output
HillLabel Hill A1 | Bay A1
LakeLabel Lake A1 | Bay A1
BayLabel Bay A1 | Bay A1
False True
```

Each pass makes a new class, so `made[0] is made[1]` is `False`, and every class still inherits from `Label`. `show` gives the right branch, because each class keeps its own `branch` in its namespace. `late` reads the variable `branch` when it's **called**, not when it's defined, and by then the loop has finished with `branch` set to `Bay`. That's the trap in today's FAQ reading, and reading `self.branch` avoids it.

Now add `"Pier"` to the end of the list, and predict all five lines before you run it.

## 5 · Classes from type on one card

**Predict.**

```quiz
Which call creates a class instead of reporting one?
- `type(ticket)`
* `type("HillLabel", (Label,), {"branch": "Hill"})`
- `type(EastLabel)`
```

| Code | What it gives you |
|---|---|
| `type(value)` | the class of `value` |
| `type(name, bases, namespace)` | a new class, built from a copy of the namespace |
| `(Label,)` | a one-element tuple; the comma makes the tuple |
| `EastLabel("M7")` | a new instance of `EastLabel` |
| `ticket.show()` | `render`, called with `ticket` as `self` |

The rule for the day: **`type(name, bases, namespace)` is a `class` statement written as a call. Give it a real tuple of bases, and let methods reach shared data through `self`.**

**Independent practice** Write a function that accepts a trusted branch string and returns a new subclass of `Label` with that branch and `show`. Generate Hill and Lake in a loop, then check both results after the loop: because `show` reads `self.branch`, no method depends on the changing loop variable. Explain when a single class that takes the branch as an instance argument would be simpler.

## 6 · Exit ticket

In two or three sentences: **Name one attribute that `EastLabel` inherited and one that it was newly given. Explain why calling `type` with three arguments created no ticket.** Save your answer to `submissions/lesson_046_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`type`](https://docs.python.org/3/library/functions.html#type) in the built-in functions. Read the three-argument form, and what the name, the bases tuple and the dictionary each become. Then read the Python FAQ entry [Why do lambdas defined in a loop with different values all return the same result?](https://docs.python.org/3/faq/programming.html#why-do-lambdas-defined-in-a-loop-with-different-values-all-return-the-same-result) Pairs with Sections 1 and 4.

**Coming up:** HW-019, a branch label factory, is due **{date:homework-HW-019}, 11:59 p.m. CT**; its `make_label` builds on today's practice. On {date:class-L047}, continue with [Lesson 047: cooperative subclass hooks](class_047.html).

Python Built-in Functions · type | https://docs.python.org/3/library/functions.html#type
