---
format: deep
prereq: Lesson 064 (which interpreter runs the report), Lesson 014 (tuples and unpacking) and Lesson 005 (comparisons and chained comparisons).
recall-answer: The **editor** and the **scheduler** were blocked. The editor's inventory had no chart at all (**absent**), so it needs to point at an environment that has chart. The scheduler had chart **1.8**, a **different** version, so its environment needs chart 2.1, or it needs to point at an approved environment that already has it.
recall-check: ["editor|scheduler", "absent|missing|different|1\\.8|version"]
---
**What you'll be able to do after this lesson**

- Draw a dependency graph and pick out a transitive dependency.
- Read a range with an inclusive lower bound and an exclusive upper bound, and test a version against it.
- Explain why the text `"2.10"` sorts before `"2.8"`, and compare versions as integer tuples instead.
- Tell a contradictory set of ranges apart from a missing platform build, and give a different remedy for each.
- Describe what a resolver does when it backtracks.

**Recall · 2 minutes** In Lesson 064, which launchers were blocked from running the report, and why did each one need a different fix?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: one renderer, two demands

The two launchers now share one Python interpreter. The report still can't run, because two components need different releases of the same package. Is that a contradiction, or is something just missing?

Today you'll separate a **version conflict** from a **missing platform build**, and show the evidence for each conclusion. Everything uses invented records; you won't download or install anything.

## 1 · Read the dependency graph

A **dependency** is something another component needs. Meridian depends **directly** on `catalog` and `receipts`. Each of those needs the same `renderer`, so `renderer` is a **transitive** dependency of Meridian: Meridian needs it through something else. Draw these four nodes, and point each arrow toward a requirement.

In a single environment, only **one** renderer can be installed. That one version must meet both constraints:

- `catalog` accepts renderer **2.8** up to but excluding **3.0**.
- `receipts` accepts **2.10** up to but excluding **2.12**.

An **inclusive** lower bound permits equality, so 2.8 itself is fine for `catalog`. An **exclusive** upper bound rejects it, so 3.0 is not. In Python, the chained comparison `low <= version < high` says exactly this.

Version numbers aren't decimals, and they aren't text. Compare them as **integer pairs**, left to right: `(2, 10)` versus `(2, 8)` compares 2 with 2, finds them equal, then compares 10 with 8, so `(2, 10)` is larger. Text compares character by character, and `"2.10"` comes before `"2.8"` because the character `1` comes before `8`. Our pairs model versions with exactly two nonnegative parts. Real packaging rules also handle pre-releases, longer versions and other forms.

**Predict.**

```quiz
What does `(2, 10) < (2, 8)` evaluate to?
* `False`
- `True`
- It raises `TypeError`
```

```quiz
What does `"2.10" < "2.8"` evaluate to?
- `False`, because 10 is greater than 8
* `True`, because the character `1` comes before `8`
- It raises `TypeError`
```

## 2 · Find the viable builds

Each row pairs a version with the set of target labels that have an approved **prebuilt** file. Meridian's policy forbids building from source, so a version with no file for your target can't be used. Predict which versions satisfy both ranges, then predict which of those remain for `arm`.

```python
builds = [((2, 8), {"arm"}), ((2, 10), {"x86"}),
          ((2, 11), {"arm"}), ((2, 12), {"arm"})]
for version, targets in builds:
    catalog = (2, 8) <= version < (3, 0)
    receipts = (2, 10) <= version < (2, 12)
    if catalog and receipts:
        print(version, "arm" in targets)
```

The loop prints only versions that meet both ranges. `(2, 8)` meets `catalog` but fails `receipts`, whose lower bound is `(2, 10)`. `(2, 10)` and `(2, 11)` meet both, so they print: `(2, 10) False`, because its only file is for `x86`, and `(2, 11) True`. `(2, 12)` meets `catalog` but equals the **exclusive** upper bound of `receipts`, so it's out.

So 2.10 and 2.11 both meet the numeric requirements, and only 2.11 offers an approved `arm` build. The target labels are simplified. A real compiled extension also needs a file built for a compatible interpreter, binary interface (ABI) and operating system.

**Predict.**

```quiz
If `receipts` changed its upper bound to `(2, 13)`, which versions would print?
- Only `(2, 11)`
- `(2, 8)` through `(2, 12)`
* `(2, 10)`, `(2, 11)` and `(2, 12)`
```

```quiz
Why is `(2, 12)` rejected even though its `arm` file exists?
* The `receipts` upper bound excludes 2.12 itself
- `catalog` doesn't accept versions above 2.11
- Files for `arm` can't be used with `receipts`
```

## 3 · Explain a failed search

Here are two different ways to end up with nothing.

**A missing build.** Remove `arm` from 2.11. The version ranges still overlap, at 2.10 and 2.11, but no approved file exists for `arm` in that overlap. The constraints aren't contradictory; the right file is missing. The remedies are an approved build for the target, or a different, supported deployment target.

**A contradiction.** Restore the original builds, and change `receipts` to require at least 3.0 but below 4.0. Now `catalog` demands below 3.0 and `receipts` demands at least 3.0. **No version** can meet both, so no build of 2.11, for any platform, can help. The earlier decision that now fails is the choice of this `catalog` release.

A **resolver**, such as the one in pip, searches for one version of every package that satisfies all the constraints together. When a later requirement rules out an earlier choice, it can go back and try a different candidate for that earlier choice. This is called **backtracking**. Suppose an older `receipts` release still accepts renderer 2.11. Choosing it could be allowed if it supports everything Meridian uses from `receipts`. But it's a real change, so repeat the application tests that exercise receipts, such as printing a sample receipt, before you accept it.

**Predict.**

```quiz
`catalog` needs renderer below 3.0, and `receipts` needs at least 3.0. Would an extra `arm` file for 2.11 fix this?
- Yes: more files always widen the choices
* No: the ranges don't overlap, so no version fits
- Only if it's built from source
```

```quiz
A resolver drops its first choice of `receipts` and tries an older release that accepts renderer 2.11. What is it doing?
- Building renderer from source
- Ignoring the `receipts` constraint
* Backtracking
? Revisiting an earlier choice to satisfy all constraints together.
```

## 4 · Worked example: eligible versions for one target

`eligible` returns every version that fits all the ranges and has a file for one target. It collects matches in a set, so duplicates disappear, and then sorts them, so the order of the input doesn't matter. The first two lines repeat the comparison from Section 1. Predict all seven lines, then press **Show example output**.

```runbox
# Worked example: eligible versions for one target
builds = [((2, 8), {"arm"}), ((2, 10), {"x86"}),
          ((2, 11), {"arm"}), ((2, 12), {"arm"})]
catalog = ((2, 8), (3, 0))
receipts = ((2, 10), (2, 12))

def eligible(builds, ranges, target):
    found = set()
    for version, targets in builds:
        fits = all(low <= version < high for low, high in ranges)
        if fits and target in targets:
            found.add(version)
    return sorted(found)

print(sorted(["2.8", "2.10", "2.11"]))
print(sorted([(2, 8), (2, 10), (2, 11)]))
print("arm:", eligible(builds, [catalog, receipts], "arm"))
print("x86 reversed:", eligible(builds[::-1], [catalog, receipts], "x86"))
print("riscv:", eligible(builds, [catalog, receipts], "riscv"))
extra = builds + [((2, 12), {"x86"})]
print("x86 with a 2.12 file:", eligible(extra, [catalog, receipts], "x86"))
print("receipts needs 3.x:", eligible(builds, [catalog, ((3, 0), (4, 0))], "arm"))
```

```output
['2.10', '2.11', '2.8']
[(2, 8), (2, 10), (2, 11)]
arm: [(2, 11)]
x86 reversed: [(2, 10)]
riscv: []
x86 with a 2.12 file: [(2, 10)]
receipts needs 3.x: []
```

Text sorting puts `'2.8'` last; tuple sorting puts `(2, 8)` first. Reversing the input with `builds[::-1]` makes no difference to the result, because the set and `sorted` decide the order. A target with no releases, `riscv`, gives an empty list rather than an error.

Look at the last two lines. Adding an otherwise compatible `x86` file at exactly 2.12 changes nothing, because a new file can't override a **declared** upper bound: 2.12 still fails `receipts`. And when `receipts` needs 3.x, the result is empty for every target. Both of those empty results, and the `riscv` one, look alike. Their causes differ, though, so a good report says **why** a list is empty: no overlap in the ranges, or no file for the target.

## 5 · Compatible builds on one card

**Predict.**

```quiz
`eligible` returns `[]` for `arm` after you remove `arm` from 2.11. Which remedy fits?
* Get an approved `arm` build in the overlap, or choose a supported target
- Loosen `catalog` so it accepts 3.0
- Install 2.12, which has an `arm` file
```

| Question | Python check | Today's answer |
|---|---|---|
| Does a version fit a range? | `low <= version < high` | 2.12 fails `receipts`; 2.8 passes `catalog` |
| Which version is newer? | compare integer tuples | `(2, 10) > (2, 8)`, though `"2.10" < "2.8"` |
| Does it fit every component? | `all(...)` over the ranges | 2.10 and 2.11 |
| Is there a file for the target? | `target in targets` | only 2.11 for `arm` |
| Why is the result empty? | check ranges, then files | contradiction vs missing build |

The rule for the day: **compare versions as numbers, check every range at once, and when nothing fits, say whether the ranges contradict each other or the right file is missing.**

**Independent practice** Write `overlap(ranges)` that returns the combined `(low, high)` pair, using the largest lower bound and the smallest upper bound, or `None` when `low >= high`. Predict its result for `[catalog, receipts]` and for `[catalog, ((3, 0), (4, 0))]`, then check. Use it to make `eligible` print `"no overlap"` or `"no file"` instead of returning an empty list without a reason. Finally, explain in one sentence why sorting the strings `"3.9"` and `"3.10"` would pick the wrong newest Python.

## 6 · Exit ticket

In two or three sentences: **Explain why a list of individually installable packages can still fail as one environment. Give a different remedy for a contradictory range and for a missing platform build.** Save your answer to `submissions/lesson_065_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Common sequence operations](https://docs.python.org/3/library/stdtypes.html#common-sequence-operations) in the Python standard library, including the paragraph on how sequences of the same type compare **lexicographically**, element by element. Pairs with Sections 1 and 4. For the resolver, skim [pip dependency resolution](https://pip.pypa.io/en/stable/topics/dependency-resolution/), especially the part on backtracking.

**Coming up:** HW-025, shared renderer choices, is due **{date:homework-HW-025}, 11:59 p.m. CT**; its `choices` function builds on today's `eligible`. On {date:class-L066}, continue with [Lesson 066: detecting environment drift](class_066.html).

Python Standard Library · Common sequence operations | https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
