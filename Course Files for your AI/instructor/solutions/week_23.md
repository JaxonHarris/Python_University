# HW-026
## One if for each rule
Labels: common
Every rule is checked, even when an earlier one failed, so the report is complete. The version must come from exactly one place. That is wrong when both answers are the same: both True or both False.
```python
def issues(project, build):
    dynamic = project.get("dynamic", [])
    found = []
    if "name" not in project or "name" in dynamic:
        found.append("name")
    if ("version" in project) == ("version" in dynamic):
        found.append("version")
    if "build-backend" not in build:
        found.append("backend")
    if not build.get("requires"):
        found.append("requires")
    return sorted(found)
```
## A table of rules
The dictionary puts each label next to the condition that breaks the rule. The last line keeps the labels whose condition is True. New rules are one line each, and the table reads almost like the instructions.
```python
def issues(project, build):
    dynamic = project.get("dynamic", [])
    broken = {
        "name": "name" not in project or "name" in dynamic,
        "version": ("version" in project) == ("version" in dynamic),
        "backend": "build-backend" not in build,
        "requires": not build.get("requires"),
    }
    return sorted(label for label, is_broken in broken.items() if is_broken)
```
## Start with every label, then clear them
This one turns the question around. All four labels are in a set, and each rule that is met removes its own. What is left over is the list of problems. A rule you forget to write shows up as a problem at once, which is the safe side for a release check.
```python
def issues(project, build):
    dynamic = project.get("dynamic", [])
    open_labels = {"name", "version", "backend", "requires"}
    if "name" in project and "name" not in dynamic:
        open_labels.discard("name")
    if ("version" in project) != ("version" in dynamic):
        open_labels.discard("version")
    if "build-backend" in build:
        open_labels.discard("backend")
    if "requires" in build and len(build["requires"]) > 0:
        open_labels.discard("requires")
    return sorted(open_labels)
```

# LAB-23
## Collect the reasons for each candidate
Labels: common
`rsplit("-", 3)` splits from the right, so extra fields such as a build number stay in the first piece. In `review`, unpacking gives all six fields a name. Every check runs, and each one adds its own reason.
```python
def tags(name):
    return tuple(name.removesuffix(".whl").rsplit("-", 3)[1:])


def review(records, accepted):
    rows = []
    for name, blob, tested, trusted, destination, paths in records:
        reasons = []
        if tags(name) not in accepted:
            reasons.append("target")
        if sha256(blob).hexdigest() != tested:
            reasons.append("digest")
        if trusted is not True:
            reasons.append("provenance")
        if destination != "internal":
            reasons.append("destination")
        if "LICENSE" not in paths:
            reasons.append("license")
        rows.append((name, sorted(reasons)))
    return sorted(rows)
```
## A table of checks for one candidate
`reasons_for` looks at one candidate. Its dictionary says for each label when it applies. `review` then only sorts and collects. To find out why one file is on hold, you can call `reasons_for` directly.
```python
def tags(name):
    fields = name.removesuffix(".whl").split("-")
    return tuple(fields[-3:])


def reasons_for(record, accepted):
    name, blob, tested, trusted, destination, paths = record
    problems = {
        "destination": destination != "internal",
        "digest": sha256(blob).hexdigest() != tested,
        "license": "LICENSE" not in paths,
        "provenance": trusted is not True,
        "target": tags(name) not in accepted,
    }
    return [label for label, applies in problems.items() if applies]


def review(records, accepted):
    return sorted((record[0], reasons_for(record, accepted)) for record in records)
```
## Fill a dictionary, sort at the end
File names are unique, so a dictionary can hold the reasons for each file. The checks are written in alphabetical order, and then every list of reasons is already sorted. The last line turns the dictionary into the pairs the lab asks for.
```python
def tags(name):
    fields = name[:-len(".whl")].split("-")
    return fields[-3], fields[-2], fields[-1]


def review(records, accepted):
    reasons = {}
    for name, blob, tested, trusted, destination, paths in records:
        found = []
        if destination != "internal":
            found.append("destination")
        if sha256(blob).hexdigest() != tested:
            found.append("digest")
        if "LICENSE" not in paths:
            found.append("license")
        if trusted is not True:
            found.append("provenance")
        if tags(name) not in accepted:
            found.append("target")
        reasons[name] = found
    return [(name, reasons[name]) for name in sorted(reasons)]
```
