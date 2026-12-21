---
format: deep
prereq: Lesson 066 (detecting environment drift), Lesson 065 (version ranges and compatible builds) and Lesson 015 (sets and membership).
recall-answer: It printed **`font`**, **`preview`** and **`renderer`**. The **union** of the two key views holds every name found in either mapping, so a name present on only one side still gets checked, and `.get()` gives a missing name a value that differs from the other side.
recall-check: ["font|preview|renderer", "union|either|both|\\||one side|only one|missing|get"]
---
**What you'll be able to do after this lesson**

- Name the two roles in a build: the **frontend** that coordinates and the **backend** that produces distributions.
- Find the `[build-system]` and `[project]` tables in a `pyproject.toml` and say what each one is for.
- Separate a **build requirement** from a **runtime dependency**.
- Check that a project declares its `name` directly and its `version` by exactly one route.
- Explain what a declaration check can't tell you about the finished wheel.

**Recall · 2 minutes** In Lesson 066, the drift report looped over `sorted(approved.keys() | observed.keys())`. Which names did it print, and why did a name that appears in only one mapping still show up?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: choose the right record

Meridian Library has a working environment, and now wants to reuse its overdue notice formatter, `meridian_notice`, at another branch. In Lesson 066, a lockfile recorded which versions a resolver selected for the project's dependencies. Does a lockfile name the tool that will turn **your own** project into a wheel? It doesn't. That instruction lives in a different record: the project's `pyproject.toml`.

Today you'll identify the build roles, separate what the build needs from what the installed program needs, and check two required identity fields. Everything stays on paper or in small dictionaries. You won't build, install or upload anything.

## 1 · Follow the handoff

Imagine handing a source folder to a build service. Two tools share the work:

- A **frontend**, such as `build`, reads the project's instructions and coordinates the work. It can prepare an **isolated build environment** that contains only the backend and the build requirements.
- A **backend**, such as Hatchling, implements **hooks** that produce distributions. The hook that makes a wheel is called `build_wheel`.

PEP 517 defines this handoff, so any compliant frontend can drive any compliant backend. In `pyproject.toml`, the `[build-system]` table names the build requirements (`requires`) and the backend (`build-backend`). The `[project]` table, standardized by PEP 621, describes the distribution itself: its `name`, its `version` and its runtime `dependencies`.

A **runtime dependency** is something the installed program needs when it runs. Needing Hatchling to **build** the project doesn't make Hatchling a runtime dependency, and a library the report imports at run time doesn't belong in `requires` just because the build happens to come first.

**Predict.**

```quiz
In a PEP 517 build, which tool supplies the `build_wheel` hook?
- The frontend, such as `build`
- The lockfile
* The backend, such as Hatchling
```

```quiz
The notice formatter imports `meridian-layout` whenever it formats a notice. Where should that requirement go?
* In `dependencies`, under `[project]`
- In `requires`, under `[build-system]`
- In `build-backend`
```

## 2 · Trace a missing version

Assume a `[project]` table exists. Its `name` must be supplied directly. A `version` can be declared directly, or listed in `dynamic` for the backend to supply. Here **dynamic** means the value will come from the build process, for example from a source tag. Trace these fictional parsed dictionaries, and predict the three printed lists. The check detects missing declarations only.

```python
projects = [
    {"name": "meridian_notice", "version": "1.2"},
    {"name": "meridian_notice", "dynamic": ["version"]},
    {"dynamic": ["version"]},
]
for project in projects:
    missing = {"name", "version"} - project.keys()
    if "version" in project.get("dynamic", []):
        missing.discard("version")
    print(sorted(missing))
```

The output is `[]`, `[]` and `['name']`. A dictionary's `.keys()` view behaves like a set, so `{"name", "version"} - project.keys()` keeps the required fields that are **not** keys. The first record declares both fields directly. The second lacks a `version` key, so the difference starts as `{'version'}`, but the version is listed in `dynamic`, and `.discard()` removes it. The third has no `name`, and nothing removes it. `.get("dynamic", [])` returns an empty list when a record has no `dynamic` key, so the membership test is safe for every record.

The first two records declare both fields by **different routes**. The last lacks a name. An empty result says nothing about whether the backend can actually find the version, or whether a supplied value is valid.

**Predict.**

```quiz
Why does the code use `.discard("version")` instead of `.remove("version")`?
- `.remove()` only works on lists
* `.discard()` does nothing when the item is absent, while `.remove()` would raise `KeyError`
- `.discard()` also deletes the key from the dictionary
```

```quiz
What would the loop print for `{"name": "meridian_notice"}`?
- `[]`
- `['name']`
* `['version']`
```

## 3 · Diagnose: a version with two sources

Read the sample TOML in the pack guide. Mark the line that chooses a backend (`build-backend = "hatchling.build"`) and the one that describes what the consumer installs (`dependencies = [...]`). Notice that `hatchling` appears only in `requires`: the branch that installs the notice formatter never needs it.

