---
format: deep
prereq: Lesson 039 (multiple inheritance and method lookup), Lesson 048 (metaclasses and class keywords) and Lesson 076 (interface contracts).
recall-answer: A runtime-checkable protocol's `isinstance` only checks that each required member **exists**, here a method named `label`. It doesn't compare parameters or return types, so `Sign` passes even though `Sign.label` takes no `count`, and `Sign().label(7)` then raises **`TypeError`**.
recall-check: ["exist|name|present|has|only|member|attribute", "typeerror|type error|signature|parameter|argument|count"]
---
**What you'll be able to do after this lesson**

- Build a class's method resolution order (MRO) by hand with the C3 merge.
- Predict the text a chain of cooperative `super()` calls returns.
- Explain why the class `super()` reaches next depends on the instance, not only on where `super()` is written.
- Diagnose a step lost by calling a parent class directly.
- Tell an inconsistent MRO apart from a metaclass conflict.

**Recall · 2 minutes** In Lesson 076, why did `isinstance(Sign(), Labels)` print `True` even though calling `Sign().label(7)` failed? What error did the call raise?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: one receipt, two extensions

One Meridian extension adds a branch prefix, `Bay`. A second marks a receipt as `checked`. Both inherit the same plain receipt, and a third class, `Copy`, wants **both** extensions at once. The receipt that comes out must contain each label exactly once, in a predictable order.

Lesson 039 showed that when an instance doesn't define a name itself, Python searches its class and then the class's bases in a fixed order. Today you'll compute that order for a diamond, trace a chain of `super()` calls through it, and diagnose two quite different reasons a `class` statement can fail.

## 1 · Build one search order

The **method resolution order**, or MRO, is the sequence of classes Python searches for an attribute. `Copy.__mro__`, or `Copy.mro()`, shows it. For ordinary classes Python builds it with an algorithm called **C3**, which keeps three promises:

- A class comes before its bases.
- Direct bases keep the order written in the class header.
- Each base's own MRO keeps its relative order.

A shared ancestor, such as `Receipt` in a diamond, appears **once**, after every class that inherits from it.

To merge by hand, write each base's MRO and the list of direct bases on separate lines. Take the first **head** (the first item of a list) that does not appear in the **tail** (everything after the head) of any list. Remove it from the front of every list where it starts, and repeat. For `class Copy(Branch, Reviewed)`:

| Step | Lists | Take |
|---|---|---|
| 1 | `Branch Receipt object` · `Reviewed Receipt object` · `Branch Reviewed` | `Branch` |
| 2 | `Receipt object` · `Reviewed Receipt object` · `Reviewed` | `Reviewed`: `Receipt` is still in a tail |
| 3 | `Receipt object` · `Receipt object` | `Receipt`, then `object` |

So the MRO is `Copy, Branch, Reviewed, Receipt, object`. If at some step **no** head qualifies while lists remain, the requirements conflict, and Python refuses to create the class.

**Predict.**

```quiz
`A` and `B` both inherit `Root`, and `class C(A, B)`. What is the MRO of `C`?
- `C, A, Root, B, Root, object`
* `C, A, B, Root, object`
- `C, A, Root, B, object`
```

```quiz
In step 2 above, why can't `Receipt` be taken yet?
- `Receipt` has no `render` method
- `object` must always come before `Receipt`
* It still appears after `Reviewed` in `Reviewed`'s own MRO
```

## 2 · Trace a diamond

Predict the class order and the returned text for both calls. Read each plus sign as adding a label before the rest of the chain.

```python
class Receipt:
    def render(self):
        return "receipt"
class Branch(Receipt):
    def render(self):
        return "Bay " + super().render()
class Reviewed(Receipt):
    def render(self):
        return "checked " + super().render()
class Copy(Branch, Reviewed):
    pass
print([cls.__name__ for cls in Copy.mro()])
print(Copy().render())
print(Branch().render())
```

The three lines are `['Copy', 'Branch', 'Reviewed', 'Receipt', 'object']`, then `Bay checked receipt`, then `Bay receipt`.

