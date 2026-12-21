---
format: deep
prereq: Lesson 018 (guards that run before a risky step), Lesson 014 (returning and unpacking a pair) and Lesson 008 (`for i in range(len(...))` and indexes).
recall-answer: `int()` raises `ValueError` on text that isn't a whole number, such as `"bad"`, `""` or `"1.5"`. Checking `.isdecimal()` (and the length rule) first means only safe text ever reaches the conversion, so one damaged row can't crash the report.
recall-check: ["valueerror|crash|error|fail|stop|bad|invalid|letters|not a (number|digit)"]
---
**What you'll be able to do after this lesson**

- State a search's **agreement**: what it takes, what it returns for a hit, and what it returns for a **miss**.
- Write a **first-match linear search** that returns `(index, probes)`, and trace it by hand.
- Explain why the first match can return **immediately**, but a miss is only known after **every** position.
- Use a result safely: test `position != -1`, never just `if position`.
- Tell the **position** of a match apart from the **cost** of finding it.

**Recall · 2 minutes** In Lesson 018, why does the quantity check come before `int(text)`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: find the first scan

Meridian Library records book IDs in **arrival order**, and an ID can appear more than once. A clerk wants to know where ID 20 **first** appeared in the log `10, 20, 30, 20`. Before any code: give its zero-based position, and the number of entries you'd have to look at to find it. Why are those two numbers different?

This pack is about **searching**: finding a value in a list, and measuring how much work that takes. Today's search is the simplest one, looking at the entries one by one from the front. It works on any list, in any order. Tomorrow's needs sorted data and does far less work. By Lesson 021 you'll be able to say which to use and why.

## 1 · Define the promise

A search needs an **agreement** about its inputs and results before anyone writes it. Here:

- **Input:** a list of integer IDs in any order, plus one `target`.
- **Hit:** return a pair: the **first** matching index, and the number of list entries inspected.
- **Miss:** put `-1` in the index slot, and still report the count.

One inspection of one list position is a **probe**. The probe count is the *cost* of the search; the index is its *answer*.

Python's built-in `list.index` also finds the first match, but for a missing target it raises `ValueError`. Our function makes a miss an ordinary result you can test. One warning comes with that choice: **never use a returned `-1` as an index.** On a non-empty list, `ids[-1]` quietly reads the *last* element, and an unsuccessful search would look like a success.

**Predict.**

```quiz
What does `[10, 20].index(40)` do?
* Raises `ValueError`, because 40 isn't in the list
- Returns `-1`
- Returns `None`
```

```quiz
A search returns `-1` and the program prints `ids[-1]` for `ids = [17, 23, 31]`. What prints?
* `31`, the last element, which looks like a real result
- An `IndexError`
- `None`
```

## 2 · Walk the log

```python
def first_scan(ids, target):
    probes = 0
    for i in range(len(ids)):
        probes += 1
        if ids[i] == target:
            return i, probes
    return -1, probes
log = [10, 20, 30, 20]
print(first_scan(log, 20))
print(first_scan(log, 40))
print(first_scan([], 10))
```

Trace `i`, `probes` and `ids[i]`. At index 0 the count reaches one and the ID is 10, no match. At index 1 the count reaches two and 20 matches. `return` ends the **whole call**, so the later 20 is never inspected: the result is `(1, 2)`. Looking for 40 visits all four positions and returns `(-1, 4)`. An empty list has no positions, so the loop never runs and the result is `(-1, 0)`.

Look at where `return -1, probes` sits: **after** the loop, not inside it. One unequal item only tells you to look further. A miss is established only when the loop has run out of positions. That's the reasoning to hold onto: *before the pass at index `i`, every earlier entry has been checked, and none matched.* When the loop ends, that covers the whole list.

**Predict.**

```quiz
What does `first_scan([7, 7, 7], 7)` return?
* `(0, 1)`
- `(2, 3)`
- `(0, 3)`
```

```quiz
What does `first_scan([3, 1, 4], 9)` return?
* `(-1, 3)`
- `(-1, 0)`
- `(3, 3)`
```

```quiz
Someone indents `return -1, probes` into the loop, level with the `if`. What does `first_scan([10, 20], 20)` return?
* `(-1, 1)`, because the first mismatch ends the call
- `(1, 2)`, the same as before
- `(-1, 2)`
```

## 3 · Use a result without losing index zero

```python
ids = [17, 23, 31]
position, probes = (0, 1)
if position != -1:
    print("Found", ids[position], "after", probes)
else:
    print("No match")
```

The pair `(0, 1)` stands for a hit at the very first position. The condition compares with the agreed miss value, `-1`, so this prints `Found 17 after 1`. Replace the pair with `(-1, 3)` and predict: `No match`.

Now consider the shorter test `if position:`. In a condition, `0` is **false** and `-1` is **true**. That test would call a hit at index 0 a miss, and call a real miss a hit, which then reads `ids[-1]`. Both mistakes are silent. Always test against the agreement: `position != -1`.

**Predict.**

```quiz
With `if position:` instead, and the pair `(0, 1)`, what prints?
* `No match`, because 0 is false
- `Found 17 after 1`
- An error
```

```quiz
Which condition matches the search agreement for "found it"?
* `position != -1`
- `position`
- `position > 0`
```

## 4 · Worked example: report a search safely

Here is the search wrapped in a `report` function that turns a result into a sentence for the clerk. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: report a search result safely
def first_scan(ids, target):
    probes = 0
    for i in range(len(ids)):
        probes += 1
        if ids[i] == target:
            return i, probes
    return -1, probes

def report(ids, target):
    position, probes = first_scan(ids, target)
    if position != -1:
        return str(target) + " at index " + str(position) + " after " + str(probes)
    return str(target) + " missing after " + str(probes)

log = [10, 20, 30, 20]
for target in [10, 20, 40]:
    print(report(log, target))
print(report([], 10))
print(log)
```

```output
10 at index 0 after 1
20 at index 1 after 2
40 missing after 4
10 missing after 0
[10, 20, 30, 20]
```

Read the cost column. A target at the front costs one probe; one at index 1 costs two; a miss costs **every** position, four here. The empty list costs nothing and still gives a clear answer. The last line confirms the search only reads the log; it never changes it.

Now break it. Change the test in `report` to `if position:` and predict all five lines again. The 10 at index 0 becomes "missing after 1", and 40 becomes "40 at index -1 after 4". Nothing crashes, which is exactly why this bug survives.

## 5 · The search agreement on one card

| Case | Example | Result |
|---|---|---|
| hit at the front | `first_scan([10, 20], 10)` | `(0, 1)` |
| hit later | `first_scan([10, 20, 30, 20], 20)` | `(1, 2)`, the first 20 |
| miss | `first_scan([10, 20], 40)` | `(-1, 2)`, every position probed |
| empty list | `first_scan([], 10)` | `(-1, 0)` |
| using the result | `if position != -1:` | never `if position:` |

The rule of thumb: **a hit can stop early; a miss must look everywhere.**

**Independent practice** In a separate function, return the **last** matching index instead of the first. Work from left to right. Decide what you need to remember when you see a match, and whether it is safe to return immediately. Keep the same two-field result and count every inspected entry. Try a duplicated target, a hit only at the first position, a missing target and an empty list, writing the predicted pair before each call. Compare the effort with `first_scan` on the opening log.

## 6 · Exit ticket

In two or three sentences: **Explain why the first match is safe to return immediately, but the first mismatch is not. Give a test that would expose an incorrectly indented miss return.** Save your answer to `submissions/lesson_019_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): from the Python tutorial, **5.1 More on Lists** at [docs.python.org/3/tutorial/datastructures.html](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists): read the entry for `list.index`, including what happens for a missing value. Then try the linear trace on the [interactive search desk](search.html).

**Coming up:** HW-010 (first and last scans) is due **{date:homework-HW-010}, 11:59 p.m. CT**. On {date:class-L020}, continue with [Lesson 020: binary search](class_020.html).

Python Tutorial · More on Lists, list.index | https://docs.python.org/3/tutorial/datastructures.html#more-on-lists
