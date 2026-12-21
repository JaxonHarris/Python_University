---
format: deep
recall-answer: `None`. A function with no `return` line still hands back a value, and that value is `None`, so `x = f()` stores `None`.
recall-check: ["none"]
prereq: Lesson 012 (`def`, parameters, `return` vs `print`, functions feeding functions) and Lesson 003 (assignment points a name at a value).
---
**What you'll be able to do after this lesson**

- Draw a **name → object** diagram (names on the left, values on the right, arrows between) and use it to predict output.
- Tell **rebinding** a name (pointing it at a different list: `working = [...]`) apart from **mutating** a list (changing the list itself: `working.append(...)`).
- Keep an unchanged snapshot of a flat list with `.copy()` and explain why `=` does not copy.
- Explain the limit of a **shallow** copy: inner lists are still shared.
- Write a function that returns a new list and leaves the caller's list alone.

**Recall · 2 minutes** In Lesson 012, what does a function hand back when it has no `return` line?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: one bin, two clipboards

Pack 5 moves to **Meridian Library**, a fictional branch network. All IDs, branches and events in this course are **made up** for practice. Every evening the return desk scans each book dropped in the bin. The scans arrive as a list of book IDs, in order, and a repeated ID matters: it means a book was **scanned twice**, which the desk counts as a separate event.

Tonight a second shift arrives at 8 p.m. The supervisor wants two things: a **working list** the new shift can add to, and an **unchanged snapshot** of what the first shift recorded. You'll try the obvious approach first, watch it fail, and learn why.

The tool for the whole lesson is a diagram. Write each **name** on the left. Draw each **list object** as a rectangle on the right. Draw an **arrow** from a name to the object it refers to. Every question tonight is answered by asking: *which rectangle does this arrow point to, and did the rectangle change or did the arrow move?*

## 1 · Two names for one list

Here is the obvious way to make a "second copy":

```python
start = ["B7", "B2"]
working = start
working.append("B5")
print(start)
print(working)
```

`working = start` does **not** build a new list. Assignment just points a name at an **object** (a value stored in memory) that already exists. After that line there is **one rectangle** with **two arrows** pointing at it. The two names are **aliases**. `.append` changes the contents of that one rectangle, so both prints show `['B7', 'B2', 'B5']`. The first shift's record has been changed, even though no line mentions `start` after the assignment.

This is the same rule you used with numbers in Pack 1. `x = 5` then `y = x` gives two arrows to one `5`. Numbers can't change in place, so it never mattered. Lists **can** change in place, so now it matters a great deal.

**Predict.**

```quiz
`a = ["P"]`, then `b = a`, then `b.append("Q")`. What does `print(a)` show?
- `['P']`, because only `b` was changed
- An error, because a list can't have two names
* `['P', 'Q']`, because `a` and `b` are arrows to the same list
```

```quiz
How many list objects exist after `a = ["P"]` and `b = a`?
* One, with two names pointing at it
- Two, one for each name
- Zero until something is appended
```

## 2 · Rebinding moves an arrow; mutating changes a box

Two new words for two different moves. **Rebinding** means pointing a name at a different object; Lesson 003 called it reassigning. **Mutating** means changing the object itself, so every name pointing to it sees the change. Now change one line. Replace the append with a new assignment:

```python
start = ["B7", "B2"]
working = start
working = ["B5"]
print(start)
print(working)
```

`["B5"]` builds a **new rectangle**, and `working = ...` **moves the arrow** from the old list to the new one. Nothing happened to the old rectangle, so `start` still prints `['B7', 'B2']` and `working` prints `['B5']`.

Keep both moves on a card beside you:

| Code | What it does to the diagram | Other names see it? |
|---|---|---|
| `working = ["B5"]` | builds a new box, moves `working`'s arrow | No |
| `working.append("B5")` | changes the box `working` points to | Yes, every alias |
| `working[0] = "B9"` | replaces one slot inside that box | Yes, every alias |

A name followed by `=` moves an arrow. A dot method like `.append`, or an index assignment like `working[0] = ...`, changes the box.

**Predict.**

```quiz
`a = ["P"]`, `b = a`, `b = ["Q"]`. What does `print(a, b)` show?
- `['Q'] ['Q']`
* `['P'] ['Q']`
- `['P', 'Q'] ['Q']`
? `b = ["Q"]` moved only `b`'s arrow.
```

```quiz
`a = ["P", "R"]`, `b = a`, `b[0] = "Z"`. What does `print(a)` show?
- `['P', 'R']`, because index assignment builds a new list
- An error, because you can't assign to an index
* `['Z', 'R']`, because index assignment changes the shared box
```

## 3 · Preserve an earlier state with `.copy()`

To keep the first shift's record, you need a **second rectangle** with the same contents. That is what `.copy()` does:

```python
received = ["R8", "R3"]
snapshot = received.copy()
received.append("R4")
received[0] = "R9"
print(snapshot)
print(received)
```

`.copy()` builds a new outer list whose slots point to the same strings. Now there are two rectangles and each name has its own. Appending to `received` and replacing its first slot change only `received`'s rectangle. The output is `['R8', 'R3']` then `['R9', 'R3', 'R4']`. Delete `.copy()` and both lines would show the changes, and the history would be gone.

Two other spellings build the same kind of copy: `list(received)` and `received[:]`. Use whichever reads best. This course uses `.copy()` because the name says what it does.

A common mistake: `received = received.append("R4")`. `.append` changes the list in place and **returns `None`** (Lesson 012: no `return`, so `None`). The assignment then moves `received`'s arrow to `None`, and the list is lost. If a list variable suddenly prints `None`, look for this line first.

