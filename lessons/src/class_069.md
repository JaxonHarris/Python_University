---
format: deep
prereq: Lesson 068 (inspecting a wheel), Lesson 037 (Unicode and UTF-8 budgets) and Lesson 035 (repeatable tests).
recall-answer: Its tags were accepted, but its **`Requires-Python` minimum is 3.13** while the receiver runs 3.12, so `running >= minimum` was `False`. The string comparison `"3.9" >= "3.12"` returns **`True`**, which is wrong, because strings compare character by character. Integer pairs such as `(3, 9) >= (3, 12)` give the right answer.
recall-check: ["3\\.13|13|requires-python|minimum|newer|python version", "true"]
---
**What you'll be able to do after this lesson**

- Say what a **SHA-256 digest** identifies, and what it can't tell you.
- Compare a received file's digest with a **trusted record** for that exact artifact.
- Explain how **provenance** and a signed **attestation** connect an artifact to a source and a build.
- Separate the **evidence** for a release from the **authority** to distribute it.
- Report every failed check by name, instead of stopping at the first one.

**Recall · 2 minutes** In Lesson 068, the tags of `notice-1.3-py3-none-any.whl` were accepted, yet the worked example still rejected the file. Why? And what does `"3.9" >= "3.12"` return?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: two files with the same name

A branch tested a wheel on Wednesday. On Thursday a colleague rebuilt it from the same tag and proposed uploading the new file. It has the same project name, the same version and the same tags. Would Wednesday's test report cover it? Not automatically. The report covers the bytes that were tested, and nobody has shown yet that Thursday's file holds the same bytes.

Today you'll compare artifact bytes, trace a release claim back to its source, and defend a hold or a recommendation for review. Everything stays on paper or in small byte strings. You won't sign, upload or publish anything.

## 1 · Identify the object under review

An **artifact** is the actual file produced by the build. A **SHA-256 digest** is a fixed-length fingerprint of its bytes: change a single byte and the digest changes completely. Anyone with the file can compute a digest, so a digest on its own proves nothing about who made the file. To check a received copy, compare the **entire** digest with an independently trusted record for that exact artifact, such as the digest written into the test log when the file was tested.

**Provenance** describes where the artifact came from. For Meridian it includes the source revision, the build workflow and the output digest. A signed **attestation** can link a statement about that output to a verified identity. A reviewer still has to check two things: that the signature is valid, and that the identity, workflow and source satisfy Meridian's policy. A valid signature on an unrelated file can't establish approval for this one.

**Predict.**

```quiz
Thursday's rebuild has the same name, version and tags as Wednesday's tested wheel. What would show that the test report covers it?
* Its full SHA-256 digest equals the digest recorded for the tested file
- Its filename matches the tested filename
- Its version number matches the release tag
```

```quiz
An attacker could compute a SHA-256 digest for any file. What does a signed attestation add?
* It links a statement about that digest to a verified identity and build, which a reviewer checks against policy
- It makes the digest shorter and easier to compare
- It proves the code inside the file is correct
```

## 2 · Find the untested rebuild

Use two tiny byte strings in place of files. The trusted test log in this exercise belongs to the first byte string. Predict the effect of adding one newline. Here both candidate labels refer to the same fictional release number.

```python
from hashlib import sha256
tested = b"notice 1.2"
recorded = sha256(tested).hexdigest()
for label, blob in [("copy", tested), ("rebuild", tested + b"\n")]:
    observed = sha256(blob).hexdigest()
    print(label, observed == recorded, len(observed))
```

The output is `copy True 64` and `rebuild False 64`. `sha256(...)` takes **bytes**, which is why the literals start with `b`, and `.hexdigest()` returns the digest as a string of hexadecimal characters. SHA-256 produces 256 bits, and each hexadecimal character carries 4 of them, so every digest has 64 characters no matter how big the input is. The copy holds identical bytes, so its digest equals the recorded one. The rebuild differs by a single newline at the end, and its digest is completely different.

The digest alone can't tell you who made the change, why it happened or whether the software is correct. The loop compares bytes using hashes. It performs no signature verification, and it has no idea whether the newline matters to anyone. All it settles is that the rebuild is **not** the file that was tested.

**Predict.**

```quiz
What is `len(sha256(b"").hexdigest())`?
* `64`
- `0`
- `32`
```

```quiz
The rebuild's digest differs from the recorded one. What can you conclude?
* The bytes differ from the tested file, so the earlier test report doesn't cover it
- The rebuild contains a bug
- Someone tampered with the rebuild on purpose
```

## 3 · Diagnose: a log keyed by name

A helpful teammate keeps the test log as a dictionary from filename to recorded digest. When the rebuild arrives, they look up its name, find it, and mark it as tested. Run the same check, then compare the bytes as well.

```runbox
# Diagnosis: the log is keyed by name, but the review is about bytes
from hashlib import sha256
tested_log = {"meridian_notice-1.2-py3-none-any.whl": sha256(b"notice 1.2").hexdigest()}
name = "meridian_notice-1.2-py3-none-any.whl"
rebuild = b"notice 1.2\n"
print(name in tested_log)
print(sha256(rebuild).hexdigest() == tested_log[name])
print(tested_log[name][:12], sha256(rebuild).hexdigest()[:12])
```

```output
True
False
12f301dbc3ae 9c486863e0e7
```

The name check says `True`, because the rebuild carries the same name. The byte check says `False`. The last line shows the first 12 characters of each digest only so you can see they differ: a real comparison always uses the whole string. The teammate's mistake was to answer a question about **bytes** with a fact about **names**. The repair is to look up the name and then compare the full digest of the candidate's bytes with the recorded one.

Now trace the release path on paper. A frontend calls Hatchling. A test job inspects the produced wheel and records its digest. A trusted workflow signs a statement about that file. A release lead checks the expected identity, source revision, digest, manifest, tests and destination. An uploader such as Twine would then transfer the approved distributions to a selected index. Treat every upload as a paper step.

Meridian authorizes an **internal index** only. If a configuration selects a public destination, stop, even if the artifact matches. A public release would need a separate rights review, a separate approval and its own destination checks. Never paste credentials into a report.

**Predict.**

```quiz
The name lookup succeeds but the digests differ. What should the review record?
* A hold: these bytes weren't tested, so they need fresh tests and provenance
- A pass, because the log already contains this filename
- A pass, because only a newline changed
```

```quiz
The artifact matches its tested digest, but the upload configuration points to a public index. What follows?
* Stop the upload: the destination isn't approved, and only the release lead can authorize a change of scope
- Upload it, because the bytes are verified
- Remove the credentials from the configuration and upload anyway
```

## 4 · Worked example: name every failed check

Each reviewer reports one flag: matching bytes, verified provenance, passing tests and an approved destination. Assume the flags come from separate reviewers. The function below returns the **names** of every failed check, so a rebuild with two problems reports both. It accepts only the value `True`: a missing flag or a stray `1` counts as a failure. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: name every failed check
def failed_checks(evidence):
    required = ["bytes", "provenance", "tests", "destination"]
    return [check for check in required if evidence.get(check) is not True]

copy = {"bytes": True, "provenance": True, "tests": True, "destination": True}
cases = {
    "copy": copy,
    "rebuild": dict(copy, bytes=False, provenance=False),
    "failed test": dict(copy, tests=False),
    "public index": dict(copy, destination=False),
    "half filled": {"bytes": True, "tests": 1},
}
for label, evidence in cases.items():
    print(label, failed_checks(evidence) or "ready for the release lead")
```

```output
copy ready for the release lead
rebuild ['bytes', 'provenance']
failed test ['tests']
public index ['destination']
half filled ['provenance', 'tests', 'destination']
```

`dict(copy, bytes=False, provenance=False)` makes a new dictionary from `copy` with two values replaced, so `copy` itself never changes. An empty list is falsy, so `or` prints the message only when nothing failed. The rebuild fails on bytes and provenance together, and a report that stopped at the first failure would hide the second. The `half filled` case is the trap: `.get()` returns `None` for the missing keys, and `1 is not True` is `True`, so `1` doesn't count as a pass. A reviewer who meant "yes" should record `True`.

Notice the wording of the success message. Even a clean result means **ready for the release lead**, not "approved". The checks collect evidence. Authority to distribute stays with the person who owns the decision. Now add a fifth flag, `license`, to `required`, and predict which of the five cases change.

## 5 · Release evidence on one card

**Predict.**

```quiz
`failed_checks` returns an empty list for a candidate. What has that established?
* The four recorded checks passed, so the candidate can go to the release lead for a decision
- The candidate is approved for public release
- The software inside is free of bugs
```

| Evidence | Who provides it | What it settles |
|---|---|---|
| SHA-256 digest of the candidate | anyone with the file | which bytes are under review |
| recorded digest in the test log | the test job | which bytes were tested |
| signed attestation | a trusted build workflow | which identity, source and workflow produced the file |
| test results | the test reviewer | whether the tested file behaved as expected |
| approved destination | the release lead | where the file may go |

The rule for the day: **compare the whole digest with a trusted record for those exact bytes, report every failed check by name, and leave the decision to distribute with the person who owns it.**

**Independent practice** Write a function that takes three Boolean inputs for matching bytes, verified provenance and passing tests, and returns the names of every failed check. Test an unverified rebuild and a copy with a failed test. Then add a fourth flag for the approved destination, and keep the earlier tests meaningful by passing `True` for it. Explain in one sentence why a passing result is a recommendation for review, not an approval.

## 6 · Exit ticket

In two sentences: **Write an update to the release lead about Thursday's rebuild. Include what the comparison lets you conclude, the next piece of evidence you need, and who may authorize distribution.** Save your answer to `submissions/lesson_069_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the [hashlib usage](https://docs.python.org/3/library/hashlib.html#usage) section of the standard library. Find `update()`, `digest()` and `hexdigest()`, and note what `update()` does when called twice. Then skim [PyPI digital attestations](https://docs.pypi.org/attestations/) for what an attestation binds together. Pairs with Sections 2 and 4.

**Coming up:** HW-026, the notice metadata review, is due **{date:homework-HW-026}, 11:59 p.m. CT**. The Pack 23 lab, Meridian release evidence, and the Pack 23 quiz are on **{date:lab-Week-23}**. Pack 24 starts on {date:class-L070} with [Lesson 070: find the first wrong update](../week_24/class_070.html).

Python Standard Library · hashlib usage | https://docs.python.org/3/library/hashlib.html#usage