`Copy` has no `render`, so lookup finds `Branch.render`. Inside it, `super().render()` means: **continue after `Branch` in the MRO of the instance's class**. For a `Copy` instance that next class is `Reviewed`, not `Receipt`, so `checked` is added before `Receipt` finally supplies `receipt`. For a plain `Branch` instance, the MRO is `Branch, Receipt, object`, so the very same line reaches `Receipt` directly.

That's what **cooperative** means: each `render` adds its own part and delegates exactly once, without naming the next class. It only works if every method in the chain has a compatible signature and the last one, `Receipt.render`, supplies the base result instead of calling `super()` again.

**Predict.**

```quiz
Inside `Branch.render`, which class does `super().render()` reach when the instance is a `Copy`?
* `Reviewed`, the class after `Branch` in `Copy`'s MRO
- `Receipt`, the base written in `class Branch(Receipt)`
- `Copy`, because the instance is a `Copy`
```

```quiz
What does `Reviewed().render()` return?
- `checked Bay receipt`
* `checked receipt`
- `Bay checked receipt`
```

## 3 · Diagnose a lost step, and two failed classes

Suppose `Branch.render` returned `"Bay " + Receipt.render(self)` instead of using `super()`. A direct call to a named class jumps straight there and skips everything between, so a `Copy` would lose `checked` and print `Bay receipt`. Python doesn't warn you: the chain is simply shorter.

A `class` statement can also fail before any method runs, for two different reasons.

**An inconsistent order.** Define `Left(Branch, Reviewed)` and `Right(Reviewed, Branch)`. A child of both would need `Branch` before `Reviewed` (from `Left`) and `Reviewed` before `Branch` (from `Right`). No head qualifies, so the class statement raises `TypeError`, even if nothing ever calls `render`.

**A metaclass conflict.** A **metaclass** creates class objects (Lesson 048). Python must pick one metaclass for a new class that is a subclass of **every** base's metaclass. If two bases were made by two unrelated subclasses of `type`, there's no such candidate. Both are subclasses of `type`, but a common ancestor doesn't solve the problem: `type` isn't a subclass of either of them. You'd have to supply a metaclass that inherits from both. With one custom metaclass and one ordinary base, there's no conflict: the custom metaclass is already a subclass of `type`.

Predict the three lines, including which error each failure raises.

```runbox
# Two different reasons a class statement fails
class Receipt:
    pass
class Branch(Receipt):
    pass
class Reviewed(Receipt):
    pass
class Left(Branch, Reviewed):
    pass
class Right(Reviewed, Branch):
    pass
try:
    class Both(Left, Right):
        pass
except TypeError as error:
    print("TypeError:", " ".join(str(error).split()))

class StampMeta(type):
    pass
class AuditMeta(type):
    pass
class Stamped(metaclass=StampMeta):
    pass
class Audited(metaclass=AuditMeta):
    pass
try:
    class Combined(Stamped, Audited):
        pass
except TypeError as error:
    print("TypeError:", error)

class Mixed(Stamped, Receipt):
    pass
class BothMeta(StampMeta, AuditMeta):
    pass
class Combined(Stamped, Audited, metaclass=BothMeta):
    pass
print(type(Mixed).__name__, type(Combined).__name__)
```

```output
TypeError: Cannot create a consistent method resolution order (MRO) for bases Branch, Reviewed
TypeError: metaclass conflict: the metaclass of a derived class must be a (non-strict) subclass of the metaclasses of all its bases
StampMeta BothMeta
```

Both failures are `TypeError`, so read the message: one is about the **order of bases**, the other about **who builds the class**. `Mixed` works because `StampMeta` already satisfies `Receipt`'s metaclass, `type`. `BothMeta` repairs the conflict, but a combined metaclass merges two sets of class-creation rules. When two independent hooks interact like this, consider **composing** two objects instead, for example a receipt that holds an audit helper as an attribute.

