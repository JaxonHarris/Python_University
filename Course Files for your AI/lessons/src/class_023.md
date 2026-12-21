---
format: deep
prereq: Lesson 022 (`sorted()` versus `.sort()`, and `reverse=True`), Lesson 014 (tuples and unpacking) and Lesson 012 (functions that return a value).
recall-answer: `.sort()` reorders the list in place and returns `None`. Assigning that result rebinds `ids` to `None`, so the sorted list is lost through that name, and `len(ids)` or `ids[0]` then fails.
recall-check: ["none"]
---
**What you'll be able to do after this lesson**

- Pass a named **key function** to `sorted()` and predict the order it produces.
- Tell **passing** a function, `key=waiting_days`, apart from **calling** it, `waiting_days(row)`.
- Explain **stability**: records with equal keys keep their input order, even with `reverse=True`.
- Use a **tuple key** to break ties with a second field, and say when that changes the service rule.
- Build a test whose ties would expose a wrong tie rule.

**Recall · 2 minutes** In Lesson 022, what does `ids.sort()` return, and why is `ids = ids.sort()` a bug?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: set a tie rule

Meridian Library holds arrive as pairs: a reservation ID and its waiting days. The desk serves longer waits first. For equal waits, it keeps arrival order. Imagine Z9 arrived before A1 and both waited six days. Which one should appear first?

Z9 should, because it arrived first. But sorting the pairs directly compares the IDs first, and `sorted([("Z9", 6), ("A1", 6)])` puts A1 ahead. Today you'll choose exactly which value a sort compares, predict how tied records come out, and decide when a second field should break a tie.

## 1 · Choose the comparison value

```python
def waiting_days(record):
    ticket, days = record
    return days
holds = [("Z9", 6), ("M4", 2), ("A1", 6)]
print(waiting_days(holds[0]))
print(sorted(holds, key=waiting_days))
```

The first print calls the function on one pair and displays 6. The second passes the **function itself** as the key. `sorted` calls it once per record to get each comparison value, then returns the **complete records** in that order, so the ticket labels travel with their waiting times: `[('M4', 2), ('Z9', 6), ('A1', 6)]`.

Notice there are no parentheses after `waiting_days` in `key=waiting_days`. Writing `key=waiting_days()` would call the function immediately, with no record, and raise `TypeError` before any sorting starts. A built-in function can be a key too: `sorted(["20", "3"], key=int)` compares the numbers but keeps the original text, returning `['3', '20']`. A key function must **return** its comparison value. One that only prints it returns `None` for every record, and `sorted` can't compare `None` with `None`.

**Predict.**

```quiz
What does `waiting_days(("B2", 4))` return?
- `("B2", 4)`
* `4`
- `"B2"`
```

```quiz
What happens with `sorted(holds, key=waiting_days())`?
- The same result as `key=waiting_days`
- The list comes back unsorted
* `TypeError`
? The function is called right away, with no record.
```

```quiz
What does `sorted(["20", "3", "100"], key=int)` return?
* `['3', '20', '100']`
- `[3, 20, 100]`
- `['100', '20', '3']`
```

## 2 · Respect arrival order

```python
def age(row):
    return row[1]
queue = [("Z9", 6), ("M4", 2), ("A1", 6)]
ranked = sorted(queue, key=age, reverse=True)
print(ranked)
print(queue)
```

The two six-day requests now lead the list, and Z9 is still ahead of A1. Python's sorting is **stable**: records with equal keys keep their relative input order. Descending order, with `reverse=True`, preserves ties as well. And because this is `sorted`, the original `queue` is still in arrival order for the supervisor.

Stability keeps only the order the input already has. If an earlier step had sorted the queue by ticket label, A1 would come before Z9 in the input, and a stable sort would faithfully keep that wrong order. A list that has lost its arrival order can't get it back from a sort.

**Predict.**

```quiz
Swap Z9 and A1 in the input: `queue = [("A1", 6), ("M4", 2), ("Z9", 6)]`. What is `ranked` now?
- `[('Z9', 6), ('A1', 6), ('M4', 2)]`
* `[('A1', 6), ('Z9', 6), ('M4', 2)]`
- `[('M4', 2), ('A1', 6), ('Z9', 6)]`
```

```quiz
What does it mean that Python's sort is stable?
- The original list is never changed
- The same input always takes the same time to sort
* Records with equal keys keep their relative input order
```

## 3 · When a second field matters

```python
def by_branch_then_id(row):
    ticket, branch = row
    return branch, ticket
items = [("Z9", "Bay"), ("M4", "Hill"), ("A1", "Bay")]
print(sorted(items, key=by_branch_then_id))
```

The key returns a **tuple**, and Python compares tuples from left to right: branch names first, ticket labels only when the branches are equal. Both Bay records come before Hill. Within Bay, A1 comes before Z9, because the complete keys now differ: `("Bay", "A1")` is less than `("Bay", "Z9")`.

That's the right rule for a shelf list. It would be the **wrong** rule for the service desk, where equal waits must stay in arrival order: putting the ticket into the key would reorder them by label. Try returning only the branch. Then the two Bay records tie, and stability keeps Z9 first, as in the input.

**Predict.**

```quiz
If `by_branch_then_id` returned only `branch`, what would the sort give?
* `[('Z9', 'Bay'), ('A1', 'Bay'), ('M4', 'Hill')]`
- `[('A1', 'Bay'), ('Z9', 'Bay'), ('M4', 'Hill')]`
- `[('M4', 'Hill'), ('Z9', 'Bay'), ('A1', 'Bay')]`
```

```quiz
Which is smaller, `("Bay", "Z9")` or `("Hill", "A1")`?
- `("Hill", "A1")`, because `"A1"` comes first
* `("Bay", "Z9")`: the first fields already differ, so the second is never compared
- Neither; they tie
```

## 4 · Worked example: only ties expose a tie rule

Two key functions sort the same two tests, longest wait first. One keeps the desk's rule; the other adds the ticket to the key. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: a test without ties can't catch a wrong tie rule
def days_only(row):
    ticket, days = row
    return days

def days_then_ticket(row):
    ticket, days = row
    return days, ticket

distinct = [("K3", 1), ("B7", 4), ("R2", 2)]
tied = [("Z9", 6), ("M4", 2), ("A1", 6), ("C5", 6)]
for rows in [distinct, tied]:
    print("by days     ", sorted(rows, key=days_only, reverse=True))
    print("days, ticket", sorted(rows, key=days_then_ticket, reverse=True))
```

```output
by days      [('B7', 4), ('R2', 2), ('K3', 1)]
days, ticket [('B7', 4), ('R2', 2), ('K3', 1)]
by days      [('Z9', 6), ('A1', 6), ('C5', 6), ('M4', 2)]
days, ticket [('Z9', 6), ('C5', 6), ('A1', 6), ('M4', 2)]
```

On the distinct test both keys agree, so a test like that can't tell a right tie rule from a wrong one. The tied test separates them. With the ticket in the key, the six-day requests come out Z9, C5, A1: reverse label order, because `reverse=True` reverses the whole key. The arrival order was Z9, A1, C5, and only the days-only key keeps it.

Now predict what changes if you remove `reverse=True` from both lines, then run it to check.

## 5 · Key functions on one card

| You want | Write | Ties come out |
|---|---|---|
| longest wait first, ties in arrival order | `sorted(rows, key=waiting_days, reverse=True)` | in input order, because the sort is stable |
| numeric order, original text kept | `sorted(labels, key=int)` | in input order |
| a shelf list: branch, then ticket | a key that returns `branch, ticket` | by ticket within each branch |
| the bug | `key=waiting_days()` | `TypeError` before any sorting |

The rule for the day: **pass the function, don't call it. The key decides what's compared; stability decides the ties.**

**Independent practice** Write a function that returns requests in descending order of boxes requested. Each record holds a ticket, a branch and a box count. Use a separate named key function, keep tied requests in arrival order, and leave the input unchanged. Build a test where three records tie and their ticket labels arrive in reverse alphabetical order, then add a fourth record with a higher count. Predict the ticket sequence and check it. Why would a test with only distinct box counts miss a wrong tie rule?

## 6 · Exit ticket

In two or three sentences: **Explain the difference between passing a function and calling it. Give a pair of tied records for which adding the ticket label to the key changes the outcome.** Save your answer to `submissions/lesson_023_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **Sort Stability and Complex Sorts** in the Python Sorting HOWTO at [docs.python.org/3/howto/sorting.html](https://docs.python.org/3/howto/sorting.html#sort-stability-and-complex-sorts). Its first example shows equal keys keeping their original order. Pairs with Sections 2 and 3.

**Coming up:** HW-011 is due **{date:homework-HW-011}, 11:59 p.m. CT**; tasks 1 and 2 use today's key function and stable order. On {date:class-L024}, finish the pack with [Lesson 024: recursion and prefix totals](class_024.html).

Python Sorting HOWTO · Sort Stability and Complex Sorts | https://docs.python.org/3/howto/sorting.html#sort-stability-and-complex-sorts
