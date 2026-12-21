---
format: deep
prereq: Lesson 062 (risk and decision records), Lesson 057 (unittest assertions) and Lesson 028 (inheritance, including `bool` as a subclass of `int`).
recall-answer: The **failed restore test** blocked the release. It was a required check, and it had already failed, so it blocked both options, however good their expected hours looked.
recall-check: ["restore"]
---
**What you'll be able to do after this lesson**

- Choose the least access an AI tool needs: a suggestion, a read-only map, or an agent that edits files.
- Write a bounded request that gives the contract, the Python version, approved excerpts and forbidden changes.
- Derive expected results from the contract before reading a proposed implementation.
- Explain why `isinstance(True, int)` is `True`, and why that lets a boolean slip past a range check.
- Use `subTest` to report every failing boundary separately, and record who decides.

**Recall · 2 minutes** In Lesson 062, which fact blocked the release even though both options had reasonable expected hours?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a suggestion that looks right

Meridian accepts **exact integers from zero through nine** as copy counts. A coding assistant generated a validation function, and it passes the two examples someone tried: it accepts three and rejects ten. What evidence is still missing?

Today you'll assess that AI proposal against the contract, find the cases it gets wrong, and decide whether a human reviewer should accept it. No live AI call or repository action is needed; everything is a fictional classroom example.

## 1 · Bound the request

AI tools offer different levels of access:

- A **coding assistant** can suggest tests or explain a function. You copy what you want.
- **Retrieval** tools add selected reference material to a request. That material may be stale.
- An **agent** can take actions, such as editing files or running commands.

Choose the **least access** the task needs. For an unfamiliar project, start with an approved, read-only map of callers, dependencies and tests, and check that map against the source before you propose changes. Read-only access can't make unintended edits.

A good request gives the function's contract, the Python version, the approved excerpts, the files that may change and the changes that are forbidden. Ask first for assumptions and edge cases, and only then for a small proposed patch with tests. Follow your organization's tool and data policies: keep credentials, private records and unapproved proprietary code out of prompts. Today, use only this fictional example.

**Predict.**

```quiz
You need to know which modules call the copy-count validator in a project you've never seen. Which tool fits best?
- An agent with write access to the repository
* A read-only retrieval assistant, checked against the actual source
- No tool: guess from the file names
```

```quiz
Which of these belongs in a prompt about Meridian's validator?
- A patron's borrowing record, to make the example realistic
- The repository's deploy credentials
* The contract
? Exact integers from 0 through 9.
```

## 2 · Check a proposed change

The fixture below is a reviewed classroom example. Each case pairs a value with the result the **contract** requires. Work out those expected values from the contract before you read the implementation. Then predict which comparisons will disagree.

```python
def proposal(value):
    return isinstance(value, int) and 0 < value <= 9
cases = [(0, True), (3, True), (9, True), (10, False), (True, False)]
for value, expected in cases:
    if proposal(value) != expected:
        print(repr(value), expected)
```

The loop prints only disagreements, so two lines appear: `0 True` and `True False`. Zero fails because `0 < 0` is `False`: the proposal wrote `<` where the contract says "from zero." The boolean is the surprising one. `bool` is a **subclass** of `int`, so `isinstance(True, int)` is `True`, and `True` equals `1`, so `0 < True <= 9` is also `True`. The proposal accepts `True` as a copy count, and the contract says it shouldn't.

A plausible explanation from the assistant can't outweigh either counterexample. Check the documented relationship between `bool` and `int` yourself, and use independent tests with exact expected results, including cases the assistant never tried.

**Predict.**

```quiz
What does `isinstance(False, int)` return?
* `True`
- `False`
- It raises `TypeError`
```

```quiz
What would `proposal(False)` return?
- `True`, because `False` is an `int`
* `False`, because `0 < False` is `False`
- It raises `TypeError`
```

## 3 · Review the cost

Passing tests is only part of a review. Check that every API the suggestion cites really exists in the supported Python version. Look for new dependencies, validation that quietly disappeared, wider permissions, licensing gaps and copied code that nobody can explain.

Then compare costs honestly. Time saved drafting has to be weighed against time spent verifying, maintaining and possibly reworking. A ten-minute draft that needs an hour of repair may lose to a small manual change. Here, the fix is one comparison and one type check: writing it by hand is quicker than asking an agent for write access.

**Predict.**

```quiz
A generated patch calls a function you've never seen, and it passes only the tests the assistant wrote. What should you check first?
- That the assistant sounded confident
- That the patch is shorter than the original
* That the function exists in the official documentation for the supported version
```

```quiz
Why do tests written from the contract carry more weight than tests the assistant wrote?
* They're independent
- They run faster
- The assistant's tests can't use `assertEqual`
? They can catch cases the assistant never considered.
```

## 4 · Worked example: one subTest per boundary

A loop that prints disagreements stops being useful when it lives in a test suite. `subTest` lets one test method check many cases, and reports **each** failing case separately instead of stopping at the first one. This example runs the same boundary test against the proposal and against a corrected `accept`, and collects the results in a `TestResult` instead of printing a test report. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: one subTest per boundary, two candidates
import unittest

def proposal(value):
    return isinstance(value, int) and 0 < value <= 9

def accept(value):
    return type(value) is int and 0 <= value <= 9

cases = [(-1, False), (0, True), (9, True), (10, False),
         (True, False), (3.0, False), ("3", False)]

class CopyCount(unittest.TestCase):
    check = staticmethod(proposal)

    def test_boundaries(self):
        for value, expected in cases:
            with self.subTest(value=value):
                self.assertIs(self.check(value), expected, f"value={value!r}")

class FixedCount(CopyCount):
    check = staticmethod(accept)

for case in [CopyCount, FixedCount]:
    result = unittest.TestResult()
    unittest.defaultTestLoader.loadTestsFromTestCase(case).run(result)
    print(case.__name__, "tests run:", result.testsRun, "failures:", len(result.failures))
    for test, trace in result.failures:
        print("  ", trace.strip().splitlines()[-1])
```

```output
CopyCount tests run: 1 failures: 2
   AssertionError: False is not True : value=0
   AssertionError: True is not False : value=True
FixedCount tests run: 1 failures: 0
```

One test method ran for each class, but the proposal produced **two** failures, one per failing `subTest`. Without `subTest`, the first failed assertion would end the method, and you'd never see the boolean case. `type(value) is int` rejects `True`, because the type of `True` is exactly `bool`. The extra cases, `-1`, `3.0` and `"3"`, came from the contract, not from the assistant, and both candidates handle them. `assertIs` insists on the actual objects `True` and `False`, so a function returning `1` would fail too.

**Make a review record.** Write the tool and source provenance, the approved scope, the observed failures, the required correction, the retest plan and the human decision owner. Keep the rationale short, and don't copy sensitive inputs into it. Under Meridian policy, a maintainer must approve any commit and a release lead must approve deployment. Stop for review when the scope expands or licensing remains unresolved. The tool never owns the decision.

## 5 · AI-assisted review on one card

**Predict.**

```quiz
The corrected function passes every boundary test. Who is responsible for the change that gets committed?
- The AI tool that wrote it
* The human maintainer who approves it
- Nobody, because the tests passed
```

| Step | Question to ask | Today's evidence |
|---|---|---|
| scope | What's the least access that works? | read-only map before any edits |
| request | Did I give the contract and the limits? | 0 through 9, exact integers, Python 3.9+ |
| expected values | Did they come from the contract? | `0` accepted, `True` rejected |
| independent tests | Do they cover cases the tool skipped? | `-1`, `3.0`, `"3"` with `subTest` |
| record and decision | Who approves, and on what evidence? | maintainer commits, release lead deploys |

The rule for the day: **decide the expected results from the contract, test the proposal against them independently, and keep the decision with a named human.**

**Independent practice** Add `9.0`, `-0` and `None` to `cases`, and predict the expected result for each from the contract before you run the suite. Then write a third candidate that uses `isinstance(value, int) and not isinstance(value, bool)` and run the same test against it. Finally, list two things in today's review record that you would **not** paste into an AI prompt, and say why.

## 6 · Exit ticket

In two or three sentences: **Write one `subTest` per boundary in a scratch test loop. Explain which evidence supports acceptance, and who remains responsible for the final change.** Save your answer to `submissions/lesson_063_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Distinguishing test iterations using subtests](https://docs.python.org/3/library/unittest.html#distinguishing-test-iterations-using-subtests) in the `unittest` documentation, and the [`subTest`](https://docs.python.org/3/library/unittest.html#unittest.TestCase.subTest) method itself. Note how a failing subtest is reported, and why the remaining cases still run. Pairs with Section 4.

**Coming up:** HW-024, the backport review, is due **{date:homework-HW-024}, 11:59 p.m. CT**. The Pack 21 lab, a Meridian release review with counterexamples and a decision record, and the Pack 21 quiz are on **{date:lab-Week-21}**. Pack 22 starts on {date:class-L064} with [Lesson 064: which interpreter runs the report?](../week_22/class_064.html)

Python Standard Library · unittest subTest | https://docs.python.org/3/library/unittest.html#unittest.TestCase.subTest
