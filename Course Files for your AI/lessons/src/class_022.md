---
format: deep
prereq: Lesson 013 (aliases, and changing a list through a second name), Lesson 020 (binary search needs sorted data) and Lesson 017 (list comprehensions).
recall-answer: It goes up by just **one**. Every probe halves the remaining candidates, so doubling the catalog adds only one more halving before the range is empty: 1,000 IDs need at most 10 probes, 2,000 need at most 11. A linear miss would double instead.
recall-check: ["\\b(one|1|a single)\\b|by one"]
---
**What you'll be able to do after this lesson**

- Make a sorted **copy** with `sorted()` and keep the arrival log intact.
- Reorder a list **in place** with `.sort()`, and predict that it returns `None`.
- Spot the `ids = ids.sort()` bug and explain what the name loses.
- Decide what "ascending" means for text and for numbers, and ask for descending order with `reverse=True`.
- Explain why a position found in a sorted view belongs to that view only.

**Recall · 2 minutes** In Lesson 021, a sorted catalog doubles in size. How does binary search's worst-case probe count change, and why?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: keep the arrival log

Meridian Library receives reservation IDs in this order: 42, 17, 31, 17. A clerk needs an ordered copy for lookups. A supervisor needs the arrival sequence to investigate the duplicate. If you want the **first** occurrence of 17, which index should a lookup return in each view?

In the arrival log the answer is 1; in an ordered copy, `17, 17, 31, 42`, it's 0. Lesson 020's binary search needs sorted data, but sorting the log itself would destroy the order the supervisor needs. Today you'll choose between two sorting operations, predict what each one returns, and keep the arrival log intact. Recall from Pack 5 what happened when you changed a list through a second name: it matters again today.

## 1 · Ask for a separate ordering

```python
arrivals = [42, 17, 31, 17]
by_id = sorted(arrivals)
print(arrivals)
print(by_id)
by_id.append(50)
print(len(arrivals), len(by_id))
```

The built-in function `sorted` reads a list and **returns a new list** in ascending order. The first print still starts with 42: the arrival log is untouched. The second starts with two copies of 17, because sorting **keeps duplicates**. Converting to a set first would hide exactly the duplicate the supervisor is investigating.

The new list is an ordinary list. Appending 50 to it changes only its own length, so the lengths are 4 and 5. Like a `.copy()`, the new outer list still refers to the original elements, so sorting alone wouldn't protect lists stored *inside* a list from later edits.

**Predict.**

```quiz
After `by_id = sorted(arrivals)`, what does `print(arrivals)` show?
- `[17, 17, 31, 42]`
- `None`
* `[42, 17, 31, 17]`, unchanged
```

```quiz
What does `sorted([3, 1, 3])` return?
* `[1, 3, 3]`
- `[1, 3]`
- `None`
```

## 2 · Reorder the list itself

```python
cart = [42, 17, 31]
alias = cart
result = cart.sort()
print(result)
print(alias)
print(cart)
```

The list method `.sort()` changes the order **inside the existing list** and returns `None`. Both names still refer to that one list, so `alias` and `cart` both show `[17, 31, 42]`, and `result` holds `None`. "In place" describes *which list changes*; the sorting itself may still use temporary working memory.

Here is the classic bug. Write `cart = cart.sort()` and the list does get sorted, but then the name `cart` is rebound to the `None` that `.sort()` returned. `alias` still shows the sorted list. `cart` is no longer a list at all, so `len(cart)` or `cart[0]` would raise `TypeError`.

**Predict.**

```quiz
What does `print([3, 1, 2].sort())` print?
- `[1, 2, 3]`
* `None`
- `[3, 1, 2]`
```

```quiz
`alias` and `cart` name the same list, and then the program runs `cart = cart.sort()`. What does `print(alias)` show?
- `None`
- The original, unsorted order
* The sorted list
? The sort happened before `cart` was rebound to `None`.
```

## 3 · Decide what ascending means

```python
labels = ["20", "3", "11"]
print(sorted(labels))
numbers = [int(label) for label in labels]
print(sorted(numbers, reverse=True))
```

