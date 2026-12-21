---
format: deep
prereq: Lesson 028 (subclasses, overriding and `super()`), Lesson 026 (methods that return a result) and Lesson 024 (`RecursionError` from a call that never stops).
recall-answer: Inside the inherited `ticket`, `self` is still the **kit** that received the call. So `self.label()` finds `Kit.label` first, and that override adds the piece count to the base label it gets from `super().label()`.
recall-check: ["self|kit.s|kit\\.label|overrid|own version|first"]
---
**What you'll be able to do after this lesson**

- Explain what a **dunder** method is, and how Python calls it for you.
- Write `__str__` so `print` and `str()` show a readable description.
- Write `__len__` so `len()` works, after deciding what one unit means.
- Predict an object's **truth value** from its length, and tell empty apart from absent with `is None`.
- Trace the chain of calls behind printing an object.

**Recall · 2 minutes** In Lesson 028, `ticket` is defined only on `Item`. Why does `Kit("K2", 3).ticket()` still show the kit's piece count?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a cart that explains itself

A desk volunteer prints a cart object and sees something like `<__main__.Cart object at 0x7f3a...>`. That's no help to anyone. Recall Lesson 028: what does a `label` method return, and how is that different from printing the label inside the method?

`label` **returns** a string for the caller to use; printing inside it would show text and hand back `None`. Today you'll make a custom object work with the built-in functions `str` and `len`, and predict its truth value when it's empty.

## 1 · Speak the caller's language

Python gives certain method names a special role. The double underscores at both ends explain the nickname **dunder**, short for "double underscore". You define these methods on the class, but you don't call them by name. You use the familiar built-in functions, and Python calls the method for you.

- `print(cart)` and `str(cart)` ask for a readable description, so Python calls `cart.__str__()`, which must **return** a string.
- `len(cart)` asks for a size, so Python calls `cart.__len__()`, which must return a whole number, zero or more.

Decide what one unit means before you write the code. A cart holding three tags could hold far more than three individual pages.

**Predict.**

```quiz
Which call makes Python run `cart.__len__()`?
- `cart.len()`
- `print(cart)`
* `len(cart)`
```

```quiz
What must `__str__` do with its description?
* Return it, as a string
- Print it
- Store it in `self.text`
```

## 2 · Predict three columns

```python
class Cart:
    def __init__(self):
        self.tags = []
    def __len__(self):
        return len(self.tags)
    def __str__(self):
        return "Cart count " + str(len(self))
cart = Cart()
print(cart, len(cart), bool(cart))
cart.tags.append("K4")
print(cart, len(cart), bool(cart))
```

Expect `Cart count 0 0 False`, then `Cart count 1 1 True`. Printing asks for text, so Python calls `__str__`. The text needs the cart's length, so `len(self)` calls `__len__`. That method asks for the length of a **different** object, the list `self.tags`. Trace that last step carefully: writing `len(self)` inside `__len__` would ask the same question again and again, and Python would stop it with `RecursionError`.

**Predict.**

```quiz
After two more tags are appended, what does `print(cart)` show?
- `Cart count 1`
* `Cart count 3`
- `['K4', ...]`
```

```quiz
Inside `__len__`, what would `return len(self)` do?
- Return the number of tags
- Return 0
* Call `__len__` again and again, until Python raises `RecursionError`
```

## 3 · Empty or absent?

Without a custom `__bool__` method, Python uses the length for a truth check: a length of 0 is false, and anything else is true. So `if cart:` skips its body for an empty cart, but an empty cart still **exists**. When a variable might hold `None` instead of a cart, test `cart is None` to tell absence from emptiness.

A length method doesn't let you loop over a cart: `for tag in cart:` raises `TypeError`, because `Cart` gives Python no instructions for looping. Loop over `cart.tags` instead.

**Predict.**

```quiz
For an empty cart, what does `if cart: print("busy")` do?
* Prints nothing: an empty cart counts as false
- Prints `busy`, because the cart exists
- Raises `TypeError`
```

```quiz
`cart` holds an empty `Cart`. What is `cart is None`?
- `True`
* `False`
- `TypeError`
? An empty cart isn't the same as no cart.
```

## 4 · Worked example: the calls behind the built-ins

This copy of `Cart` prints a line whenever a dunder method starts. Predict every line, then press **Show example output**.

```runbox
# Worked example: watch Python call the dunder methods for you
class Cart:
    def __init__(self):
        self.tags = []
    def __len__(self):
        print("  __len__ runs")
        return len(self.tags)
    def __str__(self):
        print("  __str__ runs")
        return "Cart count " + str(len(self))

cart = Cart()
print(cart)
if cart:
    print("busy")
else:
    print("empty")
cart.tags.append("K4")
cart.tags.append("K4")
print(len(cart), bool(cart))
```

```output
  __str__ runs
  __len__ runs
Cart count 0
  __len__ runs
empty
  __len__ runs
  __len__ runs
2 True
```

Every built-in on the outside became a dunder call on the inside. `print` asked `__str__` for text, and `__str__` asked `__len__` for the count. `if cart:` and `bool(cart)` both asked `__len__`, because the class has no `__bool__`. The same tag appended twice counts twice: this length counts entries, repeats included.

Now add a `__bool__` method that prints `"  __bool__ runs"` and returns `True`, and predict which lines change before you run it.

## 5 · Dunder methods on one card

**Predict.**

```quiz
Which method should a `Tray` class define so that `len(tray)` works?
- `len`
- `__length__`
* `__len__`
```

| You write | Python calls | Must return |
|---|---|---|
| `print(cart)` or `str(cart)` | `cart.__str__()` | a string |
| `len(cart)` | `cart.__len__()` | a whole number, 0 or more |
| `if cart:` or `bool(cart)` | `cart.__bool__()` if the class has one, otherwise `cart.__len__()` | `True` or `False`, or a length |
| `cart is None` | no method: it checks identity | `True` only when there is no cart at all |

The rule for the day: **use the built-ins on the outside and define the dunders on the inside. `__str__` and `__len__` must return their answers, and empty isn't the same as `None`.**

**Independent practice** Write a `Tray` that holds a list of synthetic request IDs. Its length counts every request, repeats included; its string shows only the count and a short caption. Try an empty tray, then add the same request twice. Save `str(tray)` in a variable, add another request, and print both the saved string and the tray. Why do the counts differ?

## 6 · Exit ticket

In two or three sentences: **Describe the chain of calls behind printing an empty tray. Why would printing a caption inside its string method, and returning nothing, break the caller's expectation?** Save your answer to `submissions/lesson_029_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entries for [`object.__len__`](https://docs.python.org/3/reference/datamodel.html#object.__len__) and [`object.__str__`](https://docs.python.org/3/reference/datamodel.html#object.__str__) in the Python data model reference. They're short but formal: read them for what each method must return. Pairs with Sections 1 and 3.

**Coming up:** HW-013 is due **{date:homework-HW-013}, 11:59 p.m. CT**; its `__len__` and `__str__` tasks match today's. On {date:class-L030}, finish the pack with [Lesson 030: raising and catching exceptions](class_030.html).

Python Data Model · object.__len__ | https://docs.python.org/3/reference/datamodel.html#object.__len__
