---
format: deep
prereq: Lesson 067 (build roles and metadata), Lesson 065 (version ranges and compatible builds) and Lesson 014 (tuples and unpacking).
recall-answer: The version has **two sources**, a static value and a dynamic one, which the packaging specification treats as an **error**. Keep the literal alone, or remove it and let the backend supply the version. The Section 2 loop printed `[]` for that record, so it missed the conflict.
recall-check: ["two|both|conflict|error|competing|duplicate|twice"]
---
**What you'll be able to do after this lesson**

- Tell a **source distribution** from a **wheel**, and say which one may need a build on arrival.
- Split a wheel filename from the right into its **Python**, **ABI** and **platform** tags.
- Check the three tags **as one unit** against a target's accepted list.
- Compare `Requires-Python` with integer version pairs, not strings.
- Separate a compatibility claim from the installation layout and the release contents.

**Recall · 2 minutes** In Lesson 067, a project supplies `version = "1.2"` and also lists `version` in `dynamic`. What is wrong with that, and what did the Section 2 loop print for it?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: decide what arrives

Yesterday the backend prepared a release. One branch received a `.tar.gz` file and the other a `.whl` file. Which branch may need to **build** before it can install anything? The branch with the `.tar.gz`: it holds source, so an installer must run the build backend on that machine first.

Today you'll read a wheel's three compatibility fields, compare them with what a target accepts, and keep compatibility apart from installation layout and from the release review.

## 1 · Compare two distributions

A **source distribution**, or sdist, carries source and packaging information for building. A **wheel** is a built distribution that an installer can unpack without running the project's source build at installation time. A wheel may contain Python code alone or compiled extensions. Either kind still depends on compatible requirements.

Read `meridian_notice-1.2-cp312-cp312-win_amd64.whl` **from the right**:

- `win_amd64` is the **platform** tag: 64-bit Windows on x86-64.
- The middle `cp312` is the **ABI** tag. An application binary interface is the compiled interface that extension code depends on, here CPython 3.12's.
- The left `cp312` is the **Python** tag: CPython 3.12.

Compare `py3-none-any`: a generic Python 3 build with no specific ABI or platform requirement. Metadata such as `Requires-Python` can narrow eligibility further, even when the tags fit.

**Predict.**

```quiz
In `cp312-cp312-win_amd64`, which field names the platform?
* `win_amd64`, the last one
- The first `cp312`
- The second `cp312`
```

```quiz
A managed desktop has no build tools. Which file should its branch prefer?
* A wheel whose tags and requirements fit the desktop
- The `.tar.gz` source distribution
- Either one, since both contain the same code
```

## 2 · Check the tags as a unit

The receiving branch supplies a tiny list of accepted tag triples. We assume well-formed filenames with one value per field. Predict whether each file qualifies, using this list alone.

```python
accepted = {("py3", "none", "any"), ("cp312", "cp312", "win_amd64")}
files = ["notice-1.2-py3-none-any.whl",
         "notice-1.2-cp312-cp312-win_amd64.whl",
         "notice-1.2-cp312-none-win_amd64.whl"]
for filename in files:
    stem = filename.removesuffix(".whl")
    label, python, abi, platform = stem.rsplit("-", 3)
    print(python, abi, platform, (python, abi, platform) in accepted)
```

The output is `py3 none any True`, `cp312 cp312 win_amd64 True` and `cp312 none win_amd64 False`. `.removesuffix(".whl")` drops the extension, and `.rsplit("-", 3)` splits at most three times, **counting from the right**, so exactly four pieces come back. Splitting from the right matters: a wheel name can carry an optional build number before the tags, and the leftover pieces all stay together in `label`.

The first two triples are listed. Every individual word in the third, `cp312`, `none` and `win_amd64`, occurs somewhere in the accepted set, yet that **combination** is absent, so the tuple test says `False`. The result describes this toy policy only. Real tags can encode several choices in one field, and a real target may accept many triples.

**Predict.**

```quiz
What does `"a-b-c-d-e".rsplit("-", 3)` return?
* `['a-b', 'c', 'd', 'e']`
- `['a', 'b', 'c', 'd-e']`
- `['a', 'b', 'c', 'd', 'e']`
```

```quiz
Why is the third file rejected even though each of its words appears in `accepted`?
* The test checks the whole triple, and that triple isn't in the set
- `none` is not a valid ABI tag
- `rsplit` puts `cp312` in the wrong variable
```

## 3 · Diagnose: the tags fit, but the review fails

A wheel's `.dist-info` directory includes **METADATA** for the project, **WHEEL** for the distribution format and **RECORD** for installed file information. The `Root-Is-Purelib` field in WHEEL controls which installation scheme receives the archive root: `true` selects **purelib**, and `false` selects **platlib**. Those are installation destinations. The filename's platform tag is a separate compatibility claim.

Compare an expected manifest that holds the formatter, its metadata and a required license file with a build that is missing the license. A set difference shows the gap in each direction.

```runbox
# Manifest check: what the release review expected to ship
expected = {
    "meridian_notice/format.py",
    "meridian_notice-1.2.dist-info/METADATA",
    "meridian_notice-1.2.dist-info/WHEEL",
    "meridian_notice-1.2.dist-info/RECORD",
    "meridian_notice-1.2.dist-info/licenses/LICENSE",
}
shipped = expected - {"meridian_notice-1.2.dist-info/licenses/LICENSE"}
print(sorted(expected - shipped))
print(sorted(shipped - expected))
```

```output
['meridian_notice-1.2.dist-info/licenses/LICENSE']
[]
```

The first line lists what is missing, and the second lists anything unexpected. The target may accept the tags while the release review still fails. Record the missing evidence, and ask the assigned reviewer to check the redistribution terms: a filename alone can't tell you what the license allows.

**Predict.**

```quiz
`Root-Is-Purelib` is `false`. Where does the archive root go?
* platlib
- purelib
- The platform named in the tag
```

```quiz
The tags match the target, but the license file is missing. What follows?
* The review records the gap and holds the release for the assigned reviewer
- The wheel is approved, because the tags fit
- The tags must be changed to `none`
```

## 4 · Worked example: tags and Requires-Python

The receiver runs Python 3.12. One file is correctly tagged, but its metadata requires 3.13 or newer. A second condition compares **integer version pairs**: tuples compare item by item, so `(3, 12) >= (3, 13)` is `False`. One name also carries a build number. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: tags and Requires-Python, checked separately
accepted = {("py3", "none", "any"), ("cp312", "cp312", "win_amd64")}
running = (3, 12)
files = [
    ("notice-1.2-py3-none-any.whl", (3, 12)),
    ("notice-1.3-py3-none-any.whl", (3, 13)),
    ("notice-1.2-1-cp312-cp312-win_amd64.whl", (3, 8)),
    ("notice-1.2-cp312-none-win_amd64.whl", (3, 8)),
]
for filename, minimum in files:
    label, *tags = filename.removesuffix(".whl").rsplit("-", 3)
    fits_tags = tuple(tags) in accepted
    fits_python = running >= minimum
    print(label, "-".join(tags), fits_tags, fits_python)
print("3.9" >= "3.12", (3, 9) >= (3, 12))
```

```output
notice-1.2 py3-none-any True True
notice-1.3 py3-none-any True False
notice-1.2-1 cp312-cp312-win_amd64 True True
notice-1.2 cp312-none-win_amd64 False True
True False
```

Only the first and third files pass both checks. Version 1.3 has fine tags but needs 3.13, and the last file fails on tags alone. The build number `1` stays in `label`, because `rsplit` worked from the right. The final line is the trap: as **strings**, `"3.9"` sorts after `"3.12"` because `"9"` comes after `"1"`, while the integer pairs give the right answer.

Now change only the minimum for version 1.3 to `(3, 12)`, and predict its line. A passing result still doesn't prove that a compiled extension works on the target: only running it there can show that.

## 5 · Wheels on one card

**Predict.**

```quiz
Which check would wrongly accept a wheel that needs Python 3.12 on a 3.9 machine?
* Comparing the strings `"3.9" >= "3.12"`
- Comparing the tuples `(3, 9) >= (3, 12)`
- Checking the tag triple
```

| Evidence | Where it lives | What it settles |
|---|---|---|
| Python, ABI and platform tags | the filename, read from the right | whether the target accepts this build |
| `Requires-Python` | METADATA | which interpreters may install it |
| `Root-Is-Purelib` | WHEEL | purelib or platlib, an installation destination |
| file list | the archive and RECORD | whether the reviewed contents are present |
| license terms | the reviewer's decision | whether distribution is allowed |

The rule for the day: **compare the tag triple as one unit, compare versions as numbers, and treat layout and contents as separate questions from compatibility.**

**Independent practice** Write a function `eligible(filename, minimum, accepted, running)` that returns `True` only when the triple is accepted and the running version meets the minimum. Test a correctly tagged file that requires 3.13 on a 3.12 receiver, then change only the minimum to 3.12. Explain in one sentence why a passing result doesn't prove a compiled extension works.

## 6 · Exit ticket

In two or three sentences: **Write the three tag fields in filename order. Give one reason to distribute a wheel and one reason to keep a source distribution. Name the record you would inspect for the root installation destination.** Save your answer to `submissions/lesson_068_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`str.rsplit`](https://docs.python.org/3/library/stdtypes.html#str.rsplit) in the standard library. Compare it with `str.split` when `maxsplit` is given. Then skim the [compatibility tag fields](https://packaging.python.org/en/latest/specifications/platform-compatibility-tags/) in the packaging specifications. Pairs with Sections 2 and 4.

**Coming up:** HW-026, the notice metadata review, is due **{date:homework-HW-026}, 11:59 p.m. CT**. On {date:class-L069}, finish the pack with [Lesson 069: evidence for a release](class_069.html).

Python Standard Library · str.rsplit | https://docs.python.org/3/library/stdtypes.html#str.rsplit