Strings compare character by character, from the left. The first characters are `"2"`, `"3"` and `"1"`, so the text order is `['11', '20', '3']`, even though 3 is the smallest number. The second view converts the labels with a comprehension, then asks for descending order with the **named argument** `reverse=True`: the largest number comes first, `[20, 11, 3]`.

Before converting, decide what the labels *mean*. `"02"` and `"2"` are different text but the same number. If leading zeros carry meaning, as in a shelf code, converting the labels would erase a real distinction.

**Predict.**

```quiz
What does `sorted(["9", "10", "100"])` return?
* `['10', '100', '9']`
- `['9', '10', '100']`
- `['100', '10', '9']`
```

```quiz
What does `sorted([4, 10, 7], reverse=True)` return?
- `[4, 7, 10]`
* `[10, 7, 4]`
- `[7, 10, 4]`
```

```quiz
Do `int("02")` and `int("2")` give the same value?
- No, `int("02")` raises `ValueError`
- No, `int("02")` keeps its zero
* Yes, both are `2`
? The leading zero is lost.
```

## 4 · Worked example: one log, three views

The clerk and the supervisor each look up the first 17, in their own view. The last two lines repeat the `x = x.sort()` bug on a copy. Predict every line, then press **Show example output**.

```runbox
# Worked example: the same ID has a different position in each view
def first_position(ids, target):
    for i in range(len(ids)):
        if ids[i] == target:
            return i
    return -1

arrivals = [42, 17, 31, 17]
by_id = sorted(arrivals)
high_first = sorted(arrivals, reverse=True)
print(by_id, first_position(by_id, 17))
print(high_first, first_position(high_first, 17))
print(arrivals, first_position(arrivals, 17))

broken = arrivals.copy()
broken = broken.sort()
print(broken)
```

```output
[17, 17, 31, 42] 0
[42, 31, 17, 17] 2
[42, 17, 31, 17] 1
None
```

Read the three positions: 0, 2 and 1. Each one is correct, **for its own view**. A position found by binary search in the sorted copy identifies a place in that copy only; to report where 17 first arrived, search the arrival log. The last line is the bug: the copy was sorted, and then its only name was rebound to `None`.

Now replace the `by_id` line with two lines, `arrivals.sort()` and then `by_id = arrivals`, and predict all four lines before you run it. Which question can the supervisor no longer answer?

## 5 · Choose the operation

| Job | Write | What comes back | The original list |
|---|---|---|---|
| an ordered copy, log kept | `by_id = sorted(ids)` | a new list | unchanged |
| reorder the list itself | `ids.sort()` | `None` | reordered |
| largest first | add `reverse=True` to either | as above | as above |
| the bug | `ids = ids.sort()` | `None`, now named `ids` | sorted, but no longer reachable through `ids` |

**Predict.**

```quiz
A supervisor still needs the arrival order, and a clerk wants an ordered list for binary search. Which line fits?
* `by_id = sorted(arrivals)`
- `arrivals.sort()`
- `by_id = arrivals.sort()`
```

The rule for the day: **`sorted()` makes a new list; `.sort()` changes the list and returns `None`. Never assign the result of `.sort()`.**

**Independent practice** Write a function that accepts a list of integer IDs and returns a pair: an ascending view and a descending view. The caller must keep the original arrival order. Predict, then check, both views for an empty list, two equal values and a list that's already in order. Take a copy of the original before the call and compare it afterwards. Then append a value to one returned view: which lists should change?

## 6 · Exit ticket

In two or three sentences: **Describe one case where you'd choose `.sort()` and one where you'd choose `sorted()`. Explain the bug in `ids = ids.sort()`.** Save your answer to `submissions/lesson_022_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **Sorting Basics** in the Python Sorting HOWTO at [docs.python.org/3/howto/sorting.html](https://docs.python.org/3/howto/sorting.html#sorting-basics). It shows `sorted()` and `.sort()` side by side. Pairs with Sections 1 and 2.

**Coming up:** HW-011 (two views of one queue) is due **{date:homework-HW-011}, 11:59 p.m. CT**. On {date:class-L023}, continue with [Lesson 023: key functions and stable ties](class_023.html).

Python Sorting HOWTO · Sorting Basics | https://docs.python.org/3/howto/sorting.html#sorting-basics
