---
format: deep
prereq: Lesson 090 (budgeting for service visibility), Lesson 035 (repeatable tests) and Lesson 030 (raising and catching exceptions).
recall-answer: `detail()` ran **zero** times, so `len(work)` printed `0`: the logger was at INFO, so `isEnabledFor(logging.DEBUG)` was false and the guarded line never ran. Without the guard, `detail()` would run **once** anyway, because Python **evaluates arguments before** it calls `log.debug`, even though the message is then discarded.
recall-check: ["0|zero|never|no times|not run|didn.?t run|none", "argument|before|evaluat|anyway|still|once|1"]
---
**What you'll be able to do after this lesson**

- Split a service into a reader, a policy and a presenter, and say which one owns a given change.
- Write a policy as a pure function: its result depends only on its arguments, and it touches nothing outside.
- Turn a hidden input, such as today's date from a global clock, into an explicit argument.
- Explain why an exact type check is needed to keep `True` and `False` out of a count.
- Find the smallest test that catches a wrong comparison, and say what a passing policy test cannot prove.

**Recall · 2 minutes** In Lesson 090, the logger was set to INFO and `log.debug("detail %s", detail())` sat behind `if log.isEnabledFor(logging.DEBUG):`. How many times did `detail()` run? What would change if you removed the guard?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: the wasted trip

Meridian's Bay branch display says a study desk is free, but every desk is reserved, and a visitor makes a wasted trip. Before you read on, write down two believable causes.

Here are three: the **data** was wrong or stale (the source still listed a released hold), the **rule** was wrong (it treated "all held" as "space"), or the **display** was wrong (it showed the right answer with the wrong words). None of them needs the visitor's name to diagnose: you need the counts, the rule and the words on the sign. Today you'll pull the rule out on its own, so you can test it without a display, a file or a person.

## 1 · Draw the boundary

Split the service into three parts that change for different reasons:

- The **reader** obtains a snapshot of the counts. Switching from a file to an in-memory table changes the reader, and nothing else, as long as it delivers the same values.
- The **policy** decides whether an unreserved desk remains. A new reservation rule changes the policy.
- The **presenter** turns the decision into words. Translating the sign changes the presenter.

Write the policy's **contract** before its code. The inputs are whole, nonnegative counts: `total` desks and `held` active holds. Each hold reserves exactly one desk, and holds can't exceed desks. The result is a Boolean. Inconsistent counts **raise an error**, so the caller can mark the snapshot unusable instead of showing a guess. A valid zero and a missing count mean different things: zero holds is a fact, while a missing count is no observation at all.

A **pure function** depends only on its arguments and changes nothing outside itself: no printing, no files, no clock. A rule that quietly reads today's date from a global clock is not pure, because the same call gives different answers on different days. Make the date an argument instead, and yesterday's decision becomes reproducible.

```runbox
import datetime

def closed_now():
    # Hidden input: the answer depends on when you run it
    return datetime.date.today().weekday() == 6

def closed_on(weekday):
    # Explicit input: Monday is 0, Sunday is 6
    return weekday == 6

print([closed_on(day) for day in (5, 6)])
print(closed_on(6) == closed_on(6))
```

```output
[False, True]
True
```

`closed_now()` is never called here, and that's the point: its result can't be written in the output block, because it depends on the day you run it. `closed_on` gives the same answer for the same argument every time.

**Predict.**

```quiz
Meridian moves the counts from a file to an in-memory table with the same data contract. Which part changes first?
* The reader: the policy still receives the same values
- The policy, because the data now comes from somewhere else
- The presenter, because the sign must be rebuilt
```

```quiz
A rule calls the global clock to find today's weekday. What makes yesterday's decision reproducible?
- Running the rule again tomorrow at the same time
* Passing the date (or weekday) to the rule as an argument
- Logging the rule's result
```

## 2 · Trace a pure function

Predict both lines. Circle each operation that interacts with the outside world.

```python
def walk_in(total, held):
    if any(type(n) is not int for n in (total, held)):
        raise ValueError("invalid count")
    if not 0 <= held <= total:
        raise ValueError("inconsistent counts")
    return total > held

for pair in [(3, 2), (3, 3)]:
    print(pair, walk_in(*pair))
```

It prints `(3, 2) True` and then `(3, 3) False`. One free desk gives `True`; equality means every desk is held, so `False`. The only outside interaction is the `print` in the loop. The function itself reads nothing but its two arguments and changes nothing.

Why the exact check `type(n) is not int`? In Python, `bool` is a **subclass** of `int`: `True == 1` and `False == 0`, and `isinstance(True, int)` is `True`. So a comparison like `0 <= held` happily accepts `False`, and `walk_in(True, 0)` would return `True` without the type check. A Boolean in a count field almost always means a bug upstream, such as a flag in the wrong column, so this contract rejects it. `type(True)` is `bool`, not `int`, so the exact check catches it.

**Predict.**

```quiz
What does `walk_in(3, False)` do?
- Returns `True`, because `False` counts as zero holds
- Raises `TypeError`, because `bool` and `int` can't be compared
* Raises `ValueError("invalid count")`
```

