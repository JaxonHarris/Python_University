---
format: deep
prereq: Lesson 013 (two names for one list, drawn as arrows), Lesson 012 (defining functions with parameters) and Lesson 009 (dictionaries as records).
recall-answer: A **base case** that is answered directly, such as `n == 0` returning 0, and a **progress step** that moves each call closer to it, such as calling with `n - 1`. Without progress, no call ever reaches the base case, and Python raises `RecursionError`.
recall-check: ["base", "progress|closer|smaller|n ?- ?1|move|step|shrink|reduc"]
---
**What you'll be able to do after this lesson**

- Define a **class** and make **instances** of it by calling the class.
- Explain what `__init__` and `self` do when an instance is made.
- Read and change an **attribute** with dot notation, and predict which object changes.
- Tell a second **name** for a device apart from a second **device**.
- Count objects by counting calls to the class, not by comparing tags.

**Recall · 2 minutes** In Lesson 024, what two parts does every recursive function need, and what goes wrong without the second?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: two devices at the desk

Two tablets sit at the Meridian Library desk, tagged M1 and M2. With what you already know, how would you record each device's tag and whether it's available? What happens if you give one of those records two names?

Two dictionaries would work, such as `{"tag": "M1", "available": True}`, and two names for one dictionary would show the same change, just as two names for one list did in Lesson 013. Today you'll meet a better way to describe a *kind* of thing: a **class**. You'll build two independent devices, read their attributes, and predict which one changes.

## 1 · Give each device a starting state

A **class** defines a kind of object. Each particular device is an **instance** of it. Calling `Device("M1")` makes a new instance, and Python then calls its **initializer**, `__init__`, to set its starting values. The double underscores on each side are part of the name.

The first parameter, named `self` by convention, refers to the new device being set up. Python supplies it; you supply the tag. In `self.tag = tag`, the right side reads the local parameter `tag`. The left side saves an **attribute** on this device, so other lines can read it after the initializer has finished.

**Predict.**

```quiz
In `first = Device("M1")`, who supplies the value of `self`?
* Python
- You do, with `"M1"`
- The name `first`
? It's the new device being set up.
```

```quiz
Inside `__init__`, what does `self.tag = tag` do?
- Compares the attribute with the parameter
* Saves the parameter's value as an attribute on this device
- Makes a second device
```

## 2 · Two calls, two objects

```python
class Device:
    def __init__(self, tag):
        self.tag = tag
        self.available = True
first = Device("M1")
second = Device("M2")
first.available = False
print(first.tag, first.available)
print(second.tag, second.available)
```

Draw two boxes, one for each call to `Device`, with an arrow from each name, as in Lesson 013. Put the tag and the Boolean inside each box. The assignment `first.available = False` changes only the box that `first` points to, so the prints show `M1 False` and `M2 True`. The name to the left of each dot tells you which box to inspect.

**Predict.**

```quiz
How many `Device` objects exist after the code above runs?
- 1, because there's only one class
- 3
* 2, one for each call to `Device`
```

```quiz
After the code above, what does `print(second.available)` show?
* `True`
- `False`
- `M2`
```

## 3 · Follow an alias

Add `desk = second`, then `desk.available = False`, and repeat the two prints. Assignment doesn't copy a device; it gives the existing device another **name**. Draw a second arrow pointing at the M2 box. Both prints now show `False`, because there is still only one M2 box.

Now, in a fresh run, write `desk = Device("M2")` instead. That's a **call** to the class, so it builds a new box, even though its tag matches. Setting `desk.available = False` leaves `second` alone. Count the boxes by counting calls to `Device`, never by comparing tags.

**Predict.**

```quiz
After `desk = second` and `desk.available = False`, what does `print(second.available)` show?
- `True`: `desk` is a copy
* `False`: `desk` and `second` name the same device
- `AttributeError`
```

```quiz
After `desk = Device("M2")` and `desk.available = False`, what does `print(second.available)` show?
- `False`: the tags match, so it's the same device
- `M2`
* `True`: `desk` is a new device that happens to share a tag
```

## 4 · Worked example: a second name or a second device?

Here are both cases in one run. Draw the boxes and arrows as you read, then predict all four lines and press **Show example output**.

```runbox
# Worked example: a second name versus a second device
class Device:
    def __init__(self, tag):
        self.tag = tag
        self.available = True

first = Device("M1")
second = Device("M2")
desk = second
desk.available = False
print(first.tag, first.available)
print(second.tag, second.available)

spare = Device("M2")
print(spare.tag, spare.available)
spare.available = False
second.available = True
print(desk.available, spare.available)
```

```output
M1 True
M2 False
M2 True
True False
```

Three calls to `Device` make three boxes: M1, M2 and a spare M2. `desk` isn't a box of its own; it's a second arrow to the first M2 box. That's why setting `desk.available` changed `second`, and why setting `second.available` back to `True` shows through `desk`. The spare shares a tag, and nothing else.

Now add `print(first.color)` as the last line, and predict what happens before you run it. Which line would have to exist for that attribute to be there?

## 5 · Classes on one card

**Predict.**

```quiz
After `a = Device("M3")` and then `b = a`, how many `Device` objects are there?
* 1
- 2, one for each name
- 0, until an attribute changes
? `b = a` draws a second arrow, not a second box.
```

| Term | Example | Meaning |
|---|---|---|
| class | `class Device:` | a description of a kind of object |
| instance | `Device("M1")` | one object made from the class; every call makes a new one |
| initializer | `def __init__(self, tag):` | sets the starting attributes of each new instance |
| `self` | `self.available = True` | the instance being set up or used, supplied by Python |
| attribute | `first.tag` | a value stored on one instance |
| alias | `desk = second` | a second name, not a second device |

The rule for the day: **every call to the class makes a new object; assigning a name only draws a new arrow.**

**Independent practice** Define `Locker` with a number and a starting `locked` value of `True`. Construct lockers 4 and 5, unlock only 5, and print both numbers and states. Then make a third locker, also numbered 5, and check that it starts locked. Why would checking that locker numbers are unique need information about the other lockers?

## 6 · Exit ticket

In two or three sentences: **Explain to a desk volunteer why two names can show the same change. Which expression in your program makes a fresh locker, and where does its number live after initialization?** Save your answer to `submissions/lesson_025_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **Class Objects** in the Python tutorial at [docs.python.org/3/tutorial/classes.html](https://docs.python.org/3/tutorial/classes.html#class-objects). Read the part about `__init__` closely and skim the rest. Pairs with Sections 1 and 2.

**Coming up:** HW-012 (room reservations) is due **{date:homework-HW-012}, 11:59 p.m. CT**; its first task is an initializer like today's. On {date:class-L026}, continue with [Lesson 026: methods and state changes](class_026.html).

Python Tutorial · Class Objects | https://docs.python.org/3/tutorial/classes.html#class-objects
