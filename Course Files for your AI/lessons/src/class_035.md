---
format: deep
prereq: Lesson 034 (hints, conversions and checks), Lesson 031 (the `__main__` guard) and Lesson 028 (subclasses, which `unittest.TestCase` relies on).
recall-answer: A hint only **describes** what the function expects. Python doesn't check or convert annotations while the program runs, so `"4" * 2` simply repeated the string. Only a conversion or a check in the code, or a separate type checker, would catch it.
recall-check: ["describ|document|doesn.t (check|enforce|convert)|not (checked|enforced)|never|only a hint|ignor|checker|run"]
---
**What you'll be able to do after this lesson**

- Describe a test's three parts: set up an input, call the code, check a result you can observe.
- Write a `unittest.TestCase` with `assertEqual` and `assertRaises`.
- Run tests with `python3 test_quantity.py -v` and with `python3 -m unittest`.
- Read the runner's report, and tell a **failure** apart from an **error**.
- Choose boundary cases that would catch an accidental change from `<` to `<=`.

**Recall · 2 minutes** In Lesson 034, `twice("4")` returned `'44'` even though its parameter was hinted `count: int`. Why didn't the hint stop it?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: protect a boundary

A quantity rule accepts zero and rejects negatives. Which two neighboring inputs would expose an accidental change from `count < 0` to `count <= 0`?

`0` and `-1`: zero must still be accepted, and minus one must still be rejected. Changing `<` to `<=` flips the answer for zero only, so a set of examples that never tries zero would miss it. Today you'll turn examples like these into repeatable checks with the standard library's `unittest` module.

## 1 · Choose the evidence

A **test** sets up an input, calls the code under study, and checks a result you can observe. Work out the expected result **independently**, by hand: copying the calculation into the test could repeat the same mistake twice, and then the test would agree with the bug.

The `unittest` runner finds methods whose names start with `test` on a subclass of `unittest.TestCase`, which is inheritance from Lesson 028. Give each method a name that tells the reader which promise failed. Save the code in Section 2 as `test_quantity.py` in a practice folder.

**Predict.**

```quiz
Which method will the `unittest` runner find and run?
- `def check_zero(self):`
- `def zero_test(self):`
* `def test_zero_allowed(self):`
```

```quiz
Why work out a test's expected value by hand, instead of copying the function's calculation?
* A copied calculation repeats any mistake
- Copying code into a test is a syntax error
- `unittest` can't call your functions
? The test would agree with the bug.
```

## 2 · Read two different checks

```python
import unittest
def quantity(raw: str) -> int:
    count = int(raw)
    if count < 0:
        raise ValueError("negative count")
    return count
class QuantityTests(unittest.TestCase):
    def test_zero_allowed(self):
        self.assertEqual(quantity("0"), 0)
    def test_negative_rejected(self):
        with self.assertRaises(ValueError):
            quantity("-1")
if __name__ == "__main__":
    unittest.main()
```

Run `python3 test_quantity.py -v`. Expect two tests and `OK`. The first method compares the result with zero using `assertEqual`. The second passes only when the indented call inside `with self.assertRaises(ValueError):` raises `ValueError`. If `quantity` returned a **sentinel** (a special stand-in value that means "something went wrong") such as `-1` instead of raising an error, that check would **fail**.

The guard at the bottom works as in Lesson 031: running the file directly starts the runner, but importing it doesn't.

**Predict.**

```quiz
`quantity` is changed to return `-1` for a negative instead of raising. What does `test_negative_rejected` report?
- OK, because `-1` still signals a rejection
* A failure: `ValueError` was expected but never raised
- An error in `test_zero_allowed`
```

```quiz
What does `self.assertEqual(quantity("0"), 0)` check?
- That a function named `quantity` exists
- That `0` equals `0`, which is always true
* That calling `quantity("0")` returns exactly `0`
```

## 3 · Watch a check fail

In a practice copy, temporarily change the condition to `count <= 0`, predict which method is affected, and run again. `test_zero_allowed` now meets an exception it didn't expect, before it can compare anything, so the runner reports an **error**, marked `E`, rather than a failure. Restore the original comparison.

