---
format: deep
prereq: Lesson 027 (class and instance attributes), Lesson 037 (Unicode and UTF-8 bytes) and Lesson 072 (measuring time and memory).
recall-answer: **cumtime** (cumulative time) includes the time spent in the functions a function calls; **tottime** (internal time) leaves that time out. `count_branch` was called **4** times, once per request, including twice for `A`.
recall-check: ["includ|exclud|call|child|helper|inside|nested|sub", "4|four"]
---
**What you'll be able to do after this lesson**

- Explain what `__slots__` changes about where an instance keeps its attributes.
- Predict which assignments a slotted record accepts and which raise `AttributeError`.
- Write `__format__` so that an f-string field such as `{book:label}` gives a custom text.
- Write `__bytes__` that reuses the same formatting rule and names its encoding.
- Predict when a subclass quietly gains an instance dictionary, and how `__slots__ = ()` prevents it.

**Recall · 2 minutes** In Lesson 072, what is the difference between **tottime** and **cumtime** in a cProfile report? How many times was `count_branch` called for the four requests?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: one record, two readers

A branch printer needs a label like `BK-007`. A handheld scanner at the same desk expects the **ASCII bytes** for that same label. If the printer and the scanner each build the label their own way, sooner or later they disagree, and a book scans as a different book from the one on its spine.

Meridian also keeps thousands of these records in memory at once, and wants each record to hold exactly the fields it declares and nothing more. Recall from Lesson 043 that the part after the colon in `f"{count:03d}"` is a **format specification**. Today you'll see that this specification is handed to the object itself, implement both representations from one rule, and predict when a record can pick up extra fields after all.

## 1 · Separate storage from conversion

Two separate ideas meet in today's record.

**Storage.** By default, an ordinary instance keeps its attributes in an instance dictionary, `obj.__dict__`, so you can attach any name to it at any time. A class that declares `__slots__ = ("number",)` instead reserves a fixed storage location for each listed name:

- Python creates a **descriptor** on the class for each slot, here `Book.number`, which reads and writes that location.
- A slotted class whose only base is `object` has **no instance dictionary** unless it lists `"__dict__"` among its slots. Assigning an undeclared name, such as `book.colour = "red"`, raises `AttributeError`.
- A slot is still **writable**: `book.number = 9` changes the record. Slots fix which names exist, not their values.
- A slot that was never assigned has no value: reading it raises `AttributeError` too.

**Conversion.** Two built-ins ask the object to describe itself:

- `format(book, spec)` and every f-string field such as `{book:label}` call `type(book).__format__(book, spec)`. The `spec` is the text after the colon, and an empty `spec` (`{book}` or `format(book)`) is a perfectly valid request. `__format__` must return a `str`.
- `bytes(book)` calls `__bytes__`, which must return a `bytes` object. Returning a string raises `TypeError: __bytes__ returned non-bytes (type str)`.

Text becomes bytes only through an **encoding**. The scanner contract says ASCII, so the code should say ASCII explicitly instead of relying on a default.

**Predict.**

```quiz
`Book` declares `__slots__ = ("number",)` and inherits directly from `object`. What happens on `book.colour = "red"`?
- The name is stored in `book.__dict__`, like any other attribute
* `AttributeError`
- Python silently ignores the assignment
? There is no slot called `colour` and no instance dictionary.
```

```quiz
Which method does `f"{book:label}"` call, and with what argument?
- `__str__`, with no argument
- `__format__`, with the string `":label"`
* `__format__`, with the string `"label"`
```

## 2 · Trace the label

This example assumes an integer identifier from 0 through 999. Predict the output of each line before tracing. Watch how the scanner uses the same formatting rule as the printer.

```python
class Book:
    __slots__ = ("number",)
    def __init__(self, number):
        self.number = number
    def __format__(self, spec):
        if spec == "":
            return str(self.number)
        if spec == "label":
            return f"BK-{self.number:03d}"
        raise ValueError("unknown format")
    def __bytes__(self):
        return format(self, "label").encode("ascii")
book = Book(7)
print(f"{book} {book:label}", bytes(book))
book.number = 9
print(format(book, "label"), hasattr(book, "__dict__"))
```

The first line prints `7 BK-007 b'BK-007'`. The field `{book}` passes an empty specifier, so `__format__` returns `str(self.number)`, which is `7`. The field `{book:label}` passes `"label"`, and the inner f-string pads the number to three digits with `03d`. `bytes(book)` calls `__bytes__`, which asks `format` for the **same** label and encodes it as ASCII. The `b` prefix in the printed value tells you it is a `bytes` object, not a string.

The second line prints `BK-009 False`. The slot accepted the new number, even though the record has no instance dictionary, and `bytes(book)` would now give `b'BK-009'` too, because it reuses the rule instead of keeping a copy.

Two cautions. First, `print(book)` and `str(book)` do **not** call `__format__`: they use `__str__`, which this class doesn't define, so you'd see the default `<__main__.Book object at ...>` text. Second, any other specifier, such as `{book:wide}`, reaches the final line and raises `ValueError`. That is better than quietly printing something the scanner can't read.

**Predict.**

```quiz
After `book.number = 9`, what does `bytes(book)` return?
* `b'BK-009'`: `__bytes__` formats the current number each time
- `b'BK-007'`: the bytes were fixed when the record was made
- `AttributeError`: a slotted attribute can't be reassigned
```

```quiz
What does `f"{book:wide}"` do?
- Returns `"7"`, because unknown specifiers are ignored
* Raises `ValueError("unknown format")`
- Returns `"BK-007"`, the default label
```

## 3 · Follow inheritance

