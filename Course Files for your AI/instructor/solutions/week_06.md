# HW-009
## Unpack name and number
Labels: common
`.get(name, 0)` gives 0 the first time a branch appears, so one line covers both a new and a known branch. Both comprehensions use `.items()` and unpack each pair, so they read almost like the task.
```python
def total_by_site(rows):
    totals = {}
    for name, loans in rows:
        totals[name] = totals.get(name, 0) + loans
    return totals


def busy_sites(totals, minimum):
    return [name for name, total in totals.items() if total >= minimum]


def below_target(totals, minimum):
    return {name: minimum - total for name, total in totals.items() if total < minimum}
```
## Go through the names and look up the numbers
Here `.get(name)` has no second value, so it gives `None` for a new branch and the `if` spells out both cases. The comprehensions walk through the names only and look up each total in the dictionary.
```python
def total_by_site(rows):
    totals = {}
    for name, loans in rows:
        before = totals.get(name)
        if before is None:
            totals[name] = loans
        else:
            totals[name] = before + loans
    return totals


def busy_sites(totals, minimum):
    return [name for name in totals.keys() if totals[name] >= minimum]


def below_target(totals, minimum):
    return {name: minimum - totals[name] for name in totals.keys() if totals[name] < minimum}
```
## Reuse one answer in the next
Every branch is either busy or below target. So `below_target` asks `busy_sites` first and keeps the branches that are not in that list. The rule "at least the minimum" is then written in one place only.
```python
def total_by_site(rows):
    totals = {}
    for row in rows:
        name, loans = row
        so_far = totals.get(name, 0)
        totals[name] = so_far + loans
    return totals


def busy_sites(totals, minimum):
    return [name for name, total in totals.items() if not total < minimum]


def below_target(totals, minimum):
    busy = busy_sites(totals, minimum)
    return {name: minimum - total for name, total in totals.items() if name not in busy}
```

# LAB-06
## Turn bad rows away one check at a time
Labels: common
Each check that fails counts the row and moves on with `continue`. After the checks, the row must be good, so the last line can add it without worry. The report is a list of lines, joined at the end.
```python
def summarize(lines, sites):
    totals = {}
    rejected = 0
    for row in lines:
        if not row.strip():
            continue
        fields = row.split("|")
        if len(fields) != 2:
            rejected += 1
            continue
        name = fields[0].strip()
        text = fields[1].strip()
        if name not in sites or not text.isdecimal() or len(text) > 3:
            rejected += 1
            continue
        totals[name] = totals.get(name, 0) + int(text)
    return totals, rejected


def report_text(totals, rejected):
    rows = [name + "|" + str(loans) + "\n" for name, loans in totals.items()]
    busy = [name for name, loans in totals.items() if loans >= 10]
    rows.append("Busy|" + str(len(busy)) + "\n")
    rows.append("Rejected|" + str(rejected) + "\n")
    return "".join(rows)
```
## One condition for a good row
All the rules for a good row stand in one condition, joined with `and`. The first part checks that there are two fields, and only then do the others look at them. Python stops at the first part that is False, so `fields[1]` is never read when it does not exist. The report grows as one string.
```python
def summarize(lines, sites):
    totals = {}
    rejected = 0
    for row in lines:
        if row.strip():
            fields = [field.strip() for field in row.split("|")]
            if len(fields) == 2 and fields[0] in sites and fields[1].isdecimal() and len(fields[1]) <= 3:
                name, text = fields
                totals[name] = totals.get(name, 0) + int(text)
            else:
                rejected += 1
    return totals, rejected


def report_text(totals, rejected):
    text = ""
    for name, loans in totals.items():
        text += name + "|" + str(loans) + "\n"
    busy = len([loans for loans in totals.values() if loans >= 10])
    text += "Busy|" + str(busy) + "\n"
    text += "Rejected|" + str(rejected) + "\n"
    return text
```
## Give the checking its own function
`read_row` looks at one row and returns a pair, or `None` if the row is bad. `summarize` then only counts and adds. You can test `read_row` alone with one strange row, without a file.
```python
def read_row(row, sites):
    fields = row.split("|")
    if len(fields) != 2:
        return None
    name = fields[0].strip()
    text = fields[1].strip()
    if name in sites and text.isdecimal() and len(text) <= 3:
        return name, int(text)
    return None


def summarize(lines, sites):
    totals = {}
    rejected = 0
    filled = [row for row in lines if row.strip()]
    for row in filled:
        result = read_row(row, sites)
        if result is None:
            rejected += 1
        else:
            name, loans = result
            totals[name] = totals.get(name, 0) + loans
    return totals, rejected


def report_text(totals, rejected):
    rows = [name + "|" + str(loans) for name, loans in totals.items()]
    rows.append("Busy|" + str(len([n for n in totals.values() if n >= 10])))
    rows.append("Rejected|" + str(rejected))
    return "\n".join(rows) + "\n"
```
