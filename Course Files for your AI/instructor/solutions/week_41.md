# HW-044
## Check a row, then build a new one
Labels: common
The new dictionary gets exactly two fields, written out by name. So a new field in the source, such as a phone number, can never slip into the report. That is safer than copying the row and deleting what you do not want. `.get` turns a missing field into `None`, which fails the check.
```python
def project(rows):
    report = []
    for row in rows:
        branch, visits = row.get("branch"), row.get("visits")
        if branch not in ("Bay", "Hill"):
            raise ValueError("unknown or missing branch")
        if type(visits) is not int or visits < 0:
            raise ValueError("visits must be a whole number from 0 up")
        report.append({"branch": branch, "visits": visits})
    return report
```
## Let a helper deal with one row
`project_row` answers one question: what does the report say about this row? The main function is then a single comprehension. You can test the rules with one row and do not need a list around it. If a row is bad, its error goes straight through the comprehension to the caller.
```python
def project_row(row):
    try:
        branch, visits = row["branch"], row["visits"]
    except KeyError:
        raise ValueError("a row needs branch and visits") from None
    if branch not in ("Bay", "Hill") or type(visits) is not int or visits < 0:
        raise ValueError("the branch or the count is not valid")
    return {"branch": branch, "visits": visits}


def project(rows):
    return [project_row(row) for row in rows]
```
## List the report fields with their rules
`FIELDS` is the whole policy in one place: which fields may leave, and what they must look like. The privacy owner can check this table without reading the loop. A third field would need one new line. For only two fields, the first version is shorter.
```python
def is_branch(value):
    return value in ("Bay", "Hill")


def is_count(value):
    return type(value) is int and value >= 0


FIELDS = {"branch": is_branch, "visits": is_count}


def project(rows):
    report = []
    for row in rows:
        kept = {}
        for field, is_valid in FIELDS.items():
            value = row.get(field)
            if not is_valid(value):
                raise ValueError(f"missing or invalid field: {field}")
            kept[field] = value
        report.append(kept)
    return report
```

# LAB-41
## Work out each due date
Labels: common
The creation date plus the period is the due date, just as a person would count it in a calendar. In `verify`, the set operators split the locations into three groups: expected and seen, expected but not seen, seen but not expected. A copy that nobody checked never gets a zero. It stays in `missing`.
```python
def due_ids(created, days, today):
    if type(days) is not int or days < 0:
        raise ValueError("the period must be a whole number from 0 up")
    due = set()
    for item, start in created.items():
        if start > today:
            raise ValueError("a creation date is in the future")
        if start + timedelta(days=days) <= today:
            due.add(item)
    return due


def verify(targets, scope, observed):
    if not targets or not scope:
        raise ValueError("targets and scope cannot be empty")
    checked = scope & observed.keys()
    counts = {place: len(targets & observed[place]) for place in checked}
    return counts, scope - checked, observed.keys() - scope
```
## Count the days that have passed
Subtracting two dates gives the age of an item. It is due when the age has reached the period. This version needs no date in the future. `verify` goes through the locations once and puts each one into the right group. Whatever is in the scope but was not counted is missing.
```python
def due_ids(created, days, today):
    if type(days) is not int or days < 0:
        raise ValueError("the period must be a whole number from 0 up")
    if any(start > today for start in created.values()):
        raise ValueError("a creation date is in the future")
    period = timedelta(days=days)
    return {item for item, start in created.items() if today - start >= period}


def verify(targets, scope, observed):
    if not targets or not scope:
        raise ValueError("targets and scope cannot be empty")
    counts = {}
    unexpected = set()
    for place, present in observed.items():
        if place in scope:
            counts[place] = len(targets & present)
        else:
            unexpected.add(place)
    return counts, scope - counts.keys(), unexpected
```
## Give each rule a small function
`is_due` holds the rule for one date, so it is easy to test on the day before, on the day itself and on the day after. In `verify`, three comprehensions with `if` say in words which locations belong to which group. This is longer than the set operators, but nobody has to look up a symbol.
```python
def is_due(start, days, today):
    if start > today:
        raise ValueError("a creation date is in the future")
    return start + timedelta(days=days) <= today


def due_ids(created, days, today):
    if type(days) is not int or days < 0:
        raise ValueError("the period must be a whole number from 0 up")
    return {item for item, start in created.items() if is_due(start, days, today)}


def verify(targets, scope, observed):
    if len(targets) == 0 or len(scope) == 0:
        raise ValueError("targets and scope cannot be empty")
    counts = {place: sum(target in present for target in targets)
              for place, present in observed.items() if place in scope}
    missing = {place for place in scope if place not in observed}
    unexpected = {place for place in observed if place not in scope}
    return counts, missing, unexpected
```
