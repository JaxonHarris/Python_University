---
format: deep
prereq: Lesson 056 (linting with syntax trees), Lesson 035 (repeatable tests with `unittest`) and Lesson 004 (decisions with `if`, `elif` and `else`).
recall-answer: **No.** An empty report only shows that every public top-level function in scope **has** a docstring. `copies` still reads `missing_count`, so calling it would raise **`NameError`**. Only a behavior test that calls the function can catch that.
recall-check: ["no|not|nameerror|name error|only|never|doesn.?t"]
---
**What you'll be able to do after this lesson**

- Count statement coverage and branch coverage for a small function by hand.
- Draw both arrows out of an `if` and say which inputs take each one.
- Explain why a test set can reach every line and both outcomes and still miss a mistake.
- Read the counts that `python3 -m trace --count` writes, and say what they leave out.
- Choose boundary inputs, with expected values taken from the written rule, that expose a changed comparison.

**Recall · 2 minutes** In Lesson 056, you added a docstring to `copies` and the DOC1 report came back empty. Does that show that `copies` works?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a threshold at ten

Meridian Library's loan rule says: a branch gets **two** loan slots for a title, plus **one extra slot** when it has **at least ten copies**. A teammate wrote a test that checks a branch with twelve copies, and it passes.

What could still go wrong for a branch with exactly ten? Lesson 056 showed that a clean lint report doesn't prove that code works. Today you'll see that running every line doesn't prove it either. You'll separate three kinds of evidence: **which statements ran**, **which way each decision went** and **which results were checked** against the rule.

## 1 · Count lines and outcomes

**Statement coverage** compares the statements that ran with the statements in scope. **Branch coverage** asks a different question: at each decision, which of the possible transfers of control actually happened?

For this lesson, the scope is the four executable lines inside `slots` (`total = 2`, the `if`, the increment and the `return`) and the two possible outcomes of its single `if`. The `def` header and the test code don't count. Real tools choose their own scope, which is one reason their percentages differ from hand counts.

Draw the decision on paper. From `if copies >= 10:` draw one arrow labeled **true** to `total += 1`, and one labeled **false** straight down to `return total`. The false arrow skips a line, so a test that only ever takes the true arrow still reaches all four lines. That's why branch coverage can be lower than statement coverage.

**Predict.**

```quiz
For `slots(12)` alone, how much of the scope is covered?
- 4 of 4 lines, and 2 of 2 outcomes
* 4 of 4 lines, and 1 of 2 outcomes
- 3 of 4 lines, and 1 of 2 outcomes
```

```quiz
For `slots(5)` alone, which line is never reached?
- `return total`
- `if copies >= 10:`
* `total += 1`
? The false arrow goes straight to `return total`.
```

## 2 · Find a surviving mistake

Cover the last five lines, starting with the second `print`. Trace only the first call. Then uncover the rest. `changed` is a teammate's "simplified" version. Predict the two booleans in each row before you run the example.

```python
def slots(copies):
    total = 2
    if copies >= 10:
        total += 1
    return total
print(slots(12))
print(slots(5))
def changed(copies):
    return 2 + int(copies > 10)
for count, expected in [(12, 3), (5, 2), (10, 3)]:
    print(count, slots(count) == expected, changed(count) == expected)
```

The first two lines print `3` and `2`. `slots(12)` runs all four lines but takes only the true outcome. `slots(5)` takes the false outcome, so together the two calls give full statement **and** branch coverage.

The table prints `12 True True`, `5 True True` and `10 True False`. `changed` uses `>` instead of `>=`, and it agrees with the rule for 12 and for 5, because the two comparisons only disagree **at** ten. `int(True)` is `1` and `int(False)` is `0`, so for ten `changed` returns `2 + 0`, which is 2. Only the boundary case exposes it.

Look at where each `expected` value comes from: the written rule, "at least ten copies earns an extra slot." Writing `expected = slots(10)` would compare the function with itself, so it could never disagree with it. An independent expected value is what turns a line that **ran** into a result that was **checked**.

**Predict.**

```quiz
Which test set reaches both outcomes of the `if` but still can't tell `slots` from `changed`?
* 5 and 12
- 9, 10 and 11
- 10 alone
```

```quiz
Why should the expected value for ten be `3`, and not whatever `slots(10)` returns?
- `slots(10)` raises an error
* It comes from the written rule
- `slots(10)` returns 2
? It can disagree with a wrong function.
```

## 3 · Measure with `trace`

The standard library can count lines for you. Save the listing from Section 2 as `slots.py` in a scratch folder, and run this command there:

`python3 -m trace --count --summary -C . slots.py`

The program runs normally and prints its five lines. Then `--summary` prints a small table, and `--count` with `-C .` writes `slots.cover` into the current folder: a copy of the source with a run count before each line. Inside `slots`, `total = 2`, the `if` and the `return` each show **5**, and `total += 1` shows **3**. `slots` was called five times: twice by the `print` lines and three times by the loop. The increment ran for 12, 12 again and 10.

The summary reports `100%` for `slots.py`, counting 11 lines. That scope is the **whole file**, including the headers, the test lines and `changed`, so it isn't the same scope as our four lines. And 100% doesn't mean "correct": `changed` is wrong, and every one of its lines ran. The mistake shows up only because the loop **compares** results with expected values.

