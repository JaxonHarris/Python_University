---
format: deep
prereq: Lesson 038 (custom exception subclasses), Lesson 028 (`super()` with one base class) and Lesson 037 (`.strip()` and `repr`).
recall-answer: Python runs only the **first** matching clause, and a `ShelfRangeError` is also a `ValueError`. With the general clause first, it would catch the range errors too, and the specific handler would never run.
recall-check: ["first|order|also a|subclass|catch|never|before"]
---
**What you'll be able to do after this lesson**

- Draw an inheritance **diamond** and read a class's **method resolution order**, its MRO.
- Predict which `label` method runs next when `super()` is called on a shared instance.
- Explain why `super()` means "the next class in this object's MRO", not "my parent".
- Predict how swapping the order of base classes changes a result.
- Use `isinstance` and `type(...) is` to ask two different questions about an object.

**Recall · 2 minutes** In Lesson 038, why must `except ShelfRangeError` come before `except ValueError`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: two label rules, one desk

Recall Lesson 028: in a single-inheritance example, what did `super().label()` do? Now Meridian Library has two label rules. **Stamp** adds a `#` prefix, and **Trim** removes stray spaces. One desk needs both. For the label `" A "`, does it matter which rule goes first?

In Lesson 028, `super().label()` ran the base class's version on the same object. Here the order matters: trim first and you get `#A`; stamp first, and the `#` shields the leading space, giving `# A`. Today you'll predict which implementation runs next when two classes share one base, and explain how changing their order changes a label.

## 1 · Draw a diamond

Draw `Ticket` at the top. Beneath it, draw `Stamp` and `Trim`, both derived from `Ticket`. At the bottom, draw `Desk`, which inherits from **both**: `class Desk(Trim, Stamp):`. That's **multiple inheritance**, and the drawing is called a diamond.

Python computes a **method resolution order**, or **MRO**, for `Desk`: one ordered list of classes that lookup follows. Each class appears in it once, and a class always comes before its own bases. Don't guess it from the picture: inspect it with `Desk.__mro__`.

**Predict.**

```quiz
In `class Desk(Trim, Stamp):`, how many base classes does `Desk` name?
* Two
- One: `Trim`
- Three, counting `Ticket`
? `Trim`, then `Stamp`.
```

```quiz
How many times does `Ticket` appear in `Desk`'s MRO?
- Twice, once through each base
* Once, near the end
- Not at all
```

## 2 · Follow the same instance

```python
class Ticket:
    def label(self, text):
        return text
class Stamp(Ticket):
    def label(self, text):
        return super().label("#" + text)
class Trim(Ticket):
    def label(self, text):
        return super().label(text.strip())
class Desk(Trim, Stamp):
    pass
desk = Desk()
print([cls.__name__ for cls in Desk.__mro__])
print(repr(desk.label(" A ")))
print(isinstance(desk, Ticket), type(desk) is Ticket)
```

The order is `Desk`, `Trim`, `Stamp`, `Ticket`, `object`. `Desk` inherits `label` from `Trim`, the first class in its MRO that defines one. Inside `Trim.label`, `super()` continues at the **next class in this desk's MRO**, which is `Stamp`, not `Ticket`. So the spaces disappear first and then the prefix goes on, giving `'#A'`. `Stamp`'s own `super()` then reaches `Ticket`, which returns the text.

The last line prints `True`, then `False`. `isinstance(desk, Ticket)` asks whether the desk **qualifies** as a ticket, through any base. `type(desk) is Ticket` asks whether its **exact** class is `Ticket`, and it's `Desk`.

**Predict.**

```quiz
What does `desk.label("B ")` return?
- `'#B '`
- `'B'`
* `'#B'`
```

```quiz
What does `isinstance(desk, Stamp)` give?
* `True`
- `False`
- `TypeError`
```

## 3 · Reverse the bases

Change the declaration to `class Desk(Stamp, Trim):` and trace the text passed into each method. Now `Stamp` runs first and passes `"# A "` onward. `Trim` strips only the outer spaces, so the prefix shields the leading space and the result is `'# A'`. `Ticket` still occurs once in the MRO.

Each step calls `super().label(...)` **once** and passes its result along. If the first step called `Ticket.label` directly instead of using `super()`, it would skip a transformation.

**Predict.**