Now suppose the release lead wants to derive the version from a source tag. **Remove** the static `version = "1.2"` line and add `dynamic = ["version"]`. The backend also needs a working source for that value, and after the build you compare the version in the built metadata with the reviewed release tag. A teammate who adds `dynamic = ["version"]` but forgets to delete the static line has created a version with **two** sources. The packaging specification treats that as an error, yet today's loop prints `[]` for it: the static key keeps `version` out of `missing`, and `.discard()` has nothing to remove.

A legacy project may still configure its build in `setup.py`. Read its role before migrating it, and use a build frontend instead of asking anyone to run a project's setup script directly.

**Predict.**

```quiz
What does the Section 2 loop print for `{"name": "meridian_notice", "version": "1.2", "dynamic": ["version"]}`?
* `[]`
- `['version']`
- `['name', 'version']`
? The check misses the conflict.
```

```quiz
A project lists `version` in `dynamic`. What should you compare after the build?
- The lockfile with the build requirements
* The version in the built metadata with the reviewed release tag
- Nothing: a dynamic version is always correct
```

## 4 · Worked example: exactly one route

A stricter rule needs one comparison: a version is fine when it is supplied **or** dynamic, but not both and not neither. Comparing the two Boolean values with `==` catches both bad cases at once. Predict all six lines, then press **Show example output**.

```runbox
# Worked example: exactly one version route, and a name
def issues(project):
    found = []
    if "name" not in project:
        found.append("name")
    supplied = "version" in project
    dynamic = "version" in project.get("dynamic", [])
    if supplied == dynamic:
        found.append("version")
    return found

cases = {
    "static": {"name": "meridian_notice", "version": "1.2"},
    "dynamic": {"name": "meridian_notice", "dynamic": ["version"]},
    "neither": {"name": "meridian_notice"},
    "both": {"name": "meridian_notice", "version": "1.2", "dynamic": ["version"]},
    "nameless": {"dynamic": ["version"]},
}
for label, project in cases.items():
    print(label, issues(project))

build_requires = {"hatchling>=1.26"}
runtime = {"meridian-layout>=2,<3"}
print(len(build_requires & runtime), sorted(build_requires | runtime))
```

```output
static []
dynamic []
neither ['version']
both ['version']
nameless ['name']
0 ['hatchling>=1.26', 'meridian-layout>=2,<3']
```

Each valid route passes on its own. `neither` has `supplied` and `dynamic` both `False`, and `both` has them both `True`: in each case they are equal, so the rule reports `version`. The `both` case is exactly the defect the Section 2 loop missed. The last line shows that the two requirement lists share nothing, so neither tool is installed in the wrong place.

Even when `issues` returns `[]`, you still need to examine the finished wheel. The rule reads declarations. It can't tell you whether the backend found the tag, whether the version string is valid, or which files ended up in the archive. Now add a case whose `dynamic` list holds `"name"` and no `name` key. Predict what `issues` reports, and decide whether the rule should also reject a dynamic name.

## 5 · Build roles and metadata on one card

**Predict.**

```quiz
`issues(project)` returns `[]`. What has that established?
- That the wheel builds and has the right version
- That every dependency is installed
* Only that the name and exactly one version route are declared
```

| Record | Answers the question | Example |
|---|---|---|
| `[build-system]` `requires` | what the build needs | `hatchling>=1.26` |
| `[build-system]` `build-backend` | which backend makes the files | `hatchling.build` |
| `[project]` `name` | what the distribution is called | `meridian_notice` |
| `[project]` `version` or `dynamic` | where the version comes from, by one route | `1.2`, or `["version"]` |
| `[project]` `dependencies` | what the installed program needs | `meridian-layout>=2,<3` |

The rule for the day: **the frontend coordinates and the backend builds. Declare the name directly, give the version exactly one source, and keep build needs apart from runtime needs. Then check the finished wheel.**

**Independent practice** Write a function `version_route(project)` that returns `"static"`, `"dynamic"` or `"invalid"`. Test both valid routes separately, then neither and both, and add a record with no name. Predict which defect the Section 2 loop missed, and explain in one sentence why a passing result still leaves the finished wheel to inspect.

## 6 · Exit ticket

In two or three sentences: **Draw the path from frontend to backend to distribution. Give one runtime dependency and one build dependency for a fictional project, and explain why each belongs where you put it.** Save your answer to `submissions/lesson_067_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Set types](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset) in the Python standard library. Find the difference operator, `-`, and the entries for `discard()` and `remove()`. Then skim the [pyproject.toml specification](https://packaging.python.org/en/latest/specifications/pyproject-toml/) for the `dynamic` key. Pairs with Sections 2 and 4.

**Coming up:** HW-026, the notice metadata review, is due **{date:homework-HW-026}, 11:59 p.m. CT**; its `issues` function extends today's worked example. On {date:class-L068}, continue with [Lesson 068: inspecting a wheel](class_068.html).

Python Standard Library · Set operations | https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset
