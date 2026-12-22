# HW-035
## Read each number through a helper
Labels: common
The inner function `count` reads one field and checks it. Every number goes through it, the version too, so no field can be forgotten. A missing field gives `None`, which is not an `int`, and is rejected by the same line. After the checks, the arithmetic is safe.
```python
def slots(record):
    def count(field):
        value = record.get(field)
        if type(value) is not int or value < 0:
            raise ValueError(f"{field} must be a whole number from 0 up")
        return value

    version = count("version")
    if version == 1:
        return count("slots")
    if version == 2:
        rows, per_row = count("rows"), count("per_row")
        if per_row == 0:
            raise ValueError("per_row must be positive")
        return rows * per_row
    raise ValueError(f"unsupported version: {version}")
```
## Write one function for each version
Each version has its own small reader, and a dictionary picks the right one. Version 3 would be one new function and one new entry, and the old readers stay untouched. That is worth it when the versions differ a lot.
```python
def read_count(record, field, smallest=0):
    value = record.get(field)
    if type(value) is not int or value < smallest:
        raise ValueError(f"{field} must be a whole number from {smallest} up")
    return value


def slots_v1(record):
    return read_count(record, "slots")


def slots_v2(record):
    return read_count(record, "rows") * read_count(record, "per_row", smallest=1)


READERS = {1: slots_v1, 2: slots_v2}


def slots(record):
    version = read_count(record, "version")
    if version not in READERS:
        raise ValueError(f"unsupported version: {version}")
    read_slots = READERS[version]
    return read_slots(record)
```
## Describe the versions in a table
The table says which fields each version needs and how small they may be. The loop checks them and multiplies them, for any version. This works because both versions are products: version 1 has only one factor. A version with a sum in it would not fit into this table.
```python
FIELDS = {1: {"slots": 0}, 2: {"rows": 0, "per_row": 1}}


def slots(record):
    version = record.get("version")
    if type(version) is not int or version not in FIELDS:
        raise ValueError("unsupported version")
    total = 1
    for field, smallest in FIELDS[version].items():
        value = record.get(field)
        if type(value) is not int or value < smallest:
            raise ValueError(f"{field} must be a whole number from {smallest} up")
        total *= value
    return total
```

# LAB-32
## Index both feeds by ID
Labels: common
Each feed becomes a dictionary from ID to `Snapshot`. The loop finds duplicates while it fills the dictionary. After that, the two feeds are easy to compare, because equal IDs find each other and the order no longer matters. Two snapshots are equal when their counts are equal.
```python
def normalize(row):
    def count(field):
        value = row.get(field)
        if type(value) is not int or value < 0:
            raise ValueError(f"{field} must be a whole number from 0 up")
        return value

    version = count("version")
    if version == 1:
        return Snapshot(count("free"))
    if version == 2:
        capacity, held = count("capacity"), count("held")
        if held <= capacity:
            return Snapshot(capacity - held)
    raise ValueError("unknown version or too many holds")


def compare(old, new):
    def index(feed, version):
        found = {}
        for key, row in feed:
            if key in found or row.get("version") != version:
                raise ValueError("duplicate ID or wrong version")
            found[key] = normalize(row)
        return found

    before, after = index(old, 1), index(new, 2)
    if not before or before.keys() != after.keys():
        raise ValueError("both feeds need the same IDs")
    return sorted(key for key in before if before[key] != after[key])
```
## Notice duplicates by the length
A dictionary keeps each ID once. If it has fewer entries than the feed has rows, an ID came twice. The check is one line, but it cannot say which ID it was. The helpers stand outside, so you can test them one by one.
```python
def whole_number(row, field):
    value = row.get(field)
    if type(value) is not int or value < 0:
        raise ValueError(f"{field} must be a whole number from 0 up")
    return value


def normalize(row):
    version = whole_number(row, "version")
    if version == 1:
        free = whole_number(row, "free")
    elif version == 2:
        free = whole_number(row, "capacity") - whole_number(row, "held")
    else:
        raise ValueError(f"unsupported version: {version}")
    if free < 0:
        raise ValueError("more holds than capacity")
    return Snapshot(free)


def snapshots(feed, version):
    if any(row.get("version") != version for _, row in feed):
        raise ValueError(f"every row needs version {version}")
    found = {key: normalize(row) for key, row in feed}
    if not found or len(found) != len(feed):
        raise ValueError("the feed is empty or an ID is repeated")
    return found


def compare(old, new):
    before, after = snapshots(old, 1), snapshots(new, 2)
    if before.keys() != after.keys():
        raise ValueError("the feeds have different IDs")
    return sorted(key for key in before if before[key] != after[key])
```
## Walk through both feeds side by side
After sorting by ID, matching rows stand at the same position, and `zip` reads them as pairs. The answer is already in order. `sorted` makes new lists, so the inputs do not change. The checks before the loop are needed: `zip` would stop at the shorter list and say nothing.
```python
def normalize(row):
    fields = {1: ["free"], 2: ["capacity", "held"]}
    version = row.get("version")
    if type(version) is not int or version not in fields:
        raise ValueError("unsupported version")
    counts = [row.get(field) for field in fields[version]]
    if any(type(count) is not int or count < 0 for count in counts):
        raise ValueError("counts must be whole numbers from 0 up")
    free = counts[0] - sum(counts[1:])
    if free < 0:
        raise ValueError("more holds than capacity")
    return Snapshot(free)


def compare(old, new):
    left = sorted(old, key=lambda pair: pair[0])
    right = sorted(new, key=lambda pair: pair[0])
    ids = [key for key, _ in left]
    if not ids or len(set(ids)) != len(ids) or ids != [key for key, _ in right]:
        raise ValueError("both feeds need the same IDs, each one once")
    changed = []
    for (key, before), (_, after) in zip(left, right):
        if before.get("version") != 1 or after.get("version") != 2:
            raise ValueError("wrong version")
        if normalize(before) != normalize(after):
            changed.append(key)
    return changed
```