**Predict.**

```quiz
`ids = ["A1"]`, then `ids = ids.append("A2")`. What does `print(ids)` show?
* `None`
- `['A1', 'A2']`
- `['A1']`
? `.append` returns `None` and the name was rebound to it.
```

```quiz
`log = ["T1", "T2"]`, `keep = log.copy()`, `log.append("T3")`. What is `len(keep)`?
- `3`, because the copy follows the original
* `2`, because `keep` is a separate outer list
- `0`, because `.copy()` makes an empty list
```

## 4 · The limit: a shallow copy shares inner lists

Sometimes a list holds other lists. Here the desk keeps one inner list per bin:

```python
bins = [["A1"], ["B2"]]
earlier = bins.copy()
bins[0].append("A3")
print(earlier[0])
```

Draw it carefully. `.copy()` built a new **outer** rectangle, but its two slots point to the **same inner** rectangles as before. `bins[0].append("A3")` follows `bins`'s arrow to the outer box, then slot 0's arrow to the first inner box, and changes **that** box. `earlier[0]` follows a different outer box to the same inner box, so it prints `['A1', 'A3']`. This is why `.copy()` is called a **shallow** copy: it copies one level.

Now replace the append line with `bins[0] = ["A3"]`. This time you change a slot of `bins`'s **outer** box to point at a new inner list. `earlier`'s outer box is separate, so `earlier[0]` still prints `['A1']`. Same rule as Section 2, one level deeper: did a box change, or did an arrow move?

For tonight's flat list of string IDs, a shallow copy is all you need, because strings can't change in place. When the inner items can change, you would copy each inner list too. Choose your copy based on **what will change**.

**Predict.**

```quiz
`grid = [["x"], ["y"]]`, `snap = grid.copy()`, `grid[1].append("z")`. What does `print(snap[1])` show?
- `['y']`, because `snap` is a copy
- An error, because `snap[1]` doesn't exist
* `['y', 'z']`, because both outer lists share the same inner list
```

```quiz
Same start, but the third line is `grid[1] = ["z"]`. What does `print(snap[1])` show now?
* `['y']`
- `['z']`
- `['y', 'z']`
? Only `grid`'s outer slot was pointed at a new list.
```

## 5 · Worked example: the shift handover

Here is the whole handover as one program. The function `handover` takes the first shift's list and the second shift's new scans, and **returns** the combined working list. It must not change the caller's list. Predict the four printed lines first, then press **Show example output**.

```runbox
# Worked example: shift handover at the Meridian return desk
def handover(first_shift, new_scans):
    working = first_shift.copy()
    for book in new_scans:
        working.append(book)
    return working

first = ["B7", "B2", "B7"]
second = ["B5", "B2"]
combined = handover(first, second)
print(first)
print(combined)
print(len(first), len(combined))
print(first is combined)
```

```output
['B7', 'B2', 'B7']
['B7', 'B2', 'B7', 'B5', 'B2']
3 5
False
```

Walk through it with your diagram. Inside the function, `first_shift` is a **new arrow to the caller's list**. Parameters are aliases too. `working = first_shift.copy()` builds a second rectangle, and every `append` goes into that one. The function returns `working`'s rectangle, and `combined` points at it. So `first` still has its three scans, repeats included, and `combined` has all five. The last line uses `is`, which asks *"are these two arrows pointing at the same object?"* It prints `False`: two rectangles.

Now break it on purpose. Delete `.copy()` from the function and predict again. `first` will print five items, and `first is combined` becomes `True`. The function changed its caller's data without saying so, which is the bug this lesson is about.

## 6 · Rules for the wall

| Situation | Write | Why |
|---|---|---|
| Two names, **one** list (on purpose) | `b = a` | both see every change |
| A snapshot of a flat list | `b = a.copy()` | separate outer list |
| A function that must not touch its input | copy first, then change the copy | parameters are aliases |
| Add one item | `a.append(x)` with no `=` | `.append` returns `None` |
| A list of lists you'll change inside | copy each inner list too | `.copy()` is shallow |

The rule of thumb for the week: **`=` names, `.copy()` duplicates, methods mutate.**

**Independent practice** Write `preview(ids, incoming)` to return a list with the original IDs followed by one incoming ID. Leave the caller's list unchanged and keep repeated IDs, because the desk counts scan events. Call it with `["B2", "B2"]` and then with `[]`. After each call, print the result and the original, append another ID to the result, and print the original again. If the original changed, redraw your arrows and find the shared list.

## 7 · Exit ticket

In two or three sentences: **What is the difference between `working = ["B5"]` and `working.append("B5")` when another name also points at the list? Give one example where a shallow copy is enough and one where an inner list would still be shared.** Save your answer to `submissions/lesson_013_exit.txt`.

## 8 · Before next class

**Reading** (free, official, about 10 minutes): from the Python tutorial, **5.1 More on Lists** at [docs.python.org/3/tutorial/datastructures.html](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists). Read the method list and note which methods return `None`. Pairs with Sections 2 and 3.

**Coming up:** HW-008 (copies, tuples and a distinct count) is due **{date:homework-HW-008}, 11:59 p.m. CT**. The Pack 5 lab and quiz are on **{date:lab-Week-5}**. On {date:class-L014}, continue with [Lesson 014: tuples and unpacking](class_014.html).

Python Tutorial · More on Lists | https://docs.python.org/3/tutorial/datastructures.html#more-on-lists