Then change the expected `0` in `assertEqual` to `1`. This time the call works but the comparison is false, so the runner reports a **failure**, marked `F`, and shows both values. Restore the expectation too. A failure means a promise was broken; an error means the test couldn't finish.

**Predict.**

```quiz
With the condition changed to `count <= 0`, what does the runner report for `test_zero_allowed`?
* An error: `quantity("0")` raised before the comparison
- A failure: the comparison found the wrong value
- OK
```

```quiz
With the expected value changed to `1`, what does the runner report?
- An error
* A failure, showing `0 != 1`
- OK, because `quantity("0")` still works
```

## 4 · Worked example: the runner's bookkeeping, by hand

This example runs the same two checks against the original `quantity` and the `<=` version, recording `error` when a call raises unexpectedly. Functions are values, as in Lesson 023, so a loop can try each version in turn. Predict both lines, then press **Show example output**.

```runbox
# Worked example: the same two checks against two versions
def quantity(raw):
    count = int(raw)
    if count < 0:
        raise ValueError("negative count")
    return count

def quantity_bug(raw):
    count = int(raw)
    if count <= 0:
        raise ValueError("negative count")
    return count

for label, version in [("original", quantity), ("with <=", quantity_bug)]:
    try:
        zero_ok = version("0") == 0
    except ValueError:
        zero_ok = "error"
    try:
        version("-1")
        negative_rejected = False
    except ValueError:
        negative_rejected = True
    print(label, zero_ok, negative_rejected)
```

```output
original True True
with <= error True
```

The negative check passes for **both** versions, so on its own it can't tell them apart. Only the zero check, the boundary, catches the bug, and it catches it as an error, because the buggy version raises instead of returning. `unittest` keeps exactly this record for every test method, and names the one that broke.

Now add a third version that returns `-1` for a negative count instead of raising, add it to the loop, and predict its line before you run it.

## 5 · Tests on one card

**Predict.**

```quiz
Inside `with self.assertRaises(ValueError):`, what should be indented?
- The whole test class
- Every call in the test, so that none can crash
* Only the one call you expect to raise
```

| Piece | Code | Meaning |
|---|---|---|
| test class | `class QuantityTests(unittest.TestCase):` | groups related tests |
| test method | `def test_zero_allowed(self):` | the runner finds names that start with `test` |
| value check | `self.assertEqual(quantity("0"), 0)` | fails if the result differs |
| exception check | `with self.assertRaises(ValueError):` | fails if the indented call doesn't raise it |
| run directly | `python3 test_quantity.py -v` | the guard calls `unittest.main()` |
| run as a module | `python3 -m unittest -v test_quantity` | the runner imports the file and finds the tests |
| `F` in the report | a failure | a check ran, and it was false |
| `E` in the report | an error | an unexpected exception stopped the test |

The rule for the day: **test the boundary from both sides, work out each expectation by hand, and read `F` and `E` differently.**

**Independent practice** Add separate methods for a positive count and for non-numeric text, keeping only the call you expect to fail inside the exception check. Run the file directly, then run `python3 -m unittest -v test_quantity` from its folder; both runs should find four tests. Which line keeps importing the file from starting a second runner?

## 6 · Exit ticket

In two or three sentences: **Describe a defect that a positive example alone could miss. Write the name and assertion for a test that detects it. Why is a run reporting zero tests insufficient evidence?** Save your answer to `submissions/lesson_035_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **Basic example** in the `unittest` documentation at [docs.python.org/3/library/unittest.html](https://docs.python.org/3/library/unittest.html#basic-example). Pairs with Sections 1 and 2.

**Coming up:** HW-015 is due **{date:homework-HW-015}, 11:59 p.m. CT**; it asks for five test methods like today's. On {date:class-L036}, finish the pack with [Lesson 036: cumulative report review](class_036.html).

Python Standard Library · Basic example | https://docs.python.org/3/library/unittest.html#basic-example
