---
format: deep
prereq: Lesson 079 (`send`, `throw`, `close` and `yield from`), plus earlier work with iterators, closures and `sorted` with a `key` function.
recall-answer: `print(next(g))` shows **0**, the first total yielded by `counter`. A sent integer passes **through** `desk` into `counter`, so `g.send(3)` returns the next yielded total, **3**. The **return value** of `counter` (2 in the trace) is different: it becomes the value of `yield from`, which `desk` stores in `final` and yields as `("final", 2)`.
recall-check: ["\\b0\\b|zero", "\\b3\\b|three", "return|final|yield from"]
---
**What you'll be able to do after this lesson**

- Group **consecutive** records with `itertools.groupby` and a key function.
- Explain when sorting first helps, and when it destroys the chronological runs you need.
- Build a small pipeline with `chain`, `starmap`, `partial`, `accumulate` and `reduce`.
- Tell a partial object, a closure and a curried function apart.
- Avoid the shared-iterator trap: consume each group before `groupby` moves on.

**Recall · 2 minutes** In Lesson 079, what did `print(next(g))` show for the fresh `desk` generator, and what did `g.send(3)` return? How is the value that `counter` **returned** different from the totals it yielded?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: runs or totals?

A branch sends two batches of return records, each a pair such as `("A", 2)`: a branch code and a copy count. Two people want different answers from the same records:

- The **shift supervisor** wants consecutive *runs* of work: "A delivered 2, then B delivered 4 in a row, then A came back with 4."
- **Finance** wants one total per branch for the day: "A 6, B 4."

Keep one fact about iterators in mind: an iterator can be read only once, so a second pass over the same object finds it empty. Today you'll build a pipeline of small operations on such iterators, and decide when sorting is helpful and when it would erase the supervisor's answer.

## 1 · Connect small operations

A **higher-order function** takes a function as an argument or returns one. The `itertools` and `functools` modules are full of them:

- `groupby(iterable, key=f)` walks the input once and yields pairs `(key, group)` for each run of **adjacent** items with the same `f(item)`. It never looks back, so a key that reappears later starts a new group.
- `chain(a, b)` yields everything from `a`, then everything from `b`, without building a combined list.
- `starmap(f, rows)` **unpacks** each row into separate arguments: for the row `("A", 2)` it calls `f("A", 2)`, not `f(("A", 2))`.
- `accumulate(values)` yields successive running results, using addition by default: `3, 1, 4` gives `3, 4, 8`.
- `reduce(f, values, initial)` folds everything into **one** result. With `add` and initial value `0`, `3, 1, 4` gives just `8`, and an empty input gives `0`. Without the initial value, an empty input raises `TypeError`.
- `itemgetter(0)` from `operator` makes a function that returns `row[0]`, a convenient key function.

To fix a setting ahead of time, you have three tools. A **closure** keeps a value from an enclosing scope (Pack 15). `partial(adjust, 0)` makes a **partial object** that remembers the first argument now and accepts the rest later: calling it with `("A", 2)` unpacked runs `adjust(0, "A", 2)`. **Currying** goes further, turning a three-argument function into a chain of one-argument calls: `adjust(0)("A")(2)`. Python doesn't curry automatically; `partial` binds some arguments in one step.

**Predict.**

```quiz
What group keys does `groupby` produce for the consecutive records `E, E, W, E`, without sorting?
* `E, W, E`
- `E, W`
- `E, E, W, E`
```

```quiz
`f = partial(adjust, 0)`, where `adjust(offset, branch, count)` takes three arguments. `starmap(f, [("B", 3)])` makes which call?
- `adjust(0, ("B", 3))`
* `adjust(0, "B", 3)`
- `adjust("B", 3, 0)`
```

## 2 · Read the run report

Predict the order of the keys and the running totals. The two batches meet in the middle of a run: `first` ends with B and `second` starts with B.

```python
from itertools import chain, groupby, starmap, accumulate
from functools import partial, reduce
from operator import add, itemgetter
def adjust(offset, branch, count):
    return branch, count + offset
first = [("A", 2), ("B", 1)]
second = [("B", 3), ("A", 4)]
rows = starmap(partial(adjust, 0), chain(first, second))
totals = []
for branch, group in groupby(rows, key=itemgetter(0)):
    amount = sum(n for _, n in group)
    totals.append(amount)
    print(branch, amount)
print(list(accumulate(totals)))
print(reduce(add, totals, 0))
print(list(rows))
```

`chain` joins the batches, so both B deliveries are **adjacent** and form one run, while A occurs in two separate runs. The three run totals are `A 2`, `B 4` and `A 4`. `accumulate` turns `[2, 4, 4]` into the running totals `[2, 6, 10]`. `reduce(add, totals, 0)` gives only the final `10`, and would give `0` for an empty day.

The last line prints `[]`. `rows` is a `starmap` iterator, and `groupby` already consumed it, so there's nothing left. Nothing in this pipeline built a list of the rows themselves: each record flowed through once.

**Predict.**

```quiz
For the numbers `3, 1, 4`, what do `list(accumulate(nums))` and `reduce(add, nums, 0)` give?
- `[3, 4, 8]` and `[0, 3, 4, 8]`
- `8` and `[3, 4, 8]`
* `[3, 4, 8]` and `8`
```

```quiz
In the code above, why does `print(list(rows))` show `[]`?
* `rows` is a one-pass iterator, and `groupby` already consumed every row
- `starmap` skips rows whose offset is 0
- `groupby` deletes items from `first` and `second`
```

## 3 · Avoid losing a group

