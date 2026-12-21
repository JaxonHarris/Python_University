# Pack 23 · From source to a reviewed release

Meridian Library is packaging a notice formatter for two branches. Bring Pack 22’s distinction between requirements and observed artifacts, set operations, byte strings and unittest. Use Python or trace on paper. All examples use synthetic data. No real builds, signing, uploads, credentials or installations are needed.

## Classes

Each lesson takes about 30 minutes. Predict results on paper, use the lesson timer and finish with your exit ticket. Allow 5–10 minutes per reading outside class. Python references checked Dec 17, 2026.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal, then change and run yourself.

| Lesson | Paper copy | Official reading |
|---|---|---|
| [L067 · Build roles and metadata](class_067.html) | [Print](lesson_067_printable.html) | [Set operations](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset) |
| [L068 · Inspecting a wheel](class_068.html) | [Print](lesson_068_printable.html) | [str.rsplit](https://docs.python.org/3/library/stdtypes.html#str.rsplit) |
| [L069 · Evidence for a release](class_069.html) | [Print](lesson_069_printable.html) | [hashlib usage](https://docs.python.org/3/library/hashlib.html#usage) |

## L067 · Read a build request

Study this fictional pyproject.toml on paper. Assume a matching meridian_notice package, a README.md and a LICENSE file are present. The dependency is invented. Do not install it.

```toml
[build-system]
requires = ["hatchling>=1.26"]
build-backend = "hatchling.build"

[project]
name = "meridian_notice"
version = "1.2"
requires-python = ">=3.12"
readme = "README.md"
license = "MIT"
license-files = ["LICENSE"]
dependencies = ["meridian-layout>=2,<3"]
```

In the classroom review, compare the metadata and actual files with the declared license and the rights reviewer’s decision. A declaration is a claim to verify. A build can publish README text as its description without including the original README as a separate wheel file.

## Reference shelf

Checked Dec 17, 2026. Use these sections for further study. Treat every command as a paper example.

- L067 · [Project metadata](https://packaging.python.org/en/latest/specifications/pyproject-toml/), [PEP 517 build hooks](https://peps.python.org/pep-0517/) and [legacy setup.py usage](https://packaging.python.org/en/latest/discussions/setup-py-deprecated/).
- L068 · [Wheel installation and file contents](https://packaging.python.org/en/latest/specifications/binary-distribution-format/) and [compatibility tag fields](https://packaging.python.org/en/latest/specifications/platform-compatibility-tags/).
- L069 · [Packaging Python projects](https://packaging.python.org/en/latest/tutorials/packaging-projects/) and [PyPI digital attestations](https://docs.pypi.org/attestations/).

## Work to submit

| Task | Conditions |
|---|---|
| [HW-026 · Notice metadata review](hw_026.py) | 30 minutes, open-book |
| [Lab · Meridian release evidence](lab_week_23.py) | 60–90 minutes, open-book |
| [Quiz · 10 questions, timed and auto-checked](quiz_week_23.html) | Timed, closed-book, one try. Take it after the lab. |

Before the lab, sketch how evidence follows a single file through testing and review. Review with the [12-card deck](flashcards_week_23.tsv). See [course policies](../../POLICIES.md).
