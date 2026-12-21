---
format: deep
recall-answer: A change made **inside an inner list**, such as `received[0].append("R5")`. `.copy()` is shallow, so the snapshot shares the inner lists. Appending to `received` or replacing one of its slots would not show up.
recall-check: ["inner|nested|\\[\\d\\]\\.append|shared|shallow|inside"]
prereq: Lesson 013 (aliases, rebinding vs mutating, `.copy()`), Lesson 010 (`.strip()`, `.split(", ")`) and Lesson 012 (functions that return a value).
---
**What you'll be able to do after this lesson**

- Build a **tuple** to keep the fields of one record together, and read a field by index.
- **Unpack** a tuple into well-named variables, in a single assignment and in a `for` loop.
- Explain what **immutable** means for a tuple, and what it does *not* protect.
- Diagnose the two unpacking failures: the wrong number of fields (`ValueError`) and the right number in the wrong order (no error at all).
- Turn lines of text into a list of `(book, branch)` records and filter them with a function.

**Recall · 2 minutes** Yesterday, `snapshot = received.copy()` protected the first shift's record. Which change to `received` would still show up in the snapshot if the list held inner lists?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: scans grow a second field

Meridian Library has three branches now (**West**, **East** and **North**), and the return desk is shared. Each scan carries two facts: the **book ID** and the **branch** whose bin it came from. Yesterday's flat list of IDs can't hold that. If you keep two separate lists, one for IDs and one for branches, a single missed `append` shifts every later branch onto the wrong book, and nothing warns you.

The desk needs each scan to travel as **one record** whose two fields can't drift apart. The list of scans can still grow during a shift; the fields inside one scan should not change once recorded. Python's tool for that is a **tuple**.

## 1 · A tuple keeps a record together

```python
scan = ("T4", "West")
book, branch = scan
print(branch, book)
print(scan[0])
```

A tuple is an **ordered** collection written with commas, usually inside parentheses. Index 0 is the first field, just as with a list, so `scan[0]` is `"T4"`. The second line **unpacks** the tuple: `book` gets the first field and `branch` gets the second, in one assignment. The first print shows `West T4`, which only changes the display order. The stored pair is untouched.

The order of the fields is an **agreement**. Whoever records a scan writes `(book, branch)`, and whoever reads it unpacks `book, branch`. Nothing in the tuple says which field is which; the position does. Write the agreement down at the top of your program.

**Predict.**

```quiz
`rec = ("D9", "East")`. What is `rec[1]`?
- `"D9"`
* `"East"`
- An error, because tuples have no indexes
```

```quiz
`rec = ("D9", "East")`, then `book, branch = rec`, then `print(branch)`. What prints?
- `D9`
- `('D9', 'East')`
* `East`
```

## 2 · Immutable: the slots can't change

A tuple is **immutable**, which means it can't be changed after it's made. Once built, its slots can't be replaced, added or removed:

```python
scan = ("T4", "West")
moved = (scan[0], "East")
print(scan, moved)
```

First, the line this program does **not** contain: `scan[1] = "East"`. Try it in local Python and the program stops with `TypeError: 'tuple' object does not support item assignment`. To record a different branch, **build a new tuple** and give it a name. Use your Lesson 013 diagram: `moved` is a new rectangle, and the original `scan` rectangle is exactly as it was. Anyone holding an arrow to the old record still sees the old record.

There is no `.append` on a tuple, for the same reason. Lists are for collections that **grow**, like tonight's scan log. Tuples are for records with a **fixed shape**, like one scan.

One limit, straight from Lesson 013's shallow copy: immutability is **one level deep**. In `("B1", ["North"])` the tuple's second slot always points to the same list, but that list can still be changed with `.append`. A tuple full of strings is fully fixed; a tuple holding a list is not.

**Predict.**

```quiz
`scan = ("B1", "North")`. Which line runs without an error?
* `scan = ("B2", "North")`
- `scan[0] = "B2"`
- `scan.append("West")`
```

```quiz
`scan = ("B1", ["North"])`, then `scan[1].append("West")`. What happens?
- `TypeError`, because tuples can't change
* It works: the tuple's slot still points to the same list, and that list changed
- The tuple becomes a list
```

## 3 · Count the fields: commas, lengths and `ValueError`

```python
one = ("West",)
word = ("West")
print(len(one), len(word))
book, branch = ("T4", "West")
print(book, branch)
```

The **comma** makes a tuple, not the parentheses. `("West",)` is a one-item tuple, so its length is `1`. `("West")` is just the string `"West"` in grouping parentheses, so its length is `4`, one per letter. The output is `1 4` then `T4 West`.

Unpacking needs the **same number of names as fields**. `book, branch = ("T4", "West", 2)` raises `ValueError: too many values to unpack`; one field too few raises `ValueError: not enough values to unpack`. That error is useful: it tells you a record didn't have the shape you agreed on.

