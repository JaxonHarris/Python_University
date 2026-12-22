# HW-007
## Unpack the three fields
Labels: common
Each row is split once into three named fields, so the condition reads like a sentence. The report collects its lines in a list and joins them at the end.
```python
def process_line(line):
    device, sector, status = line.strip().split(", ")
    prefix = ""
    if status == "offline":
        prefix = "OFFLINE: "
    return prefix + line.strip() + "\n"


def count_offline(lines):
    total = 0
    for line in lines:
        device, sector, status = line.strip().split(", ")
        if status == "offline":
            total = total + 1
    return total


def build_report(lines):
    parts = []
    for line in lines:
        parts.append(process_line(line))
    parts.append("total offline: " + str(count_offline(lines)) + "\n")
    return "".join(parts)


with open("roster.txt") as source:
    rows = []
    for row in source:
        rows.append(row)

report = build_report(rows)

with open("roster_report.txt", "w") as output:
    output.write(report)
```
## Return early and grow one string
`process_line` has two `return` lines, one for each case, so it needs no `prefix`. The status is the last field, which is `[-1]`. The report starts as an empty string and grows line by line. The file is read with `.readline()`: at the end of the file it gives `""`, which stops the loop.
```python
def process_line(line):
    clean = line.strip()
    if clean.split(", ")[-1] == "offline":
        return "OFFLINE: " + clean + "\n"
    return clean + "\n"


def count_offline(lines):
    total = 0
    for line in lines:
        if line.strip().split(", ")[-1] == "offline":
            total = total + 1
    return total


def build_report(lines):
    text = ""
    for line in lines:
        text = text + process_line(line)
    text = text + "total offline: " + str(count_offline(lines)) + "\n"
    return text


rows = []
with open("roster.txt") as source:
    row = source.readline()
    while row:
        rows.append(row)
        row = source.readline()

report = build_report(rows)

with open("roster_report.txt", "w") as output:
    output.write(report)
```
## Take the row apart and put it together again
The fields stay in a list. An offline row gets a new first field, and `", ".join(...)` turns the list back into a line. The count collects the offline devices and takes the length of that list, which is useful if someone later asks which devices they are.
```python
def process_line(line):
    fields = line.strip().split(", ")
    if fields[2] == "offline":
        fields[0] = "OFFLINE: " + fields[0]
    return ", ".join(fields) + "\n"


def count_offline(lines):
    offline = []
    for line in lines:
        fields = line.strip().split(", ")
        if fields[2] == "offline":
            offline.append(fields[0])
    return len(offline)


def build_report(lines):
    parts = []
    for line in lines:
        parts.append(process_line(line))
    summary = "total offline: " + str(count_offline(lines)) + "\n"
    return "".join(parts) + summary


with open("roster.txt") as source:
    rows = []
    for row in source:
        rows.append(row)

report = build_report(rows)

with open("roster_report.txt", "w") as output:
    output.write(report)
```
## Loops that fit on one line
Labels: preview L017
A list comprehension builds a list in one line. `[process_line(line) for line in lines]` means: call `process_line` for every line and keep the results. With an `if` at the end it keeps only some of them, which is a quick way to count.
```python
def process_line(line):
    device, sector, status = line.strip().split(", ")
    prefix = ""
    if status == "offline":
        prefix = "OFFLINE: "
    return prefix + line.strip() + "\n"


def count_offline(lines):
    return len([line for line in lines if line.strip().split(", ")[2] == "offline"])


def build_report(lines):
    parts = [process_line(line) for line in lines]
    parts.append("total offline: " + str(count_offline(lines)) + "\n")
    return "".join(parts)


with open("roster.txt") as source:
    rows = [row for row in source]

report = build_report(rows)

with open("roster_report.txt", "w") as output:
    output.write(report)
```

# LAB-04 · Parts 2-3
## A dictionary for counts, a list for order
Labels: common
The report is built in three steps that follow the instructions: device lines, the total, then the sectors. A new sector is added to the `order` list the first time it appears. After that, every row adds 1 to its count.
```python
def process_line(line):
    device, sector, status = line.strip().split(", ")
    prefix = ""
    if status == "offline":
        prefix = "OFFLINE: "
    return prefix + line.strip() + "\n"


def count_offline(lines):
    total = 0
    for line in lines:
        device, sector, status = line.strip().split(", ")
        if status == "offline":
            total = total + 1
    return total


def build_report(lines):
    parts = []
    for line in lines:
        parts.append(process_line(line))
    parts.append("total offline: " + str(count_offline(lines)) + "\n")

    counts = {}
    order = []
    for line in lines:
        device, sector, status = line.strip().split(", ")
        if sector not in counts:
            order.append(sector)
            counts[sector] = 0
        counts[sector] = counts[sector] + 1
    for sector in order:
        parts.append(sector + ": " + str(counts[sector]) + "\n")
    return "".join(parts)


with open("roster.txt") as source:
    rows = []
    for row in source:
        rows.append(row)

report = build_report(rows)

with open("roster_report.txt", "w") as output:
    output.write(report)
```
## Count first, then walk through the rows again
The first loop writes the device lines and counts the sectors with `.get(sector, 0)`, so a new sector needs no special case. The second loop goes through the same rows to find the order and prints each sector only once. It reads the rows twice, but each loop has one clear job.
```python
def process_line(line):
    clean = line.strip()
    if clean.split(", ")[-1] == "offline":
        return "OFFLINE: " + clean + "\n"
    return clean + "\n"


def count_offline(lines):
    total = 0
    for line in lines:
        if line.strip().split(", ")[-1] == "offline":
            total = total + 1
    return total


def build_report(lines):
    text = ""
    counts = {}
    for line in lines:
        text = text + process_line(line)
        sector = line.strip().split(", ")[1]
        counts[sector] = counts.get(sector, 0) + 1
    text = text + "total offline: " + str(count_offline(lines)) + "\n"

    written = []
    for line in lines:
        sector = line.strip().split(", ")[1]
        if sector not in written:
            written.append(sector)
            text = text + sector + ": " + str(counts[sector]) + "\n"
    return text


rows = []
with open("roster.txt") as source:
    row = source.readline()
    while row:
        rows.append(row)
        row = source.readline()

report = build_report(rows)

with open("roster_report.txt", "w") as output:
    output.write(report)
```
## One small helper for the splitting
All three functions need a field from a row. `field(line, 2)` does the stripping and splitting in one place, so a change in the file format means one change in the code. `build_report` then needs only one loop over the rows.
```python
def field(line, position):
    return line.strip().split(", ")[position]


def process_line(line):
    if field(line, 2) == "offline":
        return "OFFLINE: " + line.strip() + "\n"
    return line.strip() + "\n"


def count_offline(lines):
    total = 0
    for line in lines:
        if field(line, 2) == "offline":
            total = total + 1
    return total


def build_report(lines):
    parts = []
    order = []
    counts = {}
    for line in lines:
        parts.append(process_line(line))
        sector = field(line, 1)
        if sector not in order:
            order.append(sector)
        counts[sector] = counts.get(sector, 0) + 1

    parts.append("total offline: " + str(count_offline(lines)) + "\n")
    for sector in order:
        parts.append(sector + ": " + str(counts[sector]) + "\n")
    return "".join(parts)


with open("roster.txt") as source:
    rows = []
    for row in source:
        rows.append(row)

report = build_report(rows)

with open("roster_report.txt", "w") as output:
    output.write(report)
```
## Let a Counter count the sectors
Labels: preview L102
A `Counter` is a dictionary made for counting. It keeps the sectors in the order in which they first appear, so the separate `order` list is not needed. The f-strings, such as `f"{sector}: {count}\n"`, fill the values into the text without `str()` and plus signs. The file part at the bottom stays the same.
```python
from collections import Counter


def field(line, position):
    return line.strip().split(", ")[position]


def process_line(line):
    prefix = "OFFLINE: " if field(line, 2) == "offline" else ""
    return prefix + line.strip() + "\n"


def count_offline(lines):
    return len([line for line in lines if field(line, 2) == "offline"])


def build_report(lines):
    parts = [process_line(line) for line in lines]
    parts.append(f"total offline: {count_offline(lines)}\n")
    sectors = Counter(field(line, 1) for line in lines)
    for sector, count in sectors.items():
        parts.append(f"{sector}: {count}\n")
    return "".join(parts)


with open("roster.txt") as source:
    rows = list(source)

report = build_report(rows)

with open("roster_report.txt", "w") as output:
    output.write(report)
```
