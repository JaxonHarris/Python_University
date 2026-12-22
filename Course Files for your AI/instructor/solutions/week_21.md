# HW-024
## Let sets do the work
Labels: common
A set drops repeats, and `&` keeps only what is in both sets. `sorted()` turns the result into an ordered list. The lists you were given are only read, so they stay as they were.
```python
def shared_paths(stable, feature):
    return sorted(set(stable) & set(feature))
```
## Ask about each path
The comprehension reads like the question: which paths from `stable` are also in `feature`? The curly brackets make a set, so a path that appears twice counts once. For long lists, turn `feature` into a set first: looking something up in a set is much faster.
```python
def shared_paths(stable, feature):
    wanted = set(feature)
    return sorted({path for path in stable if path in wanted})
```
## Build the list by hand
Here a loop goes through the sorted paths and adds each one that is on both sides and not in the result yet. It is longer, but you can follow every decision on paper, and it needs nothing except lists.
```python
def shared_paths(stable, feature):
    shared = []
    for path in sorted(stable):
        if path in feature and path not in shared:
            shared.append(path)
    return shared
```

# LAB-21
## Two questions, both with all()
Labels: common
The first question: are all required checks there? The second: did every check pass, including the extra ones? `value is True` accepts only the Boolean. With `if value`, the number 1 or the text "yes" would pass too.
```python
def ready_for_review(checks):
    required = ("unit", "restore", "license")
    complete = all(name in checks for name in required)
    passed = all(value is True for value in checks.values())
    return complete and passed
```
## Leave at the first problem
Two loops look for a reason to say no and return False as soon as they find one. If nothing is wrong, the last line says yes. This form is easy to extend with a message that names the problem.
```python
def ready_for_review(checks):
    for name in ("unit", "restore", "license"):
        if name not in checks:
            return False
    for value in checks.values():
        if value is not True:
            return False
    return True
```
## Collect the problems
This one lists what is missing and what failed. The change is ready when both collections are empty. In a real review tool you would show these two lists to the team, because "False" alone does not tell anyone what to fix.
```python
def ready_for_review(checks):
    missing = {"unit", "restore", "license"} - set(checks)
    failed = [name for name, value in checks.items() if value is not True]
    return not missing and not failed
```