A count tells you that a line ran, not which arrow led to it. For this simple shape you can subtract (5 − 3 = 2 calls took the false arrow). But for a decision such as `if a or b`, line counts can't show which conditions were ever true. Branch coverage tools record the arrows themselves. When in doubt, annotate the listing by hand.

**Predict.**

```quiz
In `slots.cover`, what count appears before `total += 1`?
- `5`
- `1`
* `3`
```

```quiz
The summary says `100%` for `slots.py`. What does that establish?
* Every counted line in the file ran at least once
- Every decision went both ways
- Both functions follow the rule
```

## 4 · Worked example: lines, outcomes and checks

This example measures all three kinds of evidence for five test sets. `lines_reached` uses `sys.settrace`, the hook that tools such as `trace` are built on, to record which lines of `slots` run. `outcomes` counts the distinct values of the decision, `pass` means `slots` matched every expected value and `caught` means `changed` failed at least one. Predict each row, then press **Show example output**.

```runbox
# Worked example: lines reached, outcomes taken, results checked
import sys

def slots(copies):
    total = 2
    if copies >= 10:
        total += 1
    return total

def changed(copies):
    return 2 + int(copies > 10)

def lines_reached(cases):
    seen = set()
    def watch(frame, event, arg):
        if frame.f_code is slots.__code__:
            if event == "line":
                seen.add(frame.f_lineno)
            return watch
        return None
    sys.settrace(watch)
    try:
        for count, expected in cases:
            slots(count)
    finally:
        sys.settrace(None)
    return len(seen)

def report(name, cases):
    outcomes = len({count >= 10 for count, expected in cases})
    passed = all(slots(c) == e for c, e in cases)
    caught = not all(changed(c) == e for c, e in cases)
    print(f"{name:<10} lines {lines_reached(cases)}/4",
          f"outcomes {outcomes}/2",
          "pass" if passed else "FAIL",
          "caught" if caught else "missed")

report("12", [(12, 3)])
report("5", [(5, 2)])
report("5, 12", [(5, 2), (12, 3)])
report("0, 100", [(0, 2), (100, 3)])
report("9, 10, 11", [(9, 2), (10, 3), (11, 3)])
```

```output
12         lines 4/4 outcomes 1/2 pass missed
5          lines 3/4 outcomes 1/2 pass missed
5, 12      lines 4/4 outcomes 2/2 pass missed
0, 100     lines 4/4 outcomes 2/2 pass missed
9, 10, 11  lines 4/4 outcomes 2/2 pass caught
```

Read the rows from top to bottom. `12` alone reaches every line, which is full statement coverage, but takes one outcome. `5` alone misses the increment. `5, 12` and `0, 100` both reach every line and both outcomes, the best score a coverage report can give, and both still miss the changed comparison. Only `9, 10, 11` catches it, because it includes the boundary itself, with an expected value from the rule.

Coverage is still useful: a line that **never** ran certainly wasn't tested, so low coverage points you to missing tests. High coverage just can't tell you that the tests you have are good ones. Now add the set `[(10, 3)]` alone. Predict its three columns, then run it.

## 5 · Coverage on one card

**Predict.**

```quiz
A suite reports 100% statement and branch coverage for `slots`. What do you know?
- `slots` follows the rule for every count
* Every line ran and the `if` went both ways, nothing about whether results were checked
- The boundary at ten was tested
```

| Evidence | Question it answers | Today's example |
|---|---|---|
| statement coverage | Did each line run? | `12` alone: 4/4 |
| branch coverage | Did each decision go each way? | `5, 12`: 2/2 outcomes |
| `trace` counts | How many times did each line run? | increment 3, `return` 5 |
| a checked result | Does the result match the written rule? | `10` → 3 catches `>` |

The rule for the day: **coverage shows where tests went, not what they proved. Test at the boundary, and take each expected value from the written rule, never from the function under test.**

**Independent practice** Write a `unittest.TestCase` with assertions for nine, ten and eleven copies, taking the expected values from the rule. Run it against `slots`. In a separate scratch copy, change the comparison to `>` and predict which assertion fails. Record which one detected the change and which two still passed, then restore the original. Would testing only zero and a hundred detect the change? Explain using the two arrows you drew in Section 1.

## 6 · Exit ticket

In two or three sentences: **State the difference between reaching a line and checking an outcome. Give a test set that visits both branches of `slots` yet misses the threshold mistake, and say what to add.** Save your answer to `submissions/lesson_057_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the [`trace`](https://docs.python.org/3/library/trace.html) module documentation. Find the command-line options `--count`, `--summary` and `--coverdir`, and what the `.cover` files contain. If you have time, read the short [branch coverage example](https://coverage.readthedocs.io/en/latest/branch.html) from the coverage.py documentation; no installation is needed. Pairs with Sections 1 and 3.

**Coming up:** HW-022, the routing slip review, is due **{date:homework-HW-022}, 11:59 p.m. CT**. The Pack 19 lab, a shelf helper review with fixed source strings and boundary tests, and the Pack 19 quiz are on **{date:lab-Week-19}**. Pack 20 starts on {date:class-L058} with [Lesson 058: HTTP methods and resources](../week_20/class_058.html).

Python Standard Library · trace | https://docs.python.org/3/library/trace.html
