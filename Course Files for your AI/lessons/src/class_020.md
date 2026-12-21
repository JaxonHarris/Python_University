---
format: deep
prereq: Lesson 019 (linear search, the `(index, probes)` agreement and `-1` for a miss), Lesson 007 (`while` loops) and Lesson 002 (floor division with `//`).
recall-answer: The first match **is** the answer, and every earlier entry has already been checked, so nothing can change it. A mismatch only says "look further"; a miss is known only after **every** position has been checked, so that `return` belongs after the loop.
recall-check: ["every|all|end|whole|rest|remaining|later|further|after the loop|first"]
---
**What you'll be able to do after this lesson**

- Explain what a **sorted** list lets you skip, and why that fails on an unsorted log.
- Track the remaining candidates with two **inclusive** bounds, `low` and `high`.
- Trace a **binary search** by hand, recording `low`, `high` and `mid` before every probe.
- Explain why the updates must be `mid + 1` and `mid - 1`, and spot a search that gets stuck.
- Choose test inputs that exercise every path: hits at both ends, misses below and above, an empty list.

**Recall · 2 minutes** In Lesson 019, why can a first-match search return as soon as it finds the target, while a miss is only known at the end?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: what does order buy you?

Besides the arrival log, each branch keeps a **catalog** of unique IDs in **increasing order**: `4, 8, 12, 16, 20, 24, 28`. You want 20. Suppose you look at the middle entry first and find 16. Which part of the catalog can you cross out without looking at it? Would the same decision work on yesterday's unsorted arrival log?

Because the catalog is sorted, one comparison tells you which **side** the target must be on. Cross out the other side, look at the middle of what's left, and repeat. Each probe throws away about half the remaining candidates. That's **binary search**, and it's how you find a name in a printed phone book without reading every page.

## 1 · Track the remaining candidates

Binary search keeps two indexes, `low` and `high`, and both are **inclusive**: every position from `low` to `high` might still hold the target. At the start, `low` is 0 and `high` is the last index.

- While `low <= high`, at least one candidate remains. When `low == high`, exactly **one** candidate is left, and it still needs a probe.
- The next position to probe is the middle, `mid = (low + high) // 2`. For an even number of candidates, floor division picks the **lower** middle.
- On a miss, the order lets you discard `mid` itself **and** everything on one side of it.

Keep one sentence in mind, because every step must preserve it: *if the target is in the list and hasn't been found yet, it lies between `low` and `high`.*

**Predict.**

```quiz
For a seven-item catalog, `low` is 0 and `high` is 6. Which index is probed first?
* 3
- 4
- 3.5
```

```quiz
`low` is 0 and `high` is 5. Which index is probed next?
* 2, the lower middle
- 3
- 2.5
```

```quiz
`low` and `high` are both 4. What does that mean?
* Exactly one candidate remains, and it still needs a probe
- The search has failed
- Two candidates remain
```

## 2 · Follow both directions

```python
def locate(ids, target):
    low = 0
    high = len(ids) - 1
    probes = 0
    while low <= high:
        mid = (low + high) // 2
        value = ids[mid]
        probes += 1
        if value == target:
            return mid, probes
        if value < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, probes
catalog = [4, 8, 12, 16, 20, 24, 28]
print(locate(catalog, 20))
print(locate(catalog, 21))
```

Trace 20 with a row per probe. The first probe is index 3, value 16. That's too small, so 20 must be to the right: `low` becomes 4, keeping indexes 4 to 6. The middle of those is index 5, value 24: too big, so `high` becomes 4. Only index 4 remains, and it holds 20. The result is `(4, 3)`: index 4, three probes.

For 21 the same three values are inspected. At index 4, the value 20 is too small, so `low` moves to 5 while `high` is 4. The bounds have **crossed**: no candidates remain, and that empty range *proves* the miss. The result is `(-1, 3)`.

Count one probe per inspected position, even though the code compares its value twice. For this lesson the input is sorted and the IDs are unique. With duplicates, this code can return a match that isn't the first.

**Predict.**

```quiz
What does `locate(catalog, 4)` return?
* `(0, 3)`
- `(0, 1)`
- `(0, 7)`
```

```quiz
What does `locate(catalog, 28)` return?
* `(6, 3)`
- `(6, 7)`
- `(6, 1)`
```

## 3 · Diagnose a stuck search

Take the two IDs `[4, 8]` and seek 8. The lower middle is index 0, value 4, which is too small. Suppose the code said `low = mid` instead of `low = mid + 1`. Then `low` stays 0, `high` stays 1, and the next pass starts with **exactly the same bounds**. It probes index 0 again, forever. Trace that mistake on paper only; don't run it.

