# HW-031
## Check one rule at a time
Labels: common
Each rule has its own `if`, and the function leaves at the first problem. The order is important: first the size, then the decoding, then the shape, then the values. `type(copies) is not int` is on purpose, because `isinstance(True, int)` is true and would let a Boolean pass.
```python
def parse_count(text):
    if len(text) > 96:
        return None
    try:
        row = json.loads(text)
    except json.JSONDecodeError:
        return None
    if type(row) is not dict or set(row) != {"branch", "copies"}:
        return None
    branch, copies = row["branch"], row["copies"]
    if branch not in ("Bay", "Lake"):
        return None
    if type(copies) is not int or not 0 <= copies <= 9:
        return None
    return branch, copies
```
## Raise inside, answer None once
Every broken rule raises a `ValueError`, and one `except` turns all of them into `None`. A `JSONDecodeError` is a kind of `ValueError`, so it lands in the same place. The messages are never shown here, but they tell the next programmer what each check is for.
```python
def parse_count(text):
    try:
        if len(text) > 96:
            raise ValueError("too long")
        row = json.loads(text)
        if type(row) is not dict or set(row) != {"branch", "copies"}:
            raise ValueError("wrong shape")
        if row["branch"] not in ("Bay", "Lake"):
            raise ValueError("unknown branch")
        if type(row["copies"]) is not int or not 0 <= row["copies"] <= 9:
            raise ValueError("count out of range")
    except ValueError:
        return None
    return row["branch"], row["copies"]
```
## Give each field its own rule
A small function checks each field, and `RULES` lists which fields there are. The same table answers two questions: are these exactly the right keys, and is every value good? This pays off when a record has ten fields. With two, it is more code than you need.
```python
def valid_branch(value):
    return value in ("Bay", "Lake")


def valid_copies(value):
    return type(value) is int and 0 <= value <= 9


RULES = {"branch": valid_branch, "copies": valid_copies}


def parse_count(text):
    if len(text) > 96:
        return None
    try:
        row = json.loads(text)
    except json.JSONDecodeError:
        return None
    if type(row) is not dict or row.keys() != RULES.keys():
        return None
    if not all(is_valid(row[field]) for field, is_valid in RULES.items()):
        return None
    return row["branch"], row["copies"]
```

# LAB-28
## Subtract sets and collect reasons
Labels: common
A minus sign between two sets gives everything that is only in the first one. That answers both questions of `coverage`. `decision` then walks through the checks and collects every label that applies, so the reader sees all problems at once and not only the first.
```python
def coverage(expected, observed):
    return sorted(expected - observed), sorted(observed - expected)


def decision(expected, observed, source, dependencies):
    missing, unexpected = coverage(expected, observed)
    reasons = []
    if not expected:
        reasons.append("empty-target")
    if missing:
        reasons.append("missing")
    if unexpected:
        reasons.append("unexpected")
    for kind, report in [("source", source), ("dependency", dependencies)]:
        if report["complete"] is not True:
            reasons.append(kind + "-incomplete")
        if report["open"]:
            reasons.append(kind + "-open")
    if reasons:
        return "hold", sorted(reasons)
    return "review", []
```
## Write the checks as a table
Each line of the table holds a label and the condition for it. You can compare it line by line with the list in the instructions, which makes a forgotten check easy to spot. One expression at the end picks the labels whose condition is true.
```python
def coverage(expected, observed):
    return sorted(expected.difference(observed)), sorted(observed.difference(expected))


def decision(expected, observed, source, dependencies):
    missing, unexpected = coverage(expected, observed)
    checks = [
        ("empty-target", not expected),
        ("missing", missing),
        ("unexpected", unexpected),
        ("source-incomplete", source["complete"] is not True),
        ("dependency-incomplete", dependencies["complete"] is not True),
        ("source-open", source["open"]),
        ("dependency-open", dependencies["open"]),
    ]
    reasons = sorted(label for label, problem in checks if problem)
    return ("hold", reasons) if reasons else ("review", [])
```
## Ask one helper for each report
`report_reasons` knows the rules for a single report, so both reports are treated the same way. A third report would need only one more line. `coverage` uses `if` in a comprehension here. It says in words what the minus sign does.
```python
def coverage(expected, observed):
    missing = [pair for pair in expected if pair not in observed]
    unexpected = [pair for pair in observed if pair not in expected]
    return sorted(missing), sorted(unexpected)


def report_reasons(kind, report):
    reasons = []
    if report["complete"] is not True:
        reasons.append(f"{kind}-incomplete")
    if report["open"]:
        reasons.append(f"{kind}-open")
    return reasons


def decision(expected, observed, source, dependencies):
    missing, unexpected = coverage(expected, observed)
    reasons = report_reasons("source", source)
    reasons += report_reasons("dependency", dependencies)
    if missing:
        reasons.append("missing")
    if unexpected:
        reasons.append("unexpected")
    if not expected:
        reasons.append("empty-target")
    if not reasons:
        return "review", []
    return "hold", sorted(reasons)
```
