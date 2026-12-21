---
format: deep
prereq: Lesson 027 (class and instance attributes), Lesson 026 (methods and `self`) and Lesson 025 (`__init__` and attributes).
recall-answer: `history = []` sat in the class body, so it was one **class attribute** shared by every device, and an append through any device changed that one list. The fix makes `self.history = []` inside `__init__`, so each device gets its own fresh list.
recall-check: ["class|shared|same list|one list", "__init__|init|own|fresh|each|per|self"]
---
**What you'll be able to do after this lesson**

- Write a **subclass** that names its base class in parentheses and reuses its methods.
- **Override** a method, and predict which version runs for each object.
- Explain why `self`, inside an inherited method, still means the object that received the call.
- Use `super()` to run the base class's version of a method, including `__init__`.
- Choose between inheritance ("is a") and composition ("has a").

**Recall · 2 minutes** In Lesson 027, why did one device's loan appear on another device's history, and how did the fix stop it?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: two kinds of loan

Meridian Library lends single books and loan kits. Every kit is a library item: both have a tag, and both need a loan ticket. Only a kit has a piece count, and its ticket should show it: `Loan K2 x3` rather than `Loan B4`. Recall Lesson 026: when you call `reader.label()`, which object becomes `self`?

`reader` does, and that fact carries today's lesson. You'll reuse a base class, override one method, and predict what happens when the same call reaches two different kinds of item.

## 1 · Choose a relationship

Every loan kit **is a** library item. Write the common behavior once, in a **base class**, `Item`. A **subclass** names its base in parentheses, `class Kit(Item):`, and **inherits** every method it doesn't define itself. It can also supply a more specific version of a method; that's called **overriding**.

A kit also has a list of parts, but a kit **is not** a list. Storing a list as an attribute is a separate design choice called **composition**: the kit *has a* list. To decide, ask whether a caller expecting a library item could use your new object in its place.

**Predict.**

```quiz
Which line makes `Kit` a subclass of `Item`?
* `class Kit(Item):`
- `class Item(Kit):`
- `Kit = Item()`
```

```quiz
A kit keeps a list of its parts. Which design fits?
* Composition: give the kit a `parts` attribute that holds a list
- Inheritance: make the kit a subclass of `list`
- Neither: keep every kit's parts in one shared list
```

## 2 · Follow the call

```python
class Item:
    def __init__(self, tag):
        self.tag = tag
    def label(self):
        return self.tag
    def ticket(self):
        return "Loan " + self.label()
class Kit(Item):
    def __init__(self, tag, pieces):
        super().__init__(tag)
        self.pieces = pieces
    def label(self):
        return super().label() + " x" + str(self.pieces)
for item in [Item("B4"), Kit("K2", 3)]:
    print(item.ticket())
```

Expect `Loan B4`, then `Loan K2 x3`. Both objects use the same `ticket` method, inherited from `Item`. Inside it, `self` is still the object that **received** the call. For the kit, `self.label()` therefore finds the **kit's** version of `label` first. That version calls `super().label()` to get the plain tag from `Item`, then adds `" x3"`.

Python looks for a method on the object's own class first, then on its base class. That search order is why one `ticket` method can print two different tickets.

**Predict.**

```quiz
For `Kit("K2", 3).ticket()`, where does Python find `ticket`?
* On `Item`: `Kit` inherits it
- On `Kit`
- Nowhere, so it raises `AttributeError`
```

```quiz
What does `Kit("A7", 10).label()` return?
* `'A7 x10'`
- `'A7'`
- `'Loan A7 x10'`
```

## 3 · Find the missing setup

`Kit` defines its own initializer, so `Item.__init__` no longer runs by itself. The line `super().__init__(tag)` explicitly asks for the tag setup on this same instance. Cover that line on paper: `self.tag` would never be set. The first line to read it, `return self.tag` inside `Item.label`, would raise `AttributeError` when the ticket is printed.

If `Kit` defined no initializer at all, it would inherit the one from `Item`, which accepts just a tag. Then `Kit("K2", 3)` would fail with `TypeError`, because that initializer takes one argument after `self`, not two.

**Predict.**

```quiz
If `Kit.__init__` left out `super().__init__(tag)`, when would the error appear?
* When `label` reads `self.tag`, as the ticket is printed
- As soon as `class Kit(Item):` is defined
- Never: Python runs `Item.__init__` anyway
```

```quiz
A subclass defines no `__init__` of its own. What runs when you create one?
* The base class's `__init__`, so it needs the base class's arguments
- No initializer at all
- Python raises `TypeError` straight away
```

## 4 · Worked example: which version runs?

This copy of the classes prints a line each time a method starts, and adds a third kind of item, `Laptop`, which overrides `ticket` instead of `label`. Predict every line, then press **Show example output**.

```runbox
# Worked example: trace which version of each method runs
class Item:
    def __init__(self, tag):
        self.tag = tag
    def label(self):
        print("  Item.label")
        return self.tag
    def ticket(self):
        print("  Item.ticket")
        return "Loan " + self.label()

class Kit(Item):
    def __init__(self, tag, pieces):
        super().__init__(tag)
        self.pieces = pieces
    def label(self):
        print("  Kit.label")
        return super().label() + " x" + str(self.pieces)

class Laptop(Item):
    def ticket(self):
        print("  Laptop.ticket")
        return "Desk loan " + self.label()

for item in [Item("B4"), Kit("K2", 3), Laptop("L1")]:
    print(item.ticket())
```

```output
  Item.ticket
  Item.label
Loan B4
  Item.ticket
  Kit.label
  Item.label
Loan K2 x3
  Laptop.ticket
  Item.label
Desk loan L1
```

Read the indented lines as the call path. The book uses both of `Item`'s methods. The kit's ticket starts in `Item.ticket`, but `self.label()` jumps to `Kit.label`, because `self` is the kit, and `super().label()` then steps back up to `Item.label`. The laptop overrides `ticket`, but still inherits `label` and `__init__` from `Item`.

Now give `Laptop` its own `label` method that returns `"Laptop " + self.tag`, and predict the laptop's lines before you run it.

## 5 · Inheritance on one card

**Predict.**

```quiz
`Laptop(Item)` defines only `ticket`. Which `__init__` runs for `Laptop("L1")`?
* `Item.__init__`, inherited
- None, because `Laptop` has no initializer
- `Kit.__init__`
```

| Word | Example | Meaning |
|---|---|---|
| base class | `class Item:` | holds the behavior every item shares |
| subclass | `class Kit(Item):` | a more specific kind of item; inherits what it doesn't define |
| override | `def label(self):` inside `Kit` | the subclass's own version runs for its objects |
| `super()` | `super().label()`, `super().__init__(tag)` | runs the base class's version on the same object |
| composition | `self.parts = []` | the object *has* a list; it isn't one |

The rule for the day: **Python looks for a method on the object's own class first, then on its base. Override only what's different, and use `super()` to reuse the rest.**

**Independent practice** Add a `Reference(Item)` subclass that keeps the inherited initializer. Override `label` to add `" desk only"` to the base label. Add one reference to the loop from Section 2, and check that the other two tickets are unchanged. Why would calling `self.label()` inside your override, instead of `super().label()`, repeat the same call?

## 6 · Exit ticket

In two or three sentences: **Trace a kit ticket from the loop to the tag and back. Which methods did `Kit` inherit, which did it override, and which base version did it call explicitly?** Save your answer to `submissions/lesson_028_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **Inheritance** in the Python tutorial at [docs.python.org/3/tutorial/classes.html](https://docs.python.org/3/tutorial/classes.html#inheritance). Read up to the part on multiple inheritance. Pairs with Sections 1 and 2.

**Coming up:** HW-013 (tagged bins) is due **{date:homework-HW-013}, 11:59 p.m. CT**; its `TaggedBin` reuses a base class's setup, like today's `Kit`. On {date:class-L029}, continue with [Lesson 029: readable objects and length](class_029.html).

Python Tutorial · Inheritance | https://docs.python.org/3/tutorial/classes.html#inheritance