The `+ 1` removes a position you already know can't match. The `- 1` on the other side does the same job. Every pass must make the range **strictly smaller**, or the loop has no path to its end. Use the [interactive search desk](search.html), or draw seven boxes on paper: find the last ID, then try an ID below the smallest, marking the bounds before every probe.

**Predict.**

```quiz
With `low = mid` instead of `low = mid + 1`, what happens when you seek 8 in `[4, 8]`?
* The bounds never change, so the loop never ends
- It returns `(1, 2)` as usual
- `IndexError`
```

```quiz
What does `locate(catalog, 2)` return, for a target below the smallest ID?
* `(-1, 3)`
- `(-1, 7)`
- `(-1, 0)`
```

## 4 · Worked example: watch the bounds move

Here is `locate` with one extra line that prints the bounds before each probe. The last call searches an **unsorted** list. Predict every line, then press **Show example output**.

```runbox
# Worked example: binary search with a visible trace
def locate(ids, target):
    low = 0
    high = len(ids) - 1
    probes = 0
    while low <= high:
        mid = (low + high) // 2
        value = ids[mid]
        probes += 1
        print("  low", low, "high", high, "mid", mid, "value", value)
        if value == target:
            return mid, probes
        if value < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, probes

catalog = [4, 8, 12, 16, 20, 24, 28]
print(locate(catalog, 20))
print(locate(catalog, 3))
print(locate([2, 9, 1], 1))
```

```output
  low 0 high 6 mid 3 value 16
  low 4 high 6 mid 5 value 24
  low 4 high 4 mid 4 value 20
(4, 3)
  low 0 high 6 mid 3 value 16
  low 0 high 2 mid 1 value 8
  low 0 high 0 mid 0 value 4
(-1, 3)
  low 0 high 2 mid 1 value 9
  low 0 high 0 mid 0 value 2
(-1, 2)
```

Read the bounds column. Each probe at least halves the range: 7 candidates, then 3, then 1. Searching for 3, `high` falls below `low` after the third probe, and the empty range is the proof of the miss.

The last search is the warning. In `[2, 9, 1]`, the middle value 9 is bigger than 1, so the code throws away the **right** side, which is exactly where 1 is. It reports a miss after two probes, though 1 is at index 2. Nothing crashes; binary search simply assumed an order the data didn't have. On unsorted data, use linear search.

Now break it. Change `high = mid - 1` to `high = mid` and search the catalog for 3. Predict the bounds on each pass before you check your reasoning on paper; don't run it.

## 5 · Binary search on one card

| Rule | Code | Why |
|---|---|---|
| inclusive bounds | `low = 0`, `high = len(ids) - 1` | both ends are still candidates |
| keep going while any candidate remains | `while low <= high:` | `==` means one left, still unchecked |
| lower middle | `mid = (low + high) // 2` | an index, never a fraction |
| too small: go right | `low = mid + 1` | `mid` is already ruled out |
| too big: go left | `high = mid - 1` | `mid` is already ruled out |
| crossed bounds | `return -1, probes` | the empty range proves the miss |
| precondition | sorted, unique IDs | otherwise answers can be wrong |

The rule for the day: **every probe must shrink the range, and the data must be sorted.**

**Independent practice** Predict, then check, `locate` on an empty catalog, a one-item hit and a one-item miss. Next, trace a search for 1 in `[2, 9, 1]` on paper and explain which discarded part contained the answer and which assumption failed. Finally, write a separate loop that checks whether each ID is **strictly greater** than the one before it, starting at index 1. Why might a branch check this once when a catalog arrives, instead of before every search?

## 6 · Exit ticket

In two or three sentences: **Explain why `low` equal to `high` still requires a probe. Give one counterexample to using binary search on a log ordered by arrival time.** Save your answer to `submissions/lesson_020_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **Searching Sorted Lists** in the `bisect` documentation at [docs.python.org/3/library/bisect.html](https://docs.python.org/3/library/bisect.html#searching-sorted-lists). The library returns insertion positions rather than `-1`; focus on the requirement that the list is sorted. Pairs with Sections 1 and 4.

**Coming up:** HW-010 is due **{date:homework-HW-010}, 11:59 p.m. CT**. On {date:class-L021}, finish the pack with [Lesson 021: probe counts and Big O](class_021.html).

Python Standard Library · Searching Sorted Lists | https://docs.python.org/3/library/bisect.html#searching-sorted-lists