```quiz
With `class Desk(Stamp, Trim):`, what is the MRO?
- `Desk`, `Trim`, `Stamp`, `Ticket`, `object`
* `Desk`, `Stamp`, `Trim`, `Ticket`, `object`
- `Desk`, `Stamp`, `Ticket`, `Trim`, `object`
```

```quiz
With `class Desk(Stamp, Trim):`, what does `desk.label(" B")` return?
- `'#B'`
- `' B'`
* `'# B'`
```

## 4 · Worked example: follow the text through the MRO

Each `label` method now prints the text it receives. Two desk classes use the two orders, and a plain `Trim` runs last. Predict all eleven lines, then press **Show example output**.

```runbox
# Worked example: follow the text through each object's MRO
class Ticket:
    def label(self, text):
        print("  Ticket gets", repr(text))
        return text

class Stamp(Ticket):
    def label(self, text):
        print("  Stamp gets", repr(text))
        return super().label("#" + text)

class Trim(Ticket):
    def label(self, text):
        print("  Trim gets", repr(text))
        return super().label(text.strip())

class TrimFirst(Trim, Stamp):
    pass

class StampFirst(Stamp, Trim):
    pass

for desk in [TrimFirst(), StampFirst(), Trim()]:
    print(type(desk).__name__)
    result = desk.label(" A ")
    print("  result", repr(result))
```

```output
TrimFirst
  Trim gets ' A '
  Stamp gets 'A'
  Ticket gets '#A'
  result '#A'
StampFirst
  Stamp gets ' A '
  Trim gets '# A '
  Ticket gets '# A'
  result '# A'
Trim
  Trim gets ' A '
  Ticket gets 'A'
  result 'A'
```

Each object follows its own MRO. On `TrimFirst` the text is stripped before the prefix goes on; on `StampFirst` the prefix goes on first and shields the leading space. On a plain `Trim`, the very same `super().label(...)` line goes straight to `Ticket`, because that object's MRO has no `Stamp` in it. So `super()` means **the next class in this object's MRO**, not **my parent**.

Now remove the `super()` call from `Stamp.label`, so that it returns `"#" + text` directly. Predict which lines disappear from each block before you run it.

## 5 · Method lookup on one card

**Predict.**

```quiz
Which question does `isinstance(desk, Trim)` answer?
* Does `desk` qualify as a `Trim`, through any base class?
- Is `desk`'s exact class `Trim`?
- Does `Trim` define `label`?
```

| Idea | Code | Meaning |
|---|---|---|
| multiple bases | `class Desk(Trim, Stamp):` | `Desk` inherits from both, in that order |
| method resolution order | `Desk.__mro__` | the one ordered list that lookup follows |
| cooperative call | `super().label(text.strip())` | continue at the next class in this object's MRO |
| qualifies as | `isinstance(desk, Ticket)` | `True` through any base class |
| exact class | `type(desk) is Ticket` | `True` only for a plain `Ticket` |

The rule for the day: **inspect the MRO instead of guessing, call `super()` exactly once in every step, and remember that `super()` follows the object's MRO.**

**Independent practice** Define an `Upper` subclass of `Ticket` whose `label` passes uppercased text onward with `super()`. Build a new desk with `Trim`, `Upper` and `Stamp` as its bases, in that order. Predict the MRO, then inspect it, and try a lowercase label with spaces. Keep each method's parameters compatible, and call the next step once; `Ticket` supplies the final result.

## 6 · Exit ticket

In two or three sentences: **Explain why the same call inside `Trim` can reach `Ticket` on a plain `Trim` instance, but `Stamp` on the original `Desk`. Which observation would reveal a missing cooperative call?** Save your answer to `submissions/lesson_039_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **Multiple Inheritance** in the Python tutorial at [docs.python.org/3/tutorial/classes.html](https://docs.python.org/3/tutorial/classes.html#multiple-inheritance), then the entry for [`super`](https://docs.python.org/3/library/functions.html#super) in the built-in functions reference. Pairs with Sections 1 and 2.

**Coming up:** HW-016 is due **{date:homework-HW-016}, 11:59 p.m. CT**. The Pack 13 lab, a label printer audit that combines byte budgets, custom exceptions and cooperating classes, and the Pack 13 quiz are on **{date:lab-Week-13}**. Pack 14 starts on {date:class-L040} with [Lesson 040: abstract base classes](../week_14/class_040.html).

Python Tutorial · Multiple Inheritance | https://docs.python.org/3/tutorial/classes.html#multiple-inheritance