Each `group` is not a list: it is a view onto the **same** source iterator that the outer `groupby` reads. When the outer loop advances to the next key, it skips past whatever is left of the previous group, and that group becomes empty. So:

- Consume a group **before** asking for the next key, as the `sum` above does.
- If you need the rows later, materialize the group **while it is current**: `(key, list(group))`.
- `list(groupby(...))` stores the keys correctly but leaves every saved group iterator **empty** in Python 3.12.

Now trace the same records after `sorted(rows, key=itemgetter(0))`. Sorting brings equal keys together, so `groupby` gives **one result per branch**: `A 6`, `B 4`. That's Finance's answer, but the supervisor's three runs are gone. Two more costs: `sorted` builds a full list of the data, and you must sort with the **same** key function you group by. If per-branch totals are all you need, a dictionary can aggregate unsorted input in one pass, keeping one total per distinct key.

**Predict.**

```quiz
`saved = list(groupby("AABA"))`. What does `[list(g) for k, g in saved]` give?
- `[['A', 'A'], ['B'], ['A']]`
* `[[], [], []]`
- `[['A', 'A', 'A'], ['B']]`
? The outer iterator moved past every group before it was read.
```

```quiz
The supervisor needs chronological runs of deliveries. Why would sorting by branch be a mistake?
- `groupby` raises an error on sorted input
- Sorting changes the copy counts
* Sorting merges separated runs of the same branch
? The run boundaries are lost.
```

## 4 · Worked example: runs, branch totals and a saved-group trap

The same four deliveries answer three questions: chronological runs, branch totals by sorting, and branch totals with a dictionary. The last two lines contrast saving group iterators with saving lists. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: runs, branch totals and a saved-group trap
from itertools import groupby
from operator import itemgetter

deliveries = [("E", 2), ("E", 1), ("W", 5), ("E", 4)]
branch = itemgetter(0)

runs = [(key, sum(n for _, n in group))
        for key, group in groupby(deliveries, key=branch)]
print("runs  ", runs)

ordered = sorted(deliveries, key=branch)
merged = [(key, sum(n for _, n in group))
          for key, group in groupby(ordered, key=branch)]
print("sorted", merged)

totals = {}
for key, n in deliveries:
    totals[key] = totals.get(key, 0) + n
print("dict  ", totals)

saved = list(groupby(deliveries, key=branch))
print("saved ", [(key, list(group)) for key, group in saved])
kept = [(key, list(group)) for key, group in groupby(deliveries, key=branch)]
print("kept  ", [(key, len(rows)) for key, rows in kept])
```

```output
runs   [('E', 3), ('W', 5), ('E', 4)]
sorted [('E', 7), ('W', 5)]
dict   {'E': 7, 'W': 5}
saved  [('E', []), ('W', []), ('E', [])]
kept   [('E', 2), ('W', 1), ('E', 1)]
```

The runs keep E's two visits apart. Sorting (stable, so E's rows keep their order) and the dictionary both give one total per branch, `E 7` and `W 5`, but the dictionary didn't need to sort or hold a sorted copy. The `saved` line shows three keys and three **empty** groups. The `kept` line called `list(group)` while each group was current, so every row survived. Here `deliveries` is a list, so `groupby` can read it again on each line; with a one-pass iterator, only the first pipeline would get any rows.

Now move `("W", 5)` to the end of the list and predict the `runs` and `sorted` lines.

## 5 · Pipelines on one card

**Predict.**

```quiz
How many chronological groups and how many distinct branches are there in the keys `A, B, A`?
* 3 groups and 2 branches
- 2 groups and 2 branches
- 3 groups and 3 branches
```

| Tool | Gives you | Watch out for |
|---|---|---|
| `groupby(it, key=f)` | runs of adjacent equal keys | consume each group before the next |
| `sorted(it, key=f)` | equal keys together | builds a list; erases chronology |
| `chain(a, b)` | `a` then `b`, lazily | runs can join across the boundary |
| `starmap(f, rows)` | `f(*row)` for each row | one-pass iterator |
| `partial(f, x)` | `f` with `x` bound first | binds now, rest later |
| `accumulate` / `reduce` | running results / one result | `reduce` needs an initial value for empty input |

The rule for the day: **decide first whether the question is about runs or about totals. `groupby` only groups neighbours, so sort only when chronology doesn't matter, and consume each group while it is current.**

**Independent practice** Rebuild the Section 2 pipeline with `partial(adjust, 1)`, and decide whether the adjustment applies once per delivery or once per run (predict `A 3`, `B 6`, `A 5` or something else, then check). Write a plain `for` loop that computes the same run totals without `groupby`. Compare both versions on an empty batch and on a branch that returns after an interruption, and explain which version makes the business rule easier to review.

## 6 · Exit ticket

In two or three sentences: **For the keys A, B, A, give the number of chronological groups and the number of distinct branches. Explain why caching three unconsumed group iterators in a list is unreliable.** Save your answer to `submissions/lesson_080_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [`itertools.groupby`](https://docs.python.org/3.12/library/itertools.html#itertools.groupby) in the standard library documentation. Read the paragraph about the returned group sharing the underlying iterable, and the advice to sort with the same key function. Pairs with Sections 1 and 3.

**Coming up:** HW-030, the batch checkpoint generator, is due **{date:homework-HW-030}, 11:59 p.m. CT**. On {date:class-L081}, finish the pack with [Lesson 081: measure reuse and eviction](class_081.html).

Python 3.12 · itertools.groupby | https://docs.python.org/3.12/library/itertools.html#itertools.groupby