**Predict.**

```quiz
`StampMeta` and `AuditMeta` both inherit directly from `type`. Can Python combine `Stamped` and `Audited` on its own?
- Yes: it uses `type`, their common ancestor
- Yes, but only if the bases are written in alphabetical order
* No: no candidate is a subclass of both metaclasses
```

## 4 · Worked example: flip the bases, then skip a step

`Flipped` lists the same two extensions in the opposite order. `Hasty` is a branch extension that calls `Receipt.render` directly. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: flip the bases, then skip a step
class Receipt:
    def render(self):
        return "receipt"
class Branch(Receipt):
    def render(self):
        return "Bay " + super().render()
class Reviewed(Receipt):
    def render(self):
        return "checked " + super().render()

class Flipped(Reviewed, Branch):
    pass
print([cls.__name__ for cls in Flipped.__mro__])
print(Flipped().render(), "|", Reviewed().render())

class Hasty(Receipt):
    def render(self):
        return "Bay " + Receipt.render(self)
class HastyCopy(Hasty, Reviewed):
    pass
print([cls.__name__ for cls in HastyCopy.__mro__])
print(HastyCopy().render())
```

```output
['Flipped', 'Reviewed', 'Branch', 'Receipt', 'object']
checked Bay receipt | checked receipt
['HastyCopy', 'Hasty', 'Reviewed', 'Receipt', 'object']
Bay receipt
```

Reversing the bases reverses the two extensions in the MRO, so the labels come out as `checked Bay receipt`. Inside `Reviewed.render`, `super()` reaches `Branch` for a `Flipped` instance but `Receipt` for a plain `Reviewed`: the code didn't change, the receiver did. `HastyCopy`'s MRO still contains `Reviewed`, yet `checked` never appears, because `Hasty` jumped straight to `Receipt` and the chain never reached it.

Now change `Hasty` to use `super().render()`, and predict the last line.

## 5 · Cooperative methods on one card

**Predict.**

```quiz
Inside `A.render`, `super().render()` is called on an instance of `C(A, B)`, where `A` and `B` both inherit `Root`. Which class is searched next? What about on a plain `A` instance?
* `B` for the `C` instance, `Root` for the `A` instance
- `Root` both times: `A` inherits `Root`
- `B` both times: `B` comes after `A`
```

| Idea | What to remember |
|---|---|
| MRO | the class, then its bases in C3 order; a shared ancestor once, near the end |
| `super().render()` | continue after the current class in the **receiver's** MRO |
| `Receipt.render(self)` | a direct jump that skips every class in between |
| inconsistent bases | `TypeError` while the class is created: no order satisfies both |
| metaclass conflict | `TypeError`: no metaclass is a subclass of both; `type` doesn't count |

The rule for the day: **`super()` doesn't mean "my parent", it means "the next class in this instance's MRO". Delegate once with `super()` and let the final base supply the result.**

**Independent practice** Finish HW-029's style of chain on paper first: add a class `Frame(Receipt)` whose `render` wraps the rest of the chain in square brackets, then define `Desk(Frame, Branch)` and `Kiosk(Branch, Frame)`. Write each MRO by the C3 merge, predict each `render()` result, then check both with Python. Explain why the brackets surround different text in the two classes.

## 6 · Exit ticket

In two or three sentences: **Reverse `Copy`'s two bases and predict the new receipt text. Explain why the next implementation reached by `super()` can depend on the concrete receiver.** Save your answer to `submissions/lesson_077_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`super`](https://docs.python.org/3.12/library/functions.html#super) in the built-in functions. Find the sentences about the MRO of the object being searched, and the two use cases for `super` the entry describes. Pairs with Sections 2 and 4.

**Coming up:** HW-029, the receipt chain, is due **{date:homework-HW-029}, 11:59 p.m. CT**. On {date:class-L078}, finish the pack with [Lesson 078: register and build a formatter](class_078.html).

Python 3.12 · Built-in super | https://docs.python.org/3.12/library/functions.html#super