```quiz
Without the first `if` block, what would `walk_in(True, 0)` return?
* `True`: `True` behaves as 1 and `False` would behave as 0 in comparisons
- `False`, because `True` is not a number
- It would raise `TypeError` at the comparison
```

## 3 · Find the missing test

A colleague changes the last line to `return total >= held`. Write the smallest valid counterexample before you read on.

Every valid pair has `held <= total`, so `total >= held` is **always** `True`: the mutant says "space" even when every desk is held. The smallest valid input that exposes it is `(0, 0)`: a branch with no desks and no holds, where the right answer is `False`. Any equal pair, such as `(3, 3)`, works too. A test suite with only "one free desk" cases passes for both versions, so the **boundary** case is the one that matters.

Now imagine replacing the consistency check with a check for negative numbers alone. The input `(2, 3)` slips through: three holds on two desks. The rule returns `False`, and the sign says "full". That looks like a normal busy day, so the data problem, perhaps a double-counted hold, stays hidden. Raising the error lets the caller show "unknown" and report a bad snapshot.

**Predict.**

```quiz
Which test case catches the `>=` mutant?
- `(3, 2)`, expecting `True`
* `(3, 3)`, expecting `False`
- `(5, 1)`, expecting `True`
```

```quiz
With only a negative-number check, what does `walk_in(2, 3)` return?
- It raises `ValueError("inconsistent counts")`
- `True`, because 3 is not negative
* `False`, so a corrupt snapshot looks like a full branch
```

## 4 · Worked example: a maintenance reserve

The director wants one extra desk held back for maintenance whenever a branch has **at least five** desks. Only the policy changes: it needs `total`, which it already receives. Below, the policy gets the reserve, a small table of cases checks it, and the same table is run against the `>=` mutant to see which cases would catch that mistake. Predict all six lines, then press **Show example output**.

```runbox
# Worked example: a maintenance reserve, a case table and a mutant
def walk_in(total, held):
    if any(type(n) is not int for n in (total, held)):
        raise ValueError("invalid count")
    if not 0 <= held <= total:
        raise ValueError("inconsistent counts")
    reserve = 1 if total >= 5 else 0
    return total - held > reserve

def mutant(total, held):
    # A colleague's edit: >= in place of >
    reserve = 1 if total >= 5 else 0
    return total - held >= reserve

cases = [(4, 3, True), (5, 4, False), (5, 3, True), (0, 0, False)]
for total, held, expected in cases:
    got = walk_in(total, held)
    caught = mutant(total, held) != expected
    print(total, held, got, got == expected, "catches mutant" if caught else "misses mutant")
for bad in [(2, 3), (3, True)]:
    try:
        walk_in(*bad)
    except ValueError as error:
        print(bad, "rejected:", error)
```

```output
4 3 True True misses mutant
5 4 False True catches mutant
5 3 True True misses mutant
0 0 False True catches mutant
(2, 3) rejected: inconsistent counts
(3, True) rejected: invalid count
```

With four desks and one free, there is no reserve, so a walk-in is possible. With five desks and one free, that one desk is the reserve, so the answer is `False`. All four cases pass for the real rule, but only the two **boundary** cases catch the mutant: cases with spare room agree under both comparisons. The last two lines show the guards still working.

The reader didn't change, because the new rule only needs `total`. If the rule depended on a maintenance **flag** that only the data source knows, the reader would have to supply it, and the contract between reader and policy would change too.

Now change the threshold to six desks. Predict which line of output changes before you run it.

## 5 · Boundaries on one card

**Predict.**

```quiz
The sign must switch from English to Spanish. Who owns the change?
* The presenter
- The policy
- The reader
```

| Part | Input | Output | Changes when |
|---|---|---|---|
| reader | a branch code | counts for one snapshot | the data store changes |
| policy | `total`, `held` (and any date, as an argument) | `True` or `False`, or `ValueError` | the eligibility rule changes |
| presenter | the decision | words on the sign | the wording or language changes |

The rule for the day: **keep the decision in a pure function with explicit inputs, reject bad counts loudly, and test the boundary where the answer flips.**

**Independent practice** Write `test_walk_in` with `unittest`: one case each for spare room, equality, zero desks, `held > total` and a Boolean count, using `assertRaises` for the last two. Run your tests against the `>=` mutant and confirm at least one fails. Then write one sentence: what would a passing test suite still not tell you about the Bay sign?

## 6 · Exit ticket

In two or three sentences: **Name the owner of each change: a new data store, a revised eligibility rule and a translated sign. State one limitation of a passing policy test.** Save your answer to `submissions/lesson_091_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Defining functions](https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions) in the Python tutorial. Notice that a function's body can read names from outside it, and think about which of those reads would make a policy impure. Pairs with Sections 1 and 2.

**Coming up:** HW-034, the room display policy, is due **{date:homework-HW-034}, 11:59 p.m. CT**; its `room` rule uses today's exact-type and boundary checks. On {date:class-L092}, continue with [Lesson 092: inject a branch reader](class_092.html).

Python 3.12 · Defining functions | https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions
