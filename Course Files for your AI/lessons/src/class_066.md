---
format: deep
prereq: Lesson 065 (version ranges and compatible builds), Lesson 015 (sets and set operations) and Lesson 009 (dictionaries and `.get()`).
recall-answer: Removing `arm` from 2.11 left a **missing build**: the ranges still overlapped at 2.10 and 2.11, but no approved `arm` file existed there. Requiring receipts 3.x made a **contradiction**: catalog needs below 3.0 and receipts needs at least 3.0, so **no version** fits, and no extra file can help.
recall-check: ["missing|no file|build|arm", "contradict|overlap|no version|conflict"]
---
**What you'll be able to do after this lesson**

- Separate declared requirements, a resolved selection (a lockfile) and an observed inventory, and say what each one is evidence of.
- Compare two inventories with the union of their keys, so no name is skipped.
- Report missing, different and unexpected packages, and explain why an audit of approved names alone misses additions.
- Give a reason to choose between venv with pip, Poetry, uv and Conda for a given team.
- Write a decision rule that holds a rebuild when anything differs, and add an independent requirement it can't miss.

**Recall · 2 minutes** In Lesson 065, `eligible` returned an empty list both when 2.11 lost its `arm` file and when `receipts` required 3.x. Name the cause of each empty result.

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: tomorrow's rebuild

The library approved renderer 2.11. Next week, a newer compatible build appears. If the team keeps only broad version ranges, must a fresh resolution pick the same versions? No: a resolver picks from whatever is available **when it runs**, so the same ranges can produce a different selection next week.

Today you'll compare a reviewed selection with an observed environment, report the differences, and write a reproducibility decision. As before, every record is invented.

## 1 · Intent, selection and evidence

Three kinds of record are easy to mix up:

- **Declared requirements.** A project can declare the dependencies it allows, as ranges, in `pyproject.toml`. That's **intent**: what the project permits.
- **A resolved selection.** A resolver picks one compatible version of every package, including dependencies of dependencies. A **lockfile** can record those choices and information about the files. Some lockfiles describe several targets using conditions, such as "only on Windows"; select the entries that apply to your target before comparing.
- **An observed inventory.** A list of what is actually installed where a launcher runs. That's **evidence** about one environment at one moment.

The same version label can have several files, for different platforms or rebuilt artifacts. So record the target, the interpreter, the tool version, the approved sources and the artifact identifiers, such as file hashes, alongside the selection. A version comparison helps you diagnose drift. It can't prove that two files are identical, and it can't prove that the service behaves correctly.

**Predict.**

```quiz
`pyproject.toml` says `renderer>=2.10,<2.12`. What does that record tell you?
- That renderer 2.11 is installed
* Which versions the project allows, not which one is installed
- That every machine will get the same version
```

```quiz
Two environments both report renderer 2.11. What does that prove on its own?
- That the installed files are byte-for-byte identical
- That the report prints correctly
* Only that the labels match
? The files and the behavior still need checks.
```

## 2 · Compare the records

These dictionaries model one approved target after any conditions have been applied. Both map package names to exact version labels. Meridian's reporting policy asks for **missing**, **different** and **unexpected** entries. Predict the names in output order, with the values on each line.

```python
approved = {"catalog": "4.0", "renderer": "2.11", "font": "1.0"}
observed = {"catalog": "4.0", "renderer": "2.10", "preview": "1.0"}
for name in sorted(approved.keys() | observed.keys()):
    if approved.get(name) != observed.get(name):
        print(name, approved.get(name, "-"), observed.get(name, "-"))
```

Dictionary key views support set operations, so `approved.keys() | observed.keys()` is the **union**: every name in either mapping. That's why `font` and `preview` are checked even though each appears in only one mapping. `sorted` puts the names in alphabetical order, which keeps the report stable however the dictionaries were built. `catalog` matches, so it's skipped. Three lines print: `font 1.0 -`, `preview - 1.0` and `renderer 2.11 2.10`.

In the comparison, `.get(name)` with no default returns `None` for a missing name. Every real value here is a string, so `None` can't be confused with an installed version, and a missing name always counts as a difference. In the `print`, the default `"-"` makes the gap visible in the report. Renderer appears once, with both values side by side.

**Predict.**

```quiz
Which entry in the output is **unexpected**: installed but never approved?
* `preview`
- `font`
- `renderer`
```

```quiz
If the loop used `for name in sorted(approved):` instead, which line would disappear?
- `font 1.0 -`
* `preview - 1.0`
- `renderer 2.11 2.10`
```

## 3 · Choose a tool for a reason

Several tools cover different parts of the job:

- **venv** provides isolation: a separate place for packages.
- **pip** installs Python packages and resolves their dependencies. A fully pinned requirements list with hashes, installed with hash checking, can repeat a reviewed selection.
- **Poetry** manages Python projects and records its selections in `poetry.lock`.
- **uv** offers project and environment workflows, and records selections in `uv.lock`.
- **Conda** can manage a Python runtime and native libraries alongside Python packages. An `environment.yml` may list only broad requirements, so inspect its contents before you claim it reproduces anything exactly.

Choose for a reason, not by habit. A Python-only team that already reviews Poetry lock changes gains from staying with that workflow: its reviewers already know how to read the diffs, and nothing new has to be supported. For a second service that needs a native library, Conda might be justified. The evidence would be: are approved builds of that library available for your targets, can the team support Conda, and is that worth the cost of maintaining two toolchains?

Here's the diagnosis Meridian faces. A colleague copies the `.venv` folder from a laptop to the server. It may contain absolute paths to the laptop's base Python, and compiled files built for the laptop's platform. Even if it starts, nobody can tell which reviewed selection it represents. Rebuild it on the server from the lock or pinned list instead, then check it.

**Predict.**

```quiz
Why is copying a virtual environment folder to another machine a poor way to reproduce it?
- Virtual environments can't contain more than one package
- Copying deletes the lockfile
* It can point at the old machine's base Python and hold files built for another platform
```

```quiz
A Python-only team already reviews `poetry.lock` changes in every pull request. What's one benefit of staying with Poetry?
* Reviewers already know how to read the lock diffs, and no new toolchain is needed
- Poetry can install native C libraries that pip can't
- A lockfile makes service tests unnecessary
```

## 4 · Worked example: a drift check that returns evidence

A report that only prints can't feed a decision. `changed` returns the list of names that differ, and `hold` turns it into a decision: under a strict policy, **any** difference holds the rebuild for review. `hold` also checks an **independent** requirement: the approved record itself must include `catalog`. Predict all six lines, then press **Show example output**.

```runbox
# Worked example: a drift check that returns evidence
approved = {"catalog": "4.0", "renderer": "2.11", "font": "1.0"}
observed = {"catalog": "4.0", "renderer": "2.10", "preview": "1.0"}

def changed(approved, observed):
    names = sorted(approved.keys() | observed.keys())
    return [name for name in names if approved.get(name) != observed.get(name)]

def hold(approved, observed, required=("catalog",)):
    absent = [name for name in required if name not in approved]
    return bool(changed(approved, observed) or absent)

print(changed(approved, observed))
print("missing:", sorted(approved.keys() - observed.keys()))
print("unexpected:", sorted(observed.keys() - approved.keys()))
print("identical:", changed(approved, dict(approved)), hold(approved, dict(approved)))
print("both empty:", changed({}, {}), hold({}, {}))
print("approved names only:", [name for name in approved
                                if approved[name] != observed.get(name)])
```

```output
['font', 'preview', 'renderer']
missing: ['font']
unexpected: ['preview']
identical: [] False
both empty: [] True
approved names only: ['renderer', 'font']
```

The set differences split the categories: `approved.keys() - observed.keys()` is what's **missing**, and the reverse is what's **unexpected**. Identical mappings produce no changes and no hold.

The `both empty` line is the trap. Two empty mappings have no differences, so `changed` alone would approve them, yet the application can't run without `catalog`. The independent requirement catches it: `hold` returns `True`. The last line shows the other trap. An audit that loops over only the approved names finds `renderer` and `font`, in the approved mapping's order, but never sees `preview`. Unexpected additions are invisible unless you include the observed names, through the union or a separate difference.

## 5 · Drift on one card

**Predict.**

```quiz
Every version label matches the approved record. What should still happen before the service update?
- Nothing: matching labels prove the environment is correct
* Check the artifacts against the approved identifiers, and run a service test with a known result
- Copy the environment folder to the server
```

| Record | What it says | Python check today |
|---|---|---|
| `pyproject.toml` ranges | what the project allows | ranges, as in Lesson 065 |
| lockfile selection | what was resolved and reviewed | the `approved` mapping |
| observed inventory | what one launcher has now | the `observed` mapping |
| union of keys | every name on either side | the union of the two `.keys()` views |
| missing / unexpected | absent or extra names | `a.keys() - b.keys()`, `b.keys() - a.keys()` |
| independent requirement | what must exist regardless | `"catalog" in approved` |

The rule for the day: **compare the union of names, hold the rebuild on any difference, and treat matching labels as a reason to run the service check, not a substitute for it.**

**Independent practice** Change `changed` so it returns `(name, reason)` pairs, where the reason is `"missing"`, `"unexpected"` or `"changed"`, still sorted by name. Predict its result for today's records, then check it, and confirm that neither input dictionary changes. Test it with identical mappings and with one empty mapping. Finally, write one sentence on why `hold` should check `catalog` in the approved record and not only in the observed one.

## 6 · Exit ticket

In two or three sentences: **A colleague copies the virtual environment folder to a different machine. Recommend a repeatable alternative. Include one check for the selected versions and one check that the service actually works.** Save your answer to `submissions/lesson_066_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Mapping types: dict](https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict) in the Python standard library. Find `get` and its default, and the section on dictionary view objects, which says that key views are set-like. Pairs with Sections 2 and 4. For the tool comparison, the README links short excerpts on pip, Poetry, uv and Conda.

**Coming up:** HW-025, shared renderer choices, is due **{date:homework-HW-025}, 11:59 p.m. CT**. The Pack 22 lab, a two-branch rebuild audit, and the Pack 22 quiz are on **{date:lab-Week-22}**. Pack 23 starts on {date:class-L067} with [Lesson 067: build roles and metadata](../week_23/class_067.html).

Python Standard Library · Mapping types and dict.get | https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict
