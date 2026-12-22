# W1 · One service, two targets

After [L066](../week_22/class_066.html) · Objectives 1.1 and 1.2 · 90 minutes

Meridian wants one reviewed release of its branch report for two machines. A developer says “the version is pinned, so both installs will work.” Your job is to decide which evidence would justify that promise.

Use fictional records only. Keep every tool command on paper. The Python demonstration runs entirely in memory. On paper, keep one row per candidate and cross out rejected choices.

## 1 · Describe the environment (20 minutes)

An isolated Python environment gives a project its own package location. The shell prompt can be misleading. Compare the running interpreter path, Python version, environment prefix and actual package inventory with the build record. A venv can still see host libraries and files. You need a separate security boundary to contain untrusted code.

Here are four alternative plans for a fresh project. Assume a suitable Python 3.12 is available. Treat each row independently.

| Plan | Configuration sketch | What needs review? |
|---|---|---|
| Standard library and pip | `python3.12 -m venv .venv` then use `.venv/bin/python -m pip` on POSIX | Control the base interpreter. Supply fully pinned requirements with approved hashes and confirm the target wheel inventory. On Windows the interpreter is under `.venv\Scripts`. |
| Poetry | In a fresh project with `pyproject.toml`, select `poetry env use python3.12`, then `poetry lock`. Use `poetry install` with the reviewed lock. | Check the Python range, dependency groups and `poetry.lock`. Check which environment Poetry selected. |
| uv | Record the Python requirement in `pyproject.toml`. Use `uv lock` then `uv sync --locked --python 3.12` in a fresh project. | Review `uv.lock` with its target conditions. A stale lock should stop this sync. Check the project environment and selected Python. |
| Conda | Specify `name: report`, an approved channel and `dependencies: [python=3.12]` in `environment.yml`. Plan `conda env create -f environment.yml`. | Capture exact platform builds, channels and native libraries for each target. A minor version leaves room for patch changes. |

A project declaration states what releases are acceptable. A lock records selections under a tool’s rules. An environment is what actually gets installed. Record the tool version, input snapshot, enabled features and index policy with the lock. Review changes before refreshing a lock. Rebuild from approved artifacts, then compare the observed inventory and run a smoke check on each target.

**Try it.** Sketch two separate environments for services that need different versions of the same library. For each row in the table, mark what chooses the interpreter and what preserves the package selections. Explain why changing the prompt cannot fix a scheduled job that uses an absolute interpreter path.

## 2 · Trace a resolution (25 minutes)

For this exercise releases are positive integers. A report needs Ink 2 or 3. Ink 3 needs Grid 4. Ink 2 accepts Grid 2 or 3. A second component requires Grid below 4. Each Grid build lists the targets it supports. Both targets must use the same release numbers. Try higher releases first.

```python
def choose(builds, targets):
    for ink, allowed in [(3, (4,)), (2, (3, 2))]:
        for grid in allowed:
            if grid >= 4:
                continue
            if targets <= builds.get(grid, set()):
                return ink, grid
    return None

inventory = {4: {"A", "B"}, 3: {"A"}, 2: {"A", "B"}}
print(choose(inventory, {"A"}))
print(choose(inventory, {"A", "B"}))
```

Trace before running. Grid 4 fails the second component’s limit even though both builds exist. Returning to Ink 2 is backtracking. A alone permits Grid 3. Requiring B as well forces Grid 2. Now remove the B build of Grid 2 and predict the result. What changed in the declared ranges?

Real solvers handle more than integer ranges. pip can revisit candidates. Poetry resolves within the project constraints and records its choices. uv uses a Rust implementation and can represent different selections under different platform conditions in a universal lock. A faster search cannot satisfy contradictory requirements. To compare tools fairly, fix the target set, index snapshot and constraints, separate cold from warm cache trials, and measure resolution and installation separately. Check the selected builds before comparing times.

## 3 · Prepare a release decision (30 minutes)

Meridian’s new service needs Beacon 8 or 9 and Ledger 5. Ledger 5 requires Core at least 2 and below 4. Beacon 9 requires Core 4. Beacon 8 accepts Core 2 or 3. Ledger and Beacon have pure Python builds for both targets.

A uses CPython 3.12 on Linux x86-64. B uses CPython 3.11 on Linux ARM64. Core is a native extension. Only the approved builds below exist. Assume all other compatibility requirements hold. Source compilation is prohibited.

| Core | A | B |
|---|---|---|
| 4 | A4 | B4 |
| 3 | A3 | A CPython 3.12-only ARM64 build named B3 |
| 2 | A2 | B2 |

1. Produce a candidate rejection log and two lock rows with target, interpreter, all three releases and Core build ID. Use the same newest feasible release numbers on both targets. Explain whether a pin to Core 3 satisfies Ledger’s version range.
2. Withdraw B2. Decide whether separate version locks alone could save this deployment. Explain what happens if an approved CPython 3.11 ARM64 build of Core 3 becomes available.
3. A developer proposes adding a marker to omit Core on B. Explain how a conditional requirement differs from a mandatory dependency whose distribution excludes this interpreter. What happens to Ledger’s requirement?
4. In a second deployment, B needs a shared native library absent from the host. Compare checking a wheel’s external requirements with solving for a compatible Conda library build from an approved channel. State what you would verify before accepting either route.

## 4 · Hand off a rebuild plan (15 minutes)

Write a six-line memo for the service owner. Choose a toolchain for the two-branch service and a separate pure Python service. Include an alternative, one measured comparison you would request, who approves lock changes, evidence of a successful rebuild and a reason to stop rollout. Attach your two-service sketch, trace, rejection log and lock rows. Label simulated evidence clearly. No installation or publication is required. Then compare with the answer notes.

For review, revisit the [Pack 22 readings](../week_22/README.md) on dependency resolution, Poetry, uv and Conda. Return to the [workshops](README.md).
