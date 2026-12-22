# HW-043
## Collect the names in a set
Labels: common
The set comprehension reads like the task: take the destination of every transfer that carries the field. A set keeps each name only once, so duplicates disappear by themselves. `sorted` turns the set into a list in alphabetical order, and an empty set becomes an empty list.
```python
def destinations(flows, field):
    return sorted({target for source, target, fields in flows if field in fields})
```
## Collect them in a loop
This is the same idea, one step per line. Use a loop when you want to do more for each transfer, for example print it while you look for a mistake. The names `source` and `fields` also show what the tuple contains, even though `source` is not needed here.
```python
def destinations(flows, field):
    found = set()
    for source, target, fields in flows:
        if field in fields:
            found.add(target)
    return sorted(found)
```
## Build an index of all fields
The loop first notes for every field who receives it. The answer is then a single lookup. For one question this is too much work. But a review usually asks about many fields, and then you could keep `receivers` and look up each one.
```python
def destinations(flows, field):
    receivers = {}
    for source, target, fields in flows:
        for name in fields:
            receivers.setdefault(name, set()).add(target)
    return sorted(receivers.get(field, []))
```

# LAB-40
## Use set operators and a Counter
Labels: common
`<=` asks whether one set lies completely inside the other, and `-` gives what is left over. A `Counter` groups and counts in one step, no matter whether the group is a branch or a pair. `sum(size < 2 ...)` counts how often the question is true.
```python
def review(rules, purpose, observed):
    if purpose not in rules:
        raise ValueError(f"unknown purpose: {purpose}")
    required, permitted = rules[purpose]
    if not required <= permitted:
        raise ValueError("a required field is not permitted")
    return sorted(required - observed), sorted(observed - permitted)


def small_groups(rows, include_shift):
    sizes = Counter(row if include_shift else row[0] for row in rows)
    return sum(size < 2 for size in sizes.values()), len(sizes)
```
## Choose the group names first
`small_groups` works in three clear steps: choose the names, count them, look at the sizes. The `if` stands outside the loop and is asked once. In `review`, a failed lookup becomes the `ValueError` that the task wants. `from None` hides the `KeyError`, which would only confuse the reader.
```python
def review(rules, purpose, observed):
    try:
        required, permitted = rules[purpose]
    except KeyError:
        raise ValueError(f"unknown purpose: {purpose}") from None
    if required - permitted:
        raise ValueError("a required field is not permitted")
    return sorted(required - observed), sorted(observed - permitted)


def small_groups(rows, include_shift):
    if include_shift:
        names = rows
    else:
        names = [branch for branch, shift in rows]
    sizes = {}
    for name in names:
        sizes[name] = sizes.get(name, 0) + 1
    small = [name for name, size in sizes.items() if size < 2]
    return len(small), len(sizes)
```
## Spell out the comparisons
The comprehensions say in words what the set operators do: which required fields were not observed, and which observed fields are not permitted. `small_groups` counts with the list method `count`. It goes through the whole list again for every group, so it is fine for small tables only.
```python
def review(rules, purpose, observed):
    if purpose not in rules:
        raise ValueError(f"no rule for {purpose}")
    required, permitted = rules[purpose]
    if any(field not in permitted for field in required):
        raise ValueError("a required field is not permitted")
    missing = [field for field in required if field not in observed]
    extra = [field for field in observed if field not in permitted]
    return sorted(missing), sorted(extra)


def small_groups(rows, include_shift):
    names = []
    for branch, shift in rows:
        names.append((branch, shift) if include_shift else branch)
    groups = set(names)
    small = 0
    for name in groups:
        if names.count(name) < 2:
            small += 1
    return small, len(groups)
```
