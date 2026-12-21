---
format: deep
prereq: Lesson 016 (totals by key with `.get()`), Lesson 014 (unpacking pairs in a `for` line) and Lesson 007 (building a list with `.append()`).
recall-answer: It returns the default, `0`, because the branch isn't a key yet. That lets the first batch start from zero instead of raising `KeyError`.
recall-check: ["\\b0\\b|zero|default|keyerror|missing|not (a key|there|in)"]
---
**What you'll be able to do after this lesson**

- Translate a filtering loop into a **list comprehension** and back again.
- Read a comprehension in the order Python runs it: the **`for`** clause, then the **`if`** filter, then the **expression** at the front.
- Build a **dictionary comprehension** from pairs or from `.items()`, and filter it.
- Explain why a dictionary comprehension over repeated keys **replaces** values instead of adding them.
- Decide when a plain loop is clearer than a one-line expression.

**Recall · 2 minutes** In Lesson 016, what does `totals.get(branch, 0)` return the first time a branch appears, and why does the accumulation loop need that?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: choose the output shape

The Meridian manager wants two things from today's delivery log: a **list of every large delivery**, and a **lookup of weekly totals** by branch. Recall what happens when two entries share a dictionary key. Which of the two reports needs repeated branch names, and which must not have them?

You already know how to build both with loops. Many loops in this course have the same three-part shape: **visit** each item, **keep** some of them, **transform** each kept item into the value you want. Python has a compact form for exactly that shape, the **comprehension**. Today you'll learn to read it, write it, and recognise when a loop is still the better choice.

## 1 · Begin with a loop you can trace

```python
rows = [("Bay", 6), ("Pine", 4), ("Bay", 8)]
large = []
for site, count in rows:
    if count >= 6:
        large.append(site)
print(large)
```

Name the three decisions. **Visit**: the loop takes the pairs in arrival order and unpacks each one. **Keep**: the condition keeps deliveries of at least six loans. **Transform**: the append keeps only the *name* from each qualifying pair. The output is `['Bay', 'Bay']`. Bay appears twice because two different batches qualified, and that's correct for a list of deliveries.

If you wanted only distinct names, you could convert the result to a set (Lesson 015). That would answer a different question, *which branches had a large delivery?*, and it would lose the arrival order and the repeat.

**Predict.**

```quiz
Change the condition to `count > 6`. What does `large` hold?
- `['Bay', 'Bay']`
* `['Bay']`
- `[]`
? Only the 8 qualifies.
```

```quiz
What does `set(['Bay', 'Bay'])` lose compared with the list?
- Nothing; both hold Bay
- The branch name
* The repeat (how many large deliveries) and the arrival order
```

## 2 · Read the middle first

```python
rows = [("Bay", 6), ("Pine", 4), ("Bay", 8)]
large = [site for site, count in rows if count >= 6]
print(large)
print([count * 2 for site, count in rows])
```

A **list comprehension** builds a new list in one **expression** (a piece of code that works out to a value, like `2 + 3` or `name.upper()`). Read it in the order Python runs it, not left to right:

1. The **`for` clause**, `for site, count in rows`: what one pass gives you. It's the same as the loop's header.
2. The optional **`if` clause**, `if count >= 6`: the filter. Rows that fail it are skipped.
3. The **expression at the front**, `site`: what goes into the new list for each row that passed.

So the first line is the Section 1 loop in one line, and prints `['Bay', 'Bay']`. The second comprehension has no filter; it doubles every quantity and prints `[12, 8, 16]`. Neither one changes `rows`: a comprehension always builds a **new** list.

To keep both fields of each qualifying row, make the front expression a tuple: `[(site, count) for site, count in rows if count >= 6]` gives `[('Bay', 6), ('Bay', 8)]`. The parentheses are required. Without them, Python can't tell where the expression ends, and it reports a `SyntaxError`.

**Predict.**

```quiz
With the same `rows`, what is `[count + 1 for site, count in rows if count < 6]`?
* `[5]`
- `[7, 5, 9]`
- `[4]`
```

```quiz
When does the expression at the front of a comprehension run?
- For every row, before the filter decides
* Only for rows that pass the `if` clause
- Once, after the loop finishes
```

```quiz
What happens with `[site, count for site, count in rows]`?
- A list of pairs
- A flat list of names and numbers
* `SyntaxError`
? The pair needs parentheses.
```

## 3 · Dictionary comprehensions and replacement

```python
rows = [("Bay", 6), ("Pine", 4), ("Bay", 8)]
latest = {site: count for site, count in rows}
totals = {"Bay": 14, "Pine": 4}
busy = {site: n for site, n in totals.items() if n >= 10}
print(latest)
print(busy)
```

Curly braces with a **colon** make a dictionary comprehension: the part before the colon is the key, the part after is the value. The first one looks like a summary, but it isn't. Each pass **assigns** `count` to the key, so Bay's second delivery replaces its first. `latest` is `{'Bay': 8, 'Pine': 4}`: the *last* delivery per branch, never a sum. To add quantities you still need Lesson 016's `.get(..., 0) + count` loop.

The second comprehension starts from totals already calculated by that method. Its keys are unique, so there's nothing to lose, and the filter keeps the branches that meet the threshold: `{'Bay': 14}`. This is where dictionary comprehensions shine: **reshaping or filtering a dictionary you already have.**

Change Pine's delivery to 12. Before running, decide which other line you must update to keep this demonstration consistent. (The hard-coded `totals`.) In a working report, compute totals from the source rows instead of keeping a second copy by hand.

**Predict.**

```quiz
What is `{s: c for s, c in [("A", 1), ("A", 2)]}`?
* `{'A': 2}`
- `{'A': 3}`
- `{'A': 1}`
? The second pair replaces the first.
```

```quiz
With `totals = {"Bay": 14, "Pine": 4}`, what is `{s: n for s, n in totals.items() if n >= 4}`?
- `{'Bay': 14}`
* `{'Bay': 14, 'Pine': 4}`
- `['Bay', 'Pine']`
```

## 4 · Worked example: three views of one log

Here is one delivery log turned into three outputs, with a delivery exactly at the cutoff of five. The program checks the comprehension against the loop it replaces. Predict the four lines, then press **Show example output**.

```runbox
# Worked example: three views of one Meridian delivery log
rows = [("Bay", 6), ("Pine", 4), ("Bay", 8), ("Oak", 5)]

small_loop = []
for site, count in rows:
    if count < 5:
        small_loop.append(count)
small = [count for site, count in rows if count < 5]
print(small, small == small_loop)

totals = {}
for site, count in rows:
    totals[site] = totals.get(site, 0) + count
print(totals)

busy = {site: n for site, n in totals.items() if n >= 10}
print(busy)
latest = {site: count for site, count in rows}
print(latest)
```

```output
[4] True
{'Bay': 14, 'Pine': 4, 'Oak': 5}
{'Bay': 14}
{'Bay': 8, 'Pine': 4, 'Oak': 5}
```

Trace it. Oak's 5 is **at** the cutoff, and `5 < 5` is false, so only Pine's 4 is small. The `==` comparison proves the comprehension and the loop agree, a good habit whenever you rewrite one as the other. The totals use a **loop**, because each pass must read the current total before updating it. `busy` filters those totals. And `latest` shows the trap from Section 3: Bay's 8 is the last delivery, not its total of 14.

Now break it. Replace the totals loop with `totals = {site: count for site, count in rows}` and predict again. Nothing crashes, but Bay drops to 8 and `busy` becomes empty. A wrong summary that looks reasonable is the most dangerous kind.

## 5 · Loop or comprehension?

| Job | Best form | Why |
|---|---|---|
| keep some items, transform each | list comprehension | one job, reads in one line |
| reshape or filter an existing dictionary | dictionary comprehension | keys already unique |
| total or count by key | loop with `.get(k, 0)` | each pass reads the running value |
| several updates per pass (totals **and** rejects) | loop | one expression can't do two jobs clearly |
| you can't say what it does in one sentence | loop | readability first |

Read every comprehension **for, then if, then the front.** If the sentence you get is clumsy, write the loop.

**Independent practice** Make four synthetic delivery records, including one exactly at a cutoff of five. Write both a loop and a list comprehension that return the quantities **below** five, keeping duplicates, and compare them with `==`. Then write a dictionary comprehension that keeps only **positive** totals from an existing dictionary; include a zero to test the filter.

## 6 · Exit ticket

In two or three sentences: **Identify the output expression, the iteration and the filter in one list comprehension you wrote today. Explain why a dictionary comprehension over raw branch rows can give a different answer from a sum by branch.** Save your answer to `submissions/lesson_017_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): from the Python tutorial, **5.1.3 List Comprehensions** at [docs.python.org/3/tutorial/datastructures.html](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions), and the dictionary comprehension example in **5.5 Dictionaries**. Pairs with Sections 2 and 3.

**Coming up:** HW-009 is due **{date:homework-HW-009}, 11:59 p.m. CT**; tasks 2 and 3 use today's comprehensions. On {date:class-L018}, finish the pack with [Lesson 018: validated file reports](class_018.html).

Python Tutorial · List Comprehensions | https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions
