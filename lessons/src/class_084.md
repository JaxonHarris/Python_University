---
format: deep
prereq: Lesson 083 (choosing a verification mechanism), Lesson 082 (validation), plus earlier work with sets, dependency resolution and lockfiles from Pack 22.
recall-answer: After a **successful** verification with outdated parameters, **rehash** the verified candidate with the current settings and replace the record through the authorized update path. A `True` from `compare_digest` proves only that the two inputs are **equal**; it says nothing about who created them.
recall-check: ["rehash|re-hash|hash (it )?again|new (hash|verifier)|replace|update", "equal|same|match"]
---
**What you'll be able to do after this lesson**

- Tell the question a static source check answers from the question a dependency audit answers.
- Use set difference to find missing and unexpected package versions in a report.
- Explain why "no findings" from an incomplete or partial check is not a clean result.
- Trace an indirect dependency back to the direct requirement that introduced it.
- Write a release decision that a release lead can verify, with evidence for a manager and for a maintainer.

**Recall · 2 minutes** In Lesson 083, which operation belongs after a successful login when the hash policy has changed? What does a `True` result from `compare_digest` prove, and what doesn't it prove?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a clean report and a short one

Meridian's release reviewer receives two reports for a proposed release. The **source report** is clean: no open warnings. The **dependency report** is also free of findings, but it stopped before it reached every package.

In Pack 22 you saw how a direct requirement can pull in another package that you never named. Today you'll classify the two kinds of evidence, detect missing coverage with sets, and write a decision a release lead can verify. Every package name and report here is fictional, and the tools themselves stay on paper.

## 1 · Ask the right question

Each tool answers one question, and a release needs both:

- A **static analysis** tool such as **Bandit** inspects Python **source structure** for selected risky patterns, without running the code. Examples: **B105** flags a possible embedded password string, and **B307** flags a call to `eval`. A finding is a **reason for review**, not a verdict: determine what the code does, and replace unsafe behaviour where appropriate. Never copy a suspected secret into a ticket.
- A **dependency audit** such as **pip-audit** compares the identified packages and **versions** against known advisory information. Include **indirect** dependencies. Record the lockfile or inventory identity, the target, the tool version, the advisory date, exclusions and failures, and check that the tool version supports the lock format you gave it.

Neither report can establish the absence of undisclosed issues. A source scan says nothing about a vulnerable package version, and an audit says nothing about an `eval` in your own code.

**Predict.**

```quiz
Which question does a static source check such as Bandit answer?
- Does any installed package version have a published advisory?
* Does our source code contain selected risky patterns, such as a call to `eval`?
- Has every indirect dependency been examined?
```

```quiz
The static checker has no open warnings, but the dependency audit skipped an indirect package in the lockfile. Can the release pass a policy that requires exact coverage?
- Yes: no warnings anywhere means the release is clean
- Yes, if the skipped package is indirect
* No: source review can't stand in for an advisory check of the skipped package
```

## 2 · Check the denominator

These names are fictional. Each pair identifies a package and its selected version on the same target. The `checked` set represents completed checks. A finding is a separate status. Predict the missing entries, then compare the release decisions for two runs.

```python
expected = {("desk", "2"), ("sheet", "4"), ("ink", "1")}
first = {("desk", "2"), ("sheet", "3")}
second = expected.copy()
for checked, findings in [(first, set()), (second, {"CASE-7"})]:
    missing = expected - checked
    print(sorted(missing))
    print("hold" if missing or findings else "review")
```

The first run prints `[('ink', '1'), ('sheet', '4')]` and `hold`. It checked a **different** sheet version, `3`, and never reached ink. Because the pairs include the version, `("sheet", "3")` does not count for `("sheet", "4")`. An empty findings list can't repair that gap: zero issues out of an incomplete denominator is not a clean result.

The second run prints `[]` and `hold`: every expected pair is present, but `CASE-7` remains open. Both runs stay on hold. This example checks only two conditions. A complete policy would also check scan success, scope, **unexpected** entries, and whether the expected inventory itself is complete.

**Predict.**

```quiz
In the first run, why is `("sheet", "4")` reported missing?
- Sets ignore tuples that share a first element
* The run checked `("sheet", "3")`, a different pair, so the expected version was never examined
- `sorted` drops one of the sheet entries
```

```quiz
`checked` is `{("desk", "2"), ("sheet", "3")}`. Which expression finds the version that was checked but never approved?
* `checked - expected`
- `expected - checked`
- `expected & checked`
```

## 3 · Trace the dependency

Draw a graph: `desk` depends on `sheet`, and `sheet` depends on `ink`. Only `desk` appears in Meridian's own requirements; `ink` is **indirect**. If a report flags ink, follow the edges back to identify the direct requirement that introduced it. Then, on paper:

- Check whether an approved compatible update exists.
- Regenerate the affected resolution through the normal review process, and verify the service still behaves correctly.
- Repeat the audit against the revised selection.

In a continuous integration workflow, a **failed tool invocation** must be recorded separately from a **completed report with no findings**. Both can produce an empty findings list. Preserve the evidence for the reviewed revision, and make sure a failed check can never silently become approval.

**Predict.**

```quiz
The scanner returned no findings but stopped before completion. What's the decision?
- Approve: there were no findings
- Approve, and rerun the scan after release
* Hold until a completed run on the intended target, with its coverage and revision recorded
```

```quiz
A report flags `ink`, which Meridian never listed directly. Where do you start the repair?
- Add `ink` to the ignore list
* Trace `ink` back through `sheet` to `desk`, the direct requirement that introduced it
- Delete `ink` from the lockfile by hand
```

## 4 · Worked example: a release decision that checks its own denominator

This `decide` function accepts a completion flag and the three sets, and returns `hold` or `review` with every reason. It uses the exact Boolean `True` for completion, so a stray string such as `"yes"` can't pass. It also rejects unexpected versions. The last line traces ink back to the direct requirement. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: a release decision that checks its own denominator
expected = {("desk", "2"), ("sheet", "4"), ("ink", "1")}
requires = {"desk": ["sheet"], "sheet": ["ink"], "ink": []}

def decide(completed, checked, findings):
    reasons = []
    if completed is not True:
        reasons.append("scan incomplete")
    if expected - checked:
        reasons.append(f"missing {sorted(expected - checked)}")
    if checked - expected:
        reasons.append(f"unexpected {sorted(checked - expected)}")
    if findings:
        reasons.append(f"open {sorted(findings)}")
    return ("hold", reasons) if reasons else ("review", reasons)

runs = {
    "failed, empty": ("yes", set(), set()),
    "wrong version": (True, {("desk", "2"), ("sheet", "3"), ("ink", "1")}, set()),
    "open issue": (True, set(expected), {"CASE-7"}),
    "clean": (True, set(expected), set()),
}
for name, (completed, checked, findings) in runs.items():
    decision, reasons = decide(completed, checked, findings)
    print(f"{name:13} {decision:6} {reasons}")

def path_to(target, start="desk"):
    if start == target:
        return [start]
    for child in requires[start]:
        rest = path_to(target, child)
        if rest:
            return [start] + rest
    return []
print(" -> ".join(path_to("ink")))
```

```output
failed, empty hold   ['scan incomplete', "missing [('desk', '2'), ('ink', '1'), ('sheet', '4')]"]
wrong version hold   ["missing [('sheet', '4')]", "unexpected [('sheet', '3')]"]
open issue    hold   ["open ['CASE-7']"]
clean         review []
desk -> sheet -> ink
```

The failed scan has no findings at all, yet it collects two reasons to hold: it isn't complete, and nothing was checked. The wrong-version run is caught twice, once as a missing pair and once as an unexpected one. The open issue holds a fully covered run. Only the complete, fully covered, finding-free run moves on, and even then the decision is `review`, not automatic approval. The path shows that fixing ink means revisiting the resolution under `desk`.

Now add `("quill", "1")` to the clean run's `checked` set and predict its line.

## 5 · Evidence on one card

**Predict.**

```quiz
Why can't zero reported issues establish complete coverage?
- Tools always report at least one issue on real projects
- Indirect dependencies never have advisories
* Zero issues says nothing about which packages and versions were actually examined
```

| Evidence | Answers | Cannot show |
|---|---|---|
| static source check (Bandit) | does our code contain selected risky patterns? | vulnerable package versions |
| dependency audit (pip-audit) | do the examined versions have known advisories? | undisclosed issues; packages it skipped |
| `expected - checked` | which approved pairs were never examined | whether `expected` itself is complete |
| `checked - expected` | which versions appeared without approval | whether they are safe |
| completion flag `is True` | the run finished | that it covered the right target |

The rule for the day: **a clean result counts only over a complete denominator. Check coverage and completion first, then findings, and hold on any gap.**

**Independent practice** Write tests for your own decision function: one for a failed scan that returned no findings, and one for a complete report with an open issue. Then write two sentences for a manager that name the blocked release, the impact, the owner and the next decision point. For a maintainer, add a reproducible description of which evidence was missing and how to verify the repair. Leave identifying data out of both versions.

## 6 · Exit ticket

In two or three sentences: **Give one question static source review answers and one that dependency review answers. Explain why zero reported issues cannot establish complete coverage.** Save your answer to `submissions/lesson_084_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Set types](https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset) in the standard library documentation. Read difference (`-`), intersection (`&`) and the subset test `<=`, and how each would describe report coverage. The pack guide also links the Bandit and pip-audit documentation for background. Pairs with Sections 2 and 4.

**Coming up:** HW-031, branch count validation, is due **{date:homework-HW-031}, 11:59 p.m. CT**. The Pack 28 lab, the Meridian release evidence review, and the Pack 28 quiz are on **{date:lab-Week-28}**. Pack 29 starts on {date:class-L085} with [Lesson 085: protect shared work](../week_29/class_085.html).

Python 3.12 · Set operations | https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset
