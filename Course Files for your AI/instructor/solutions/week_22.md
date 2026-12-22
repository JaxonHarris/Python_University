# HW-025
## All conditions in one comprehension
Labels: common
A build is chosen when the target is right and its version fits both ranges. Python compares pairs from left to right, so `(1, 9)` comes before `(1, 10)`. The curly brackets drop repeats, and `sorted()` puts the versions in order.
```python
def choices(builds, first, second, target):
    return sorted({
        version for version, place in builds
        if place == target
        and first[0] <= version < first[1]
        and second[0] <= version < second[1]
    })
```
## A helper that explains the range
`fits` gives the two ends of a range their names and shows the rule once: the lower end is included, the upper end is not. The loop then reads like a sentence. This is the easiest version to test, because you can try `fits` alone.
```python
def fits(version, requirement):
    lower, upper = requirement
    return lower <= version < upper


def choices(builds, first, second, target):
    chosen = []
    for version, place in builds:
        if place != target or version in chosen:
            continue
        if fits(version, first) and fits(version, second):
            chosen.append(version)
    return sorted(chosen)
```
## Filter step by step
Start with every version for the target. Then go through the requirements one at a time, and keep only the versions that fit. With this form, a third or fourth requirement needs no new code, only a longer list to loop over.
```python
def choices(builds, first, second, target):
    versions = {version for version, place in builds if place == target}
    for lower, upper in (first, second):
        versions = {version for version in versions if lower <= version < upper}
    return sorted(versions)
```
## Combine the two ranges first
Labels: preview L100
Two ranges overlap from the higher lower end to the lower upper end. `max` and `min` find these two numbers, and then one comparison is enough. If the ranges do not overlap, `lower` is not below `upper`, and nothing is chosen.
```python
def choices(builds, first, second, target):
    lower = max(first[0], second[0])
    upper = min(first[1], second[1])
    return sorted({version for version, place in builds
                   if place == target and lower <= version < upper})
```

# LAB-22
## Walk through every name
Labels: common
`expected.keys() | observed.keys()` is the set of all names from both sides. For each name, exactly one of the three branches can apply. If none applies, the versions are equal and there is nothing to report.
```python
def differences(expected, observed):
    changes = []
    for name in sorted(expected.keys() | observed.keys()):
        if name not in observed:
            changes.append((name, "missing"))
        elif name not in expected:
            changes.append((name, "unexpected"))
        elif expected[name] != observed[name]:
            changes.append((name, "changed"))
    return changes


def audit(expected, runtime, branches):
    if "catalog" not in expected:
        raise ValueError("the expected inventory needs catalog")
    report = []
    for name in sorted(branches):
        actual, inventory = branches[name]
        report.append((name, actual == runtime, differences(expected, inventory)))
    return report
```
## Three groups with set operations
Each kind of difference is one set: only on the left, only on the right, or on both sides with another version. The lists are joined and sorted at the end. Choose this form when you want to count or show the three groups separately.
```python
def differences(expected, observed):
    missing = expected.keys() - observed.keys()
    unexpected = observed.keys() - expected.keys()
    changed = {name for name in expected.keys() & observed.keys()
               if expected[name] != observed[name]}
    changes = [(name, "missing") for name in missing]
    changes += [(name, "unexpected") for name in unexpected]
    changes += [(name, "changed") for name in changed]
    return sorted(changes)


def audit(expected, runtime, branches):
    if "catalog" not in expected:
        raise ValueError("the expected inventory needs catalog")
    return [(name, branches[name][0] == runtime, differences(expected, branches[name][1]))
            for name in sorted(branches)]
```
## Compare with None for a missing version
`.get(name)` gives `None` when a side does not have the package. Labels are never empty, so `None` cannot be confused with a real version. Equal values are skipped first, and the rest gets its reason.
```python
def differences(expected, observed):
    changes = []
    for name in sorted(set(expected) | set(observed)):
        before = expected.get(name)
        after = observed.get(name)
        if before == after:
            continue
        if after is None:
            reason = "missing"
        elif before is None:
            reason = "unexpected"
        else:
            reason = "changed"
        changes.append((name, reason))
    return changes


def audit(expected, runtime, branches):
    if "catalog" not in expected:
        raise ValueError("the expected inventory needs catalog")
    report = []
    for name, (actual, inventory) in sorted(branches.items()):
        matches = actual == runtime
        report.append((name, matches, differences(expected, inventory)))
    return report
```
