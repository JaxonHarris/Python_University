---
format: deep
prereq: Lesson 063 (reviewing AI-assisted changes), Lesson 031 (importing a module) and Lesson 009 (dictionaries and `.get()`).
recall-answer: `bool` is a **subclass** of `int`, so `isinstance(True, int)` is `True`, and `True` equals `1`, which sits inside the range. A check such as `type(value) is int` rejects it, because the type of `True` is exactly `bool`.
recall-check: ["subclass|bool|== ?1|equals 1|type"]
---
**What you'll be able to do after this lesson**

- Separate three things that are easy to blur: the interpreter, the project folder and the environment that holds installed packages.
- Explain what `python -m venv .venv` creates, and what activating it does and doesn't change.
- Read `sys.prefix`, `sys.base_prefix` and `sys.executable` from a launch record and say what each one tells you.
- Explain why `python -m pip` targets a known interpreter, and why a bare `pip` might not.
- Write a check that tells a missing package apart from a package at the wrong version.

**Recall · 2 minutes** In Lesson 063, why did the proposal accept `True` as a copy count, and what check rejects it?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: same version, different result

Meridian's branch report works in a terminal, but the editor can't import its chart library. Both launchers say Python 3.12. How can the same version succeed in one place and fail in the other?

Recall what Python searches when it imports a module: a list of folders, and the installed packages are in one of them. If two launchers search different folders, they see different packages. By the exit ticket you'll identify the interpreter attached to a program and explain one way to fix a mismatch without changing a shared installation. Today's records are invented, so you won't print paths from your own machine or install anything.

## 1 · Interpreter, project and environment

An **interpreter** is the program that runs Python code. A **project folder** holds your source files. These are separate: two interpreters can run the same source with different installed libraries, and get different results.

A **virtual environment**, created with the standard `venv` module, gives a project its own Python executable and, by default, its own place for third-party packages (its `site-packages` folder). It's built on top of a **base** Python installation, which it reuses. It is not a separate operating system, and it doesn't protect private files from a program that runs inside it. It only changes which packages Python finds.

On paper, trace `python -m venv .venv`:

- The `python` you typed is the **selected** interpreter; it creates the environment and becomes its base.
- The new `.venv` folder holds an executable (`.venv/bin/python`, or `.venv\Scripts\python.exe` on Windows) and an empty package location.
- An **activation** script adjusts the command search path (`PATH`) for **that shell only**, so typing `python` there finds the environment's executable first.
- You don't have to activate: running `.venv/bin/python` directly uses the environment too.
- An editor is a separate program with its own setting for which interpreter to use. Activating a terminal doesn't change it.

No setup is required today; this is all on paper.

**Predict.**

```quiz
You activate `.venv` in a terminal that was opened after the editor. Which launchers now use the environment by default?
* Only commands typed in that terminal
- The terminal and the editor
- Every Python program on the machine
```

```quiz
What does a new virtual environment contain by default?
- A full copy of the operating system
* Its own Python executable and an empty place for third-party packages
- Every package installed in the base Python
```

## 2 · Trace two launch records

In a normally started virtual environment, `sys.prefix` names the environment, while `sys.base_prefix` names the base installation it was built from. Outside an environment, the two are equal. `sys.executable` usually gives the path of the running interpreter. Instead of printing those values from a personal machine, the example uses invented records. Each record holds the launcher, its prefix, its base prefix and the packages it can see. Predict both lines before you trace.

```python
base = "/runtime"
runs = [
    ("shell", "/catalog/.venv", base, {"chart": "2.1"}),
    ("editor", base, base, {}),
]
for source, prefix, original, packages in runs:
    print(source, prefix != original, packages.get("chart", "missing"))
```

The loop unpacks each tuple into four names. The shell's prefix, `/catalog/.venv`, differs from its base, so the middle value is `True`, and its inventory has `chart` at `2.1`: the line is `shell True 2.1`. The editor's prefix **is** the base, so it's running the base Python directly, and the comparison is `False`. Its inventory is empty, so `.get("chart", "missing")` returns the default: `editor False missing`.

Two cautions. This fixture assumes ordinary startup and complete inventories. And prefix inequality only says that a launcher is in **some** environment; it can't tell you which package versions are installed there. You need the inventory for that.

**Predict.**

```quiz
What would the shell line print if its prefix were also `/runtime`?
- `shell True 2.1`
- `shell False missing`
* `shell False 2.1`
```

```quiz
The editor and the shell both report Python 3.12. Which evidence best shows that they use different installations?
* Different `sys.executable` paths or prefixes
- The same version number
- Whether the terminal window is open
```

## 3 · Check the proposed repair

A colleague suggests running a bare `pip install` in the terminal. Which interpreter would it install into? The `pip` command is whatever `pip` the shell finds first on its search path, and that might belong to a different Python than the one you meant. You need evidence about command selection, not a guess.

A command of the form `python -m pip` runs the `pip` module of the chosen interpreter, if that interpreter has pip installed. With an explicit path, such as `/catalog/.venv/bin/python -m pip`, there's no doubt about the target. But it can't redirect an editor that's configured for another interpreter. Installing into the base installation would "fix" the editor by changing a shared installation, which can break other projects that rely on it.

Draw the project, the shell and the editor. Point each launcher's arrow at its recorded runtime. The better repair moves the **editor** arrow to the approved project environment, `/catalog/.venv`, and leaves the base alone. Then specify the evidence: an import check, such as running `import chart` from the editor's interpreter, and one report result, such as the chart for one branch matching the terminal's output.

**Predict.**

```quiz
You run `/catalog/.venv/bin/python -m pip install chart`. Which interpreter's environment receives the package?
- Whichever Python the editor uses
* The one at `/catalog/.venv`, because you named its interpreter
- The base installation, because pip always installs there
```

```quiz
The editor still points at `/runtime`. Which repair avoids changing a shared installation?
- Install chart into `/runtime` for everyone
- Activate the environment in another terminal
* Point the editor's interpreter setting at `/catalog/.venv`
```

## 4 · Worked example: absent or different?

A scheduler joins the picture. Its record has the prefix `/batch/.venv`, the same base, and chart **1.8**. The report requires exactly 2.1. A fourth launcher, `nightly`, has its own environment with chart 2.1. The function `problem` distinguishes a package that's **absent** from one that's present at a **different** version, because the repairs differ. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: which launchers can run the report?
base = "/runtime"
runs = [
    ("shell", "/catalog/.venv", base, {"chart": "2.1"}),
    ("editor", base, base, {}),
    ("scheduler", "/batch/.venv", base, {"chart": "1.8"}),
    ("nightly", "/nightly/.venv", base, {"chart": "2.1"}),
]

def problem(packages, name, version):
    found = packages.get(name)
    if found is None:
        return "absent"
    if found != version:
        return "different: " + found
    return "ok"

blocked = []
for source, prefix, original, packages in runs:
    result = problem(packages, "chart", "2.1")
    print(f"{source:<9} venv={prefix != original!s:<5} chart {result}")
    if result != "ok":
        blocked.append(source)

print("blocked:", blocked)
```

```output
shell     venv=True  chart ok
editor    venv=False chart absent
scheduler venv=True  chart different: 1.8
nightly   venv=True  chart ok
blocked: ['editor', 'scheduler']
```

`.get(name)` returns `None` when the name is missing, and every real version here is a string, so `None` safely means "absent." The scheduler **is** in an environment, but the wrong version is installed there, so being in a venv doesn't help. The `nightly` launcher has a different prefix from the shell, yet it isn't blocked: what matters is the package version it can see, not which folder the environment lives in. `!s` turns the Boolean into text so the `:<5` width can pad it, which keeps the columns aligned.

The two blocked launchers need different fixes. The editor needs to point at an environment that has chart. The scheduler's environment needs chart changed to 2.1, or the scheduler needs to point at an approved environment that already has it.

## 5 · Interpreters on one card

**Predict.**

```quiz
A launcher's `sys.prefix` differs from its `sys.base_prefix`. What can you conclude?
* It's probably running in a virtual environment
- It has every package the report needs
- It's running a different Python version from the base
? You still need its inventory to know the versions.
```

| Evidence | What it tells you | What it can't tell you |
|---|---|---|
| Python version | the language release | which installation or packages |
| `sys.executable` | the path of the running interpreter | which packages it has |
| `sys.prefix` vs `sys.base_prefix` | whether it's in a virtual environment | package versions |
| package inventory | what this launcher can import | whether the code behaves correctly |
| `python -m pip` | installs for exactly that interpreter | which interpreter the editor uses |

The rule for the day: **find out which interpreter a launcher runs before you install anything, and fix the launcher's setting instead of changing a shared installation.**

**Independent practice** Add a record for a `kiosk` launcher whose environment has chart `2.10`. Predict what `problem` returns, and explain why exact string comparison gives the right answer here. Then change `problem` so it returns `"absent"` for an inventory that maps chart to an empty string, and test it with both the editor's empty inventory and the new case. Finally, write one sentence that explains why the `nightly` record shouldn't be blocked.

## 6 · Exit ticket

In two or three sentences: **Give two observations that distinguish a missing dependency from an editor pointing at the wrong interpreter. Explain why activating a shell would leave a previously started editor unchanged.** Save your answer to `submissions/lesson_064_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [How venvs work](https://docs.python.org/3/library/venv.html#how-venvs-work) in the `venv` documentation. Find the sentences about `sys.prefix` and `sys.base_prefix`, and the note that you don't have to activate an environment to use it. Pairs with Sections 1 and 2.

**Coming up:** HW-025, shared renderer choices, is due **{date:homework-HW-025}, 11:59 p.m. CT**. On {date:class-L065}, continue with [Lesson 065: version ranges and compatible builds](class_065.html).

Python Standard Library · How venvs work | https://docs.python.org/3/library/venv.html#how-venvs-work
