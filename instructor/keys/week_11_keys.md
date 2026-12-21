# Pack 11 · Private instructor guide

Discuss homework after an attempt. Hold quiz explanations for full submission. Keep each solution in its own file.

## HW-014 · 20 points

```python
import argparse

def spare_spaces(books, capacity):
    if books < 0 or capacity < 1:
        raise ValueError("invalid quantity or capacity")
    remainder = books % capacity
    if remainder == 0:
        return 0
    return capacity - remainder

def main(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument("books", type=int)
    parser.add_argument("--capacity", type=int, default=6)
    args = parser.parse_args(argv)
    try:
        spaces = spare_spaces(args.books, args.capacity)
    except ValueError:
        parser.error("books must be nonnegative and capacity positive")
    else:
        print(spaces)

if __name__ == "__main__":
    main(None)
```

Calculation 6 for zero, exact and partial crates. Validation 3 for both constraints before arithmetic. Parser and output 5 for positional conversion, optional default, error and output. Guard 2. Checks 4 for observed 0, 0, 5, 1 and invalid capacity plus explaining why importing should neither parse nor print.

## Lab · 40 points

```python
import argparse
import csv
from pathlib import Path

def summarize(path, branch):
    selected = total = filtered = rejected = 0
    with path.open(encoding="utf-8", newline="") as source:
        reader = csv.reader(source)
        if next(reader, None) != ["branch", "count"]:
            raise ValueError("invalid header")
        for row in reader:
            if len(row) != 2 or not row[0].strip():
                rejected += 1
                continue
            try:
                count = int(row[1])
            except ValueError:
                rejected += 1
                continue
            if count < 0:
                rejected += 1
            elif branch is not None and row[0].strip() != branch:
                filtered += 1
            else:
                selected += 1
                total += count
    return selected, total, filtered, rejected

def main(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument("filename")
    parser.add_argument("--branch")
    args = parser.parse_args(argv)
    branch = args.branch
    if branch is not None:
        branch = branch.strip()
        if not branch:
            parser.error("blank branch")
    try:
        selected, total, filtered, rejected = summarize(Path(args.filename), branch)
    except FileNotFoundError:
        parser.error("missing input")
    except ValueError:
        parser.error("invalid header")
    else:
        print(selected, total, filtered, rejected)

if __name__ == "__main__":
    main(None)
```

Grade under the readable UTF-8 and well-formed CSV assumptions. Path, CSV handling and exact header 2 each. Validation 10 for shape, name, conversion, range and continued processing. Accounting 2 per field. CLI 6 for options, guard and output. Messages 4 for missing and invalid header. Evidence 6 for sample, empty cases and validation order.

| Branch | Selected | Quantity | Filtered | Rejected |
|---|---|---|---|---|
| All | 4 | 9 | 0 | 4 |
| Bay, East | 3 | 7 | 1 | 4 |
| Hill | 1 | 2 | 3 | 4 |
| Unknown | 0 | 0 | 4 | 4 |

Every row contributes to one of three row counters. Filtering Hill first would hide its two invalid counts. Header alone yields four zeros. Missing header and swapped columns fail validation. Missing path triggers the separate file handler.

## Quiz · 20 points

Award one point for the answer and one for reasoning.

1. ready followed by 8. The file runs as the main program.
2. ready followed by 6. The first print is unconditional and the guarded call is skipped.
3. `print(double(3))`. Only double is bound by that import.
4. practice/counts.csv. The working directory controls this relative path.
5. `['North, Bay', '12']`. Quotes protect the comma and default fields are strings.
6. None versus `['name', 'count']`. Only the empty file is exhausted before the first call.
7. Filtered then rejected. Zero is valid and the negative fails before branch matching.
8. `python3 desk.py "North Bay" --limit 2`. Quotes keep the words in a single argument.
9. site is the string Hill and limit is the integer 5 from the default.
10. The negative parses as an integer while two fails conversion. Check for a value below zero and call parser.error before calculation.

## Recovery

Check import behavior (1–3), path and row handling (4–7) and CLI rules (8–10) separately against 85% with practical evidence. Trace one startup, mark field boundaries or map argument strings to attributes as needed. Practice on a toy returns file. Retest independently with new quoted room names, a different count limit and a guarded report. Preserve attempt history.