The dangerous mistake raises nothing. `branch, book = ("T4", "West")` succeeds and quietly puts `"T4"` in `branch`. Every report after that line is wrong. The defence is cheap: **print one known record** before you process a whole file, and read it aloud.

**Predict.**

```quiz
What does `print(len(("East",)), len(("East")))` show?
- `1 1`
- `4 4`
* `1 4`
```

```quiz
`book, branch = ("Z1", "North", 2)`. What happens?
* `ValueError`
- `book` is `"Z1"` and the `2` is dropped
- `branch` is `("North", 2)`
? Three values don't fit two names.
```

## 4 · Turn text into records

On disk, scans arrive as text lines, just like the Pack 4 roster. Split each line, unpack the fields, and pack them back into one tuple:

```python
lines = ["T4, West", "D9, East", "T4, West"]
records = []
for line in lines:
    book, branch = line.strip().split(", ")
    records.append((book, branch))
for book, branch in records:
    print(branch, book)
```

`.split(", ")` returns a list of two strings, and unpacking works on any sequence of the right length, not just tuples. `records.append((book, branch))` has **two** sets of parentheses: the outer pair is the call, the inner pair builds the tuple. The second loop unpacks one pair per pass, right in the `for` line. The output is `West T4`, `East D9`, `West T4`. The repeated scan survives because a list keeps every event in arrival order, exactly as the desk wants.

**Predict.**

```quiz
`for book, branch in [("A1", "West"), ("B2", "East")]: print(book)`. What prints?
- `West` then `East`
* `A1` then `B2`
- `('A1', 'West')` then `('B2', 'East')`
```

```quiz
Why does the code write `records.append((book, branch))` with double parentheses?
- Python requires double parentheses for every append
- It makes the tuple immutable
* The inner parentheses build one tuple
? `append` gets one record instead of two arguments.
```

## 5 · Worked example: route the scans

The desk wants West's returns in arrival order, repeats included, plus a quick count of how many scans each branch received. Predict all three printed lines, then press **Show example output**.

```runbox
# Worked example: routing scans at the Meridian return desk
# Agreement: every record is (book, branch).
def at_branch(records, wanted):
    ids = []
    for book, branch in records:
        if branch == wanted:
            ids.append(book)
    return ids

lines = ["T4, West", "D9, East", "T4, West", "K2, West"]
records = []
for line in lines:
    book, branch = line.strip().split(", ")
    records.append((book, branch))

print(at_branch(records, "West"))
print(at_branch(records, "North"))
print(len(records), records[1])
```

```output
['T4', 'T4', 'K2']
[]
4 ('D9', 'East')
```

Trace it. `at_branch` unpacks every record in its `for` line and keeps only the book IDs whose branch matches. West has three scans, and `T4` appears twice because it was scanned twice. North has none, so the function returns an **empty list**: a real answer, not an error. The last line proves the function didn't touch the input. There are still four records, and `records[1]` is the original `('D9', 'East')` tuple.

Now break it. Swap the loop header to `for branch, book in records:` and predict again. No error appears, but West now returns `[]` because the code compares book IDs with `"West"`. That is the silent swap from Section 3, inside a loop.

## 6 · Lists vs. tuples on one card

| Question | List `[...]` | Tuple `(...,)` |
|---|---|---|
| Can it grow or shrink? | Yes: `.append`, `.remove` | No |
| Can a slot be replaced? | Yes: `x[0] = ...` | No: `TypeError` |
| Typical use tonight | the scan log, which grows | one scan record, fixed shape |
| One-item spelling | `["West"]` | `("West",)` (the comma matters) |
| Unpack into names? | Yes, if the length matches | Yes, if the length matches |

The rule of thumb: **a list for many things of the same kind, a tuple for one thing with several fields.** A list of tuples is the shape of almost every log you'll process this course.

**Independent practice** Write `branches_for(records, wanted_book)` to return a list of the branches where one book was scanned, in order and with repeats. Test it on the worked-example records with `"T4"`, `"D9"` and an ID that was never scanned. Then explain why a list of pairs fits this desk better than a dictionary keyed by book ID, which would keep only the last branch for each book.

## 7 · Exit ticket

In two or three sentences: **Show one two-field scan record and unpack it into meaningful names. Explain why swapping those names can produce a wrong report without raising an error, and how you would catch it.** Save your answer to `submissions/lesson_014_exit.txt`.

## 8 · Before next class

**Reading** (free, official, about 10 minutes): from the Python tutorial, **5.3 Tuples and Sequences** at [docs.python.org/3/tutorial/datastructures.html](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences). Note the one-item tuple and "sequence unpacking". Pairs with Sections 1 to 3.

**Coming up:** HW-008 is due **{date:homework-HW-008}, 11:59 p.m. CT**. Tasks 1 and 2 use tonight's records and Lesson 013's copy. On {date:class-L015}, finish the pack with [Lesson 015: sets and membership](class_015.html).

Python Tutorial · Tuples and Sequences | https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences
