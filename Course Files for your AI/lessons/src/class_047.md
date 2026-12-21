---
format: deep
prereq: Lesson 046 (building classes with type), Lesson 039 (`super()` and the method resolution order) and Lesson 044 (forwarding `**kwargs`).
recall-answer: `EastLabel` first existed when the three-argument **`type(...)`** call ran; that call made a class and nothing else. Its first instance existed only when the class was **called**: `ticket = EastLabel("M7")`.
recall-check: ["type", "call|instan|EastLabel\\(|M7"]
---
**What you'll be able to do after this lesson**

- Write an `__init_subclass__` hook that runs for each new subclass.
- Pass options to a parent through keywords in the class header.
- Make a hook cooperative: take its own option and forward the rest with `super()`.
- Predict the order of hook messages from the method resolution order.
- Explain why a leftover or misspelled option raises `TypeError`.

**Recall · 2 minutes** In Lesson 046, when did the class `EastLabel` first exist, and when did its first instance exist?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: check a branch once

Meridian wants every card class to carry a cleaned branch name and a print width. It also wants a blank branch rejected **once**, when the class is built, not every time a card is made. Lesson 046 drew the line between making a class and making an instance; today's check lives on the class side of that line.

Today you'll configure a subclass with keywords in its class header, and pass the options it doesn't use along the method resolution order from Lesson 039.

## 1 · Meet the hook

Define `__init_subclass__` on a parent class, and Python calls it each time a **future subclass** of that parent is created. Three facts make it work:

- Python treats the hook as a class method automatically, so its first argument, `cls`, is the **new subclass**, not the parent.
- A subclass passes options as keywords in its class header, such as `class Card(Branch, branch="Hill"):`, and Python hands them to the hook.
- A **cooperative** hook takes the options it owns and passes the rest to `super().__init_subclass__(**options)`. That `super()` follows the new class's method resolution order, so the next hook in line receives the rest.

At the end of the line sits `object.__init_subclass__`. It does nothing, but raises an error if it receives any arguments at all.

**Predict.**

```quiz
Inside `Branch.__init_subclass__`, what is `cls`?
- `Branch` itself
* The new subclass being created, such as `Card`
- The first instance of the new subclass
```

```quiz
A hook is written `def __init_subclass__(cls, *, branch, **options)`, and the class header passes `branch=" Hill ", width=12`. What is `options` inside the hook?
- `{"branch": " Hill ", "width": 12}`
- An empty dictionary
* `{"width": 12}`
```

## 2 · Trace two owners

Which class receives `branch`? Which receives `width`? Predict the order of the two messages, and how many times each one appears.

```python
class Branch:
    def __init_subclass__(cls, *, branch, **options):
        if not branch.strip():
            raise ValueError("blank branch")
        super().__init_subclass__(**options)
        cls.branch = branch.strip()
        print("branch", cls.__name__)
class Width:
    def __init_subclass__(cls, *, width, **options):
        super().__init_subclass__(**options)
        cls.width = width
        print("width", cls.__name__)
class Card(Branch, Width, branch=" Hill ", width=12):
    pass
print("ready")
first, second = Card(), Card()
print(first.branch, second.width)
```

`Card`'s method resolution order is `Card`, `Branch`, `Width`, `object`. Python calls the first hook in that order, `Branch`'s, with both keywords. `Branch` checks and keeps `branch`, then forwards `width` to `Width`, whose hook keeps it and forwards an **empty** dictionary to `object`. Each hook prints **after** its `super()` call returns, so the messages appear as the chain unwinds: `width Card`, then `branch Card`.

Both messages appear before `ready`. The two instance calls add no hook messages.

**Predict.**

```quiz
Where does `Width`'s `super().__init_subclass__(**options)` call go, and with what?
* To `object.__init_subclass__`, with no options left
- Back to `Branch`, with `width`
- Nowhere: `Width` is the last parent, so the call is skipped
```

```quiz
If `print("branch", cls.__name__)` moved above the `super()` call in `Branch`'s hook, which message would print first?
- `width Card`
* `branch Card`
- Neither: the class statement would fail
```

## 3 · Test a misspelling

Add an extra option, `colour="blue"`, to `Card`'s header. Neither hook takes it, so it travels down the chain to `object.__init_subclass__`, which rejects leftover keywords with `TypeError`: the message says `__init_subclass__() takes no keyword arguments`. The class statement fails, and `Card` is never created.

Remove the extra option, and try a branch made only of spaces. Which line stops `Width`'s hook from running? Then describe the risk if the first hook quietly discarded the options it doesn't use, instead of forwarding them.

**Predict.**

```quiz
With `colour="blue"` added, which hook raises the `TypeError`?
- `Branch`'s hook, because it runs first
- `Width`'s hook, because it receives `colour`
* `object.__init_subclass__`, which accepts no leftover keywords
```

```quiz
With `branch="  "`, which hook messages print?
* None
- Only `width Card`
- Both messages, and then the error
? `Branch` raises before it forwards anything.
```

## 4 · Worked example: the same hooks, bases in both orders

Each hook now also prints the options it is about to forward. `HillCard` lists `Branch` first, and `LakeCard` lists `Width` first. Predict all ten lines, then press **Show example output**.

```runbox
# Worked example: the same two hooks, bases in both orders
class Branch:
    def __init_subclass__(cls, *, branch, **options):
        print("Branch forwards", sorted(options))
        super().__init_subclass__(**options)
        cls.branch = branch.strip()
        print("branch", cls.__name__)

class Width:
    def __init_subclass__(cls, *, width, **options):
        print("Width forwards", sorted(options))
        super().__init_subclass__(**options)
        cls.width = width
        print("width", cls.__name__)

class HillCard(Branch, Width, branch=" Hill ", width=12):
    pass

class LakeCard(Width, Branch, branch="Lake", width=8):
    pass

print([c.__name__ for c in LakeCard.__mro__])
print(HillCard.branch, HillCard.width, LakeCard.branch, LakeCard.width)
```

```output
Branch forwards ['width']
Width forwards []
width HillCard
branch HillCard
Width forwards ['branch']
Branch forwards []
branch LakeCard
width LakeCard
['LakeCard', 'Width', 'Branch', 'object']
Hill 12 Lake 8
```

The order of the bases decides which hook goes first. In `HillCard`, `Branch` comes first in the method resolution order, takes `branch` and forwards `width`. In `LakeCard`, `Width` comes first and forwards `branch`. Either way, each hook forwards only what it doesn't own, `object` receives nothing, and the finished messages print in the reverse of the call order. Both classes end up with the same two attributes.

Now add a third class, `class BayCard(Branch, Width, width=5, branch="Bay"):` with a `pass` body, its keywords in the other order. Predict whether its four lines follow `HillCard`'s pattern or `LakeCard`'s.

## 5 · Subclass hooks on one card

**Predict.**

```quiz
What happens if `Branch`'s hook calls `super().__init_subclass__()` with no arguments?
- `Card` is created without a width
* `Width`'s hook raises `TypeError`, because its required `width` never arrives
- Nothing changes: `super()` forwards the options by itself
```

| Piece | Code | Job |
|---|---|---|
| the hook | `def __init_subclass__(cls, *, branch, **options)` | runs when a subclass is created; `cls` is that subclass |
| class keywords | `class Card(Branch, Width, branch=" Hill ", width=12)` | go to the first hook in the method resolution order |
| forwarding | `super().__init_subclass__(**options)` | hands the remaining options to the next hook |
| the last stop | `object.__init_subclass__` | does nothing, and rejects any leftover option |

The rule for the day: **each hook takes its own option and forwards the rest with `super()`. Whatever reaches `object` must be nothing.**

**Independent practice** Create a third parent whose hook accepts a keyword named `copies` and requires a positive integer; reject booleans too. Put it between `Branch` and `Width`. Demonstrate a good card, a zero and a forgotten width, and predict which failures happen during the class statement. Keep each failing definition in its own `try` block, so the experiment can continue.

## 6 · Exit ticket

In two or three sentences: **Explain why creating fifty `Card` instances adds no messages. If a subclass of `Card` supplies no keywords, which required option does the first hook look for?** Save your answer to `submissions/lesson_047_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [`object.__init_subclass__`](https://docs.python.org/3/reference/datamodel.html#object.__init_subclass__) in the Python data model. Compare its `Philosopher` example with today's hooks, and find the note on the `metaclass` keyword, which Lesson 048 uses. Pairs with Sections 1 and 3.

**Coming up:** HW-019, a branch label factory, is due **{date:homework-HW-019}, 11:59 p.m. CT**. On {date:class-L048}, finish the pack with [Lesson 048: metaclasses and class keywords](class_048.html).

Python Data Model · Customizing class creation | https://docs.python.org/3/reference/datamodel.html#object.__init_subclass__
