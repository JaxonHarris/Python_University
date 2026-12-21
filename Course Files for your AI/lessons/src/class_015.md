---
format: deep
recall-answer: A list keeps **every** item in arrival order, repeats included. Each `records.append(...)` adds a new record, and nothing checks whether an equal one is already there.
recall-check: ["repeat|duplicat|\\bevery\\b|\\bboth\\b|twice|order|\\bkeeps?\\b|append"]
prereq: Lesson 014 (tuples, unpacking, lists of `(book, branch)` records), Lesson 013 (copies and aliases) and Pack 3 (lists, loops and dictionaries).
---
**What you'll be able to do after this lesson**

- Build a **set** from a list and explain why its length can be smaller.
- Test membership with `in` and add to a set with `.add()`, and say why adding a repeat changes nothing.
- Compare two groups of IDs with `&` (in both) and `-` (in one but not the other), and pick the **direction** of a difference on purpose.
- Explain why a set has **no guaranteed order**, and keep a stable display with a list beside a set.
- Decide when to keep the original event list instead of, or as well as, a set.

**Recall · 2 minutes** In Lesson 014, why did the list of `(book, branch)` records keep both scans of `T4`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: events or books?

Tonight's return bin has scans for `B2`, `B2` and `B7`. Two questions sound alike and have different answers:

- **How many scans were recorded?** Three. Every event counts, and that's what the desk's workload report needs.
- **How many different books came back?** Two. That's what the shelving team needs, since `B2` goes back on the shelf once.

All week you have kept every event in a **list**, because lists keep order and repeats. Tonight you add the tool for the second question: a **set**, which keeps each value **once**. By the end of class you'll reconcile the bin against the list of books the branch expected back, which is the heart of the Pack 5 lab.

## 1 · A set keeps each value once

```python
scans = ["B2", "B2", "B7"]
seen = set(scans)
print(len(scans), len(seen))
print("B8" in seen)
seen.add("B8")
seen.add("B8")
print(len(seen))
```

`set(scans)` builds a new set holding the **distinct** values of the list: one `B2` and one `B7`. The first print shows `3 2`, three events and two books. `"B8" in seen` asks a yes/no membership question and prints `False`. `.add("B8")` puts `B8` in the set. The second `.add("B8")` finds it already there and changes nothing, so the size is `3`. The original `scans` list is untouched; it still records three events.

Two spellings to memorise. An **empty set** is `set()`, because `{}` makes an empty *dictionary* (Pack 3). A set with values can use braces: `{"B2", "B7"}`.

What can go in a set? Values that can't change: strings, numbers, and tuples of those. A list can't be a set element (Python says it is **unhashable**), because a value that could change after it was filed would break the set's bookkeeping. That's another reason Lesson 014's tuples matter: `("T4", "West")` *can* go in a set.

**Predict.**

```quiz
`log = ["T", "T", "S", "T"]`. What is `len(set(log))`?
- `4`
- `1`
* `2`
```

```quiz
`s = {"A1"}`, then `s.add("A1")`, then `s.add("A2")`. What is `len(s)`?
* `2`
- `3`
- `1`
```

```quiz
What does `type({})` give you?
- An empty set
* An empty dictionary
- An error
? Write `set()` for an empty set.
```

## 2 · Compare two groups

The branch has a list of books it **expected** back tonight. The desk has the books it **observed** in the bin. Two operators answer the reconciliation questions:

```python
expected = {"B2", "B5", "B7"}
observed = {"B2", "B7", "Z1"}
print(len(expected & observed))
print(expected - observed)
print(observed - expected)
```

`&` is **intersection**: values in **both** sets. `B2` and `B7` match, so the length is `2`. `-` is **difference**: start with the **left** set and remove anything that appears on the right. `expected - observed` is `{'B5'}`, a book that was expected but never scanned, which is the one to chase. `observed - expected` is `{'Z1'}`, a book that turned up without being expected, perhaps one from another branch.

Read the difference aloud as "**in the left, not in the right**". Swapping the two sets around changes the question, so decide which question you're asking *before* you type.

| Code | Reads as | Tonight it means |
|---|---|---|
| `expected & observed` | in both | returned as planned |
| `expected - observed` | expected, not observed | missing: follow up |
| `observed - expected` | observed, not expected | unexpected: check the label |

**Predict.**

```quiz
`expected = {"A", "B", "C"}`, `seen = {"B", "D"}`. What is `expected - seen`?
- `{'D'}`
- `{'B'}`
* `{'A', 'C'}` (in some order)
```

```quiz
Same sets. Which expression finds books that turned up but weren't on the list?
* `seen - expected`
- `expected - seen`
- `expected & seen`
```

## 3 · No guaranteed order

A set tracks **whether** a value is present, not **when** it arrived. Its display order is not guaranteed: two sets with the same members are equal however they print, and the order you see may differ between runs or Python versions. So compare sets with `==`, `in` and `len`, never by their position. Sets also have no indexes, so `seen[0]` is a `TypeError`.

That's a problem when the manager wants to see the books **in the order they first arrived**. The fix is to keep **two collections side by side**: a set to answer "have I seen this?" and a list to remember the order.

```python
scans = ["K8", "J1", "K8", "C3"]
seen = set()
first_arrivals = []
for book in scans:
    if book not in seen:
        first_arrivals.append(book)
        seen.add(book)
print(first_arrivals)
```

Trace two columns, `seen` and `first_arrivals`, after every pass. On the first `K8` the condition is true, so both collections grow. On the second `K8` it's false and **neither** changes. The output is `['K8', 'J1', 'C3']`, in arrival order with each book once. Writing `list(set(scans))` instead would give the same three books with **no promise about order**.

**Predict.**

```quiz
In the program above, how many times does `first_arrivals.append` run?
- 4, once per scan
* 3, once per distinct book
- 1
```

```quiz
A colleague prints `list(set(scans))` to show first arrivals. What's wrong?
- It drops a book
- `list()` can't take a set
* The set may put the books in any order
? Arrival order is lost.
```

## 4 · Worked example: reconcile North's bin

Here is the reconciliation as one function. It takes North's expected set and the full list of `(book, branch)` records from Lesson 014, ignores other branches, and returns three answers. It prints each answer with `len` and membership so the output never depends on set order. Predict the five lines, then press **Show example output**.

```runbox
# Worked example: reconcile one branch at the Meridian return desk
# Agreement: every record is (book, branch).
def reconcile(records, branch, expected):
    events = 0
    observed = set()
    for book, where in records:
        if where == branch:
            events = events + 1
            observed.add(book)
    missing = expected - observed
    unexpected = observed - expected
    return events, missing, unexpected

expected = {"P4", "P9", "P2"}
records = [("P9", "North"), ("P2", "South"), ("P9", "North"),
           ("Q1", "North"), ("P4", "North")]
events, missing, unexpected = reconcile(records, "North", expected)
print(events)
print(len(missing), "P2" in missing)
print(len(unexpected), "Q1" in unexpected)
print(len(expected), len(records))
print(missing == {"P2"})
```

```output
4
1 True
1 True
3 5
True
```

Trace it. Four records belong to North, so `events` is `4`; the repeated `P9` counts as an event. The `observed` set holds `P9`, `Q1` and `P4`, with `P9` only once. `P2` was expected at North but only scanned at **South**, so it's **missing** at North. `Q1` turned up but wasn't expected. The function returns a **tuple of three results**, and the caller unpacks it in one line (Lesson 014). The fourth print proves both inputs are unchanged. The last print compares sets with `==`, the order-free way.

Now break it. Change `observed.add(book)` to `observed = {book}` and predict again. Each pass now *replaces* the set instead of adding to it (a rebinding, not a mutation, as in Lesson 013), so only the last North book survives.

## 5 · Which collection when?

| You need to... | Use | Because |
|---|---|---|
| keep every event, in order | list | keeps repeats and order |
| keep one record's fields together | tuple | fixed shape, unpackable |
| count distinct values | `len(set(items))` | repeats collapse |
| ask "have I seen this?" many times | set + `in` | built for membership |
| compare two groups | `&`, `-` on sets | reads like the question |
| show distinct values in arrival order | list **and** set together | set checks, list remembers order |

The pack in one line: **lists keep order, tuples keep a record together, sets answer "is it in there?"** Keep the original list even after you build a set from it. Questions like "how many scans?", "what came first?" and "which book was scanned twice?" need the events, and a set has already thrown that information away.

**Independent practice** Write `missing(expected, scans)` that takes a set of expected IDs and a list of scan events and returns the set of expected IDs never scanned. Leave both inputs unchanged. Test it with no scans, with a repeated valid scan, and with a scan of an unexpected ID. Then write one more line that counts **unexpected distinct** books without counting the same book twice.

## 6 · Exit ticket

In two or three sentences: **Give a pair of sets for which reversing the difference changes the result, and say what each direction means at the return desk. Describe one question you can answer from the original event list that the set alone cannot.** Save your answer to `submissions/lesson_015_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): from the Python tutorial, **5.4 Sets** at [docs.python.org/3/tutorial/datastructures.html](https://docs.python.org/3/tutorial/datastructures.html#sets). Note the empty-set warning and the four operators `-`, `|`, `&` and `^`. Pairs with Sections 1 and 2.

**Coming up:** HW-008 is due **{date:homework-HW-008}, 11:59 p.m. CT**; task 3 is tonight's distinct count. The Pack 5 lab, a full inventory reconciliation like Section 4, and the Pack 5 quiz are on **{date:lab-Week-5}**. Pack 6 starts {date:class-L016} with [Lesson 016: totals by key](../week_06/class_016.html).

Python Tutorial · Sets | https://docs.python.org/3/tutorial/datastructures.html#sets
