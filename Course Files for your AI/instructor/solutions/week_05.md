# HW-008
## Copy, append and unpack
Labels: common
`.copy()` says exactly what it does, and the new scan goes onto the copy, so `rows` stays as it was. Unpacking gives both halves of a pair a name. A set drops the repeats, so its length is the number of different IDs.
```python
def preview(rows, extra):
    result = rows.copy()
    result.append(extra)
    return result


def branch_ids(rows, wanted):
    ids = []
    for book, branch in rows:
        if branch == wanted:
            ids.append(book)
    return ids


def distinct_count(ids):
    return len(set(ids))
```
## Build every collection yourself
Here a loop fills each new list and the set. It is longer, but it shows what `.copy()` and `set(...)` do for you: visit every item and add it to something new.
```python
def preview(rows, extra):
    result = []
    for row in rows:
        result.append(row)
    result.append(extra)
    return result


def branch_ids(rows, wanted):
    ids = []
    for row in rows:
        book, branch = row
        if branch == wanted:
            ids.append(book)
    return ids


def distinct_count(ids):
    seen = set()
    for book in ids:
        seen.add(book)
    return len(seen)
```
## Skip what you don't need
`list(rows)` is another way to copy a list. In the loop, `continue` skips the other branches first, so the last line runs only for the branch you want. The count goes up only when an ID was not in the set before.
```python
def preview(rows, extra):
    result = list(rows)
    result.append(extra)
    return result


def branch_ids(rows, wanted):
    ids = []
    for book, branch in rows:
        if branch != wanted:
            continue
        ids.append(book)
    return ids


def distinct_count(ids):
    seen = set()
    count = 0
    for book in ids:
        if book not in seen:
            seen.add(book)
            count = count + 1
    return count
```
## Filter with a list comprehension
Labels: preview L017
`branch_ids` shrinks to one line: keep the book for every pair whose branch matches. Read it from the middle: for each pair, if the branch is the wanted one, take the book.
```python
def preview(rows, extra):
    result = rows.copy()
    result.append(extra)
    return result


def branch_ids(rows, wanted):
    return [book for book, branch in rows if branch == wanted]


def distinct_count(ids):
    return len(set(ids))
```

# LAB-05
## Collect everything in one loop
Labels: common
Rows from other branches are skipped at the top. For the rest, the loop checks the set **before** it adds the ID. A book that is already in `seen` is a repeat. The dictionary at the end puts the finished pieces under their names.
```python
def reconcile(rows, branch, expected_ids):
    visits = []
    seen = set()
    repeats = []
    for book, site in rows:
        if site != branch:
            continue
        visits.append(book)
        if book in seen:
            repeats.append(book)
        seen.add(book)
    return {
        "events": len(visits),
        "repeats": repeats,
        "matched": expected_ids & seen,
        "missing": expected_ids - seen,
        "unexpected": seen - expected_ids,
    }
```
## One small loop for each question
The first loop answers one question: which IDs did this branch scan? Everything else works from that list. `set(visits)` gives the unique IDs, and a second loop finds the repeats. Small steps like these are easier to test one at a time.
```python
def reconcile(rows, branch, expected_ids):
    visits = []
    for book, site in rows:
        if site == branch:
            visits.append(book)

    repeats = []
    earlier = set()
    for book in visits:
        if book in earlier:
            repeats.append(book)
        else:
            earlier.add(book)

    seen = set(visits)
    matched = expected_ids & seen
    return {
        "events": len(visits),
        "repeats": repeats,
        "matched": matched,
        "missing": expected_ids - matched,
        "unexpected": seen - matched,
    }
```
## Count the scans of each book
A dictionary remembers how often each book was scanned. When the count goes above 1, that scan is a repeat. Choose this version when the desk also wants to know how many times a book came back. The report is filled in one field at a time.
```python
def reconcile(rows, branch, expected_ids):
    visits = []
    repeats = []
    scans = {}
    for book, site in rows:
        if site == branch:
            visits.append(book)
            scans[book] = scans.get(book, 0) + 1
            if scans[book] > 1:
                repeats.append(book)

    seen = set(visits)
    report = {}
    report["events"] = len(visits)
    report["repeats"] = repeats
    report["matched"] = seen & expected_ids
    report["missing"] = expected_ids - seen
    report["unexpected"] = seen - expected_ids
    return report
```
