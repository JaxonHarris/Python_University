# HW-014
## Fill the last crate
Labels: common
`books % capacity` is the number of books in the last crate. If it is 0, every crate is full and nothing is spare. Otherwise the spare places are the rest of that crate. `main` calculates inside `try` and prints in the `else`, so only the calculation is guarded.
```python
import argparse


def spare_spaces(books, capacity):
    if books < 0 or capacity < 1:
        raise ValueError("books must be 0 or more and capacity 1 or more")
    in_last_crate = books % capacity
    if in_last_crate == 0:
        return 0
    return capacity - in_last_crate


def main(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument("books", type=int)
    parser.add_argument("--capacity", type=int, default=6)
    args = parser.parse_args(argv)
    try:
        spaces = spare_spaces(args.books, args.capacity)
    except ValueError:
        parser.error("books must be 0 or more and capacity 1 or more")
    else:
        print(spaces)


if __name__ == "__main__":
    main(None)
```
## Work out the crates first
This version follows the story: how many crates do we need, how many places do they have, and how many stay empty? `math.ceil` rounds up, so one extra book already needs another crate. For extremely large numbers, `/` loses accuracy, and the `%` version is safer.
```python
import argparse
import math


def spare_spaces(books, capacity):
    if books < 0:
        raise ValueError("books cannot be negative")
    if capacity < 1:
        raise ValueError("capacity must be at least 1")
    crates = math.ceil(books / capacity)
    places = crates * capacity
    return places - books


def main(argv):
    parser = argparse.ArgumentParser(description="Spare places in the last crate")
    parser.add_argument("books", type=int)
    parser.add_argument("--capacity", type=int, default=6)
    args = parser.parse_args(argv)
    try:
        print(spare_spaces(args.books, args.capacity))
    except ValueError as problem:
        parser.error(str(problem))


if __name__ == "__main__":
    main(None)
```
## Add crates until the books fit
A loop adds one crate at a time, the way you would do it in the storeroom. It is slow for a huge number of books, but there is no rounding or remainder to think about. Zero books need zero crates, so the loop does not run at all.
```python
import argparse


def spare_spaces(books, capacity):
    if books < 0 or capacity < 1:
        raise ValueError("invalid quantity or capacity")
    places = 0
    while places < books:
        places += capacity
    return places - books


def main(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument("books", type=int)
    parser.add_argument("--capacity", type=int, default=6)
    args = parser.parse_args(argv)
    result = None
    try:
        result = spare_spaces(args.books, args.capacity)
    except ValueError:
        parser.error("use 0 or more books and a capacity of 1 or more")
    print(result)


if __name__ == "__main__":
    main(None)
```

# LAB-11
## Check each row, then sort it into a group
Labels: common
Bad rows are counted and skipped first. A good row then belongs to exactly one group: filtered or selected. Because the checks come before the filter, a bad row is counted as bad, whichever branch you ask for.
```python
def summarize(path, branch):
    selected = 0
    total = 0
    filtered = 0
    rejected = 0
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
```
## Collect the good rows, then count
`read_count` answers one question: is this row good, and what is its number? The loop keeps the good rows in a list. After that, the selected rows are a comprehension, and the other numbers follow from the lengths of the lists.
```python
def read_count(row):
    if len(row) != 2 or not row[0].strip():
        return None
    try:
        count = int(row[1])
    except ValueError:
        return None
    if count < 0:
        return None
    return count


def summarize(path, branch):
    with path.open(encoding="utf-8", newline="") as source:
        reader = csv.reader(source)
        header = next(reader, None)
        if header != ["branch", "count"]:
            raise ValueError("invalid header")
        rows = [row for row in reader]

    good = []
    for row in rows:
        count = read_count(row)
        if count is not None:
            good.append((row[0].strip(), count))

    counts = [count for name, count in good if branch is None or name == branch]
    total = 0
    for count in counts:
        total += count
    return len(counts), total, len(good) - len(counts), len(rows) - len(good)


def main(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument("filename")
    parser.add_argument("--branch")
    args = parser.parse_args(argv)
    if args.branch is None:
        branch = None
    else:
        branch = args.branch.strip()
        if branch == "":
            parser.error("the branch name is blank")
    try:
        numbers = summarize(Path(args.filename), branch)
    except FileNotFoundError:
        parser.error("there is no such file")
    except ValueError:
        parser.error("the header must be branch,count")
    print(" ".join([str(number) for number in numbers]))
```
## Raise one error for every kind of bad row
Inside `try`, each problem raises a `ValueError`: the wrong number of fields, a blank name or a negative count. `int()` does the same for text that is not a number. One `except` then counts them all, and the `else` part handles the good rows.
```python
def summarize(path, branch):
    selected, total, filtered, rejected = 0, 0, 0, 0
    with path.open(encoding="utf-8", newline="") as source:
        reader = csv.reader(source)
        if next(reader, None) != ["branch", "count"]:
            raise ValueError("invalid header")
        for row in reader:
            try:
                if len(row) != 2:
                    raise ValueError("wrong number of fields")
                name = row[0].strip()
                count = int(row[1])
                if name == "" or count < 0:
                    raise ValueError("blank name or negative count")
            except ValueError:
                rejected += 1
            else:
                if branch is None or name == branch:
                    selected += 1
                    total += count
                else:
                    filtered += 1
    return selected, total, filtered, rejected


def main(argv):
    parser = argparse.ArgumentParser(description="Count the deliveries of one branch")
    parser.add_argument("filename")
    parser.add_argument("--branch")
    args = parser.parse_args(argv)
    branch = args.branch
    if branch is not None and not branch.strip():
        parser.error("blank branch")
    if branch is not None:
        branch = branch.strip()

    problem = ""
    try:
        selected, total, filtered, rejected = summarize(Path(args.filename), branch)
    except FileNotFoundError:
        problem = "missing input"
    except ValueError:
        problem = "invalid header"
    if problem:
        parser.error(problem)
    print(selected, total, filtered, rejected)
```