Slots are inherited, but the **restriction** is only as strong as the weakest class in the hierarchy:

- A subclass with **no** `__slots__` declaration gains an instance dictionary again, so any name can be attached to its instances.
- A subclass that declares `__slots__ = ()` adds no storage and keeps the parent's restriction.
- A subclass that declares `__slots__ = ("shelf",)` adds exactly one new location, `shelf`, and still refuses misspelled names.
- If a base already provides an instance dictionary, a slotted child still inherits that dictionary: slots can't take it away.
- Two independent bases that both add nonempty slot layouts can't be combined: `class Both(A, B)` raises `TypeError: multiple bases have instance lay-out conflict` while the class is being created.

**Predict.**

```quiz
`class Loose(Book): pass` declares no slots. What does `Loose(7).shelf = "C4"` do?
- It raises `AttributeError`, because `Book` declared slots
- It raises `TypeError` while `Loose` is being defined
* It works: `Loose` instances have an instance dictionary again
```

```quiz
`class Plain(Book): __slots__ = ()`. Which statement is true of `Plain(7)`?
* It has no instance dictionary and refuses `shelf`, just like a `Book`
- It has an empty instance dictionary
- It has no slots at all, so even `number` is refused
```

## 4 · Worked example: three subclasses compared

Here are three subclasses of the same `Book`: `Special` adds a `shelf` slot, `Plain` declares empty slots, and `Loose` declares nothing. Each one tries a correct assignment, `shelf`, and a misspelled one, `shlef`. Predict all three lines, then press **Show example output**.

```runbox
# Worked example: three subclasses of a slotted Book
class Book:
    __slots__ = ("number",)
    def __init__(self, number):
        self.number = number
    def __format__(self, spec):
        if spec == "":
            return str(self.number)
        if spec == "label":
            return f"BK-{self.number:03d}"
        raise ValueError("unknown format")
    def __bytes__(self):
        return format(self, "label").encode("ascii")

class Special(Book):
    __slots__ = ("shelf",)

class Plain(Book):
    __slots__ = ()

class Loose(Book):
    pass

for cls in [Special, Plain, Loose]:
    item = cls(42)
    try:
        item.shelf = "C4"
        shelf = item.shelf
    except AttributeError:
        shelf = "refused"
    try:
        item.shlef = "C5"
        typo = "stored"
    except AttributeError:
        typo = "refused"
    print(cls.__name__, hasattr(item, "__dict__"), shelf, typo, bytes(item))
```

```output
Special False C4 refused b'BK-042'
Plain False refused refused b'BK-042'
Loose True C4 stored b'BK-042'
```

`Special` accepts its declared `shelf` and refuses the typo, with no dictionary. `Plain` has only the inherited `number` slot, so it refuses both names. `Loose` has an instance dictionary again, so it stores the typo **silently**: a misspelled field would go unnoticed. All three reuse the same `__bytes__`, so the scanner bytes agree everywhere.

Is a slotted record smaller? Usually, because each instance skips its own dictionary, but don't promise a fixed saving from the size of one object. For a large catalog, compare the two versions with equal inputs using Lesson 072's live-allocation measurements with `tracemalloc`, repeat the trials, and include the cost of every separate instance dictionary.

Now change `Plain` so that it declares `__slots__ = ("__dict__",)`, and predict its line before you run it.

## 5 · Slots and conversions on one card

**Predict.**

```quiz
Why does `__bytes__` call `format(self, "label")` instead of building its own string?
- Because `__bytes__` is not allowed to use f-strings
* So the printer and the scanner can never disagree: there is one rule for the label
- Because `bytes()` passes the specifier `"label"` automatically
```

| Code | What it does |
|---|---|
| `__slots__ = ("number",)` | reserves one storage location; no instance dictionary on a direct `object` subclass |
| `book.number = 9` | allowed: a slot is writable |
| `book.colour = "red"` | `AttributeError`: no such slot and no dictionary |
| `class Loose(Book): pass` | dictionary returns; any name can be attached |
| `class Plain(Book): __slots__ = ()` | no new storage; the restriction stays |
| `f"{book:label}"` | `book.__format__("label")`, which must return `str` |
| `bytes(book)` | `book.__bytes__()`, which must return `bytes` |

The rule for the day: **slots fix which names a record can hold, not whether their values can change. Write the display rule once in `__format__`, and let `__bytes__` reuse it with an explicit encoding.**

**Independent practice** Write a slotted `Shelf` with `aisle` and `bay` fields, where `format(shelf, "")` gives `C4`, `format(shelf, "tag")` gives `C-04`, and `bytes(shelf)` gives `b'C-04'` by reusing the tag rule. Check both bay boundaries, 0 and 99, an unknown specifier and a misspelled attribute. Then add a subclass with no new fields that keeps the original layout.

## 6 · Exit ticket

In two or three sentences: **Explain how to reuse the display rule in the binary conversion. Give a counterexample to the claim that a record with slots cannot change.** Save your answer to `submissions/lesson_073_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [`__slots__`](https://docs.python.org/3.12/reference/datamodel.html#object.__slots__) in the Python data model. Read the notes on what happens when a subclass omits `__slots__`, and on multiple bases with slots. Pairs with Sections 1, 3 and 4.

**Coming up:** HW-028, the shelf label protocol, is due **{date:homework-HW-028}, 11:59 p.m. CT**; its `Shelf` is today's practice. On {date:class-L074}, continue with [Lesson 074: follow a name through its scopes](class_074.html).

Python 3.12 · Object slots | https://docs.python.org/3.12/reference/datamodel.html#object.__slots__
