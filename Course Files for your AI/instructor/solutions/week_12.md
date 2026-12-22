# HW-015
## Convert, check, return
Labels: common
`int()` already raises `ValueError` for text like `bad`, so there is nothing extra to write for that case. The chained comparison says exactly which numbers are allowed, with both ends included.
```python
def parse_box(raw: str) -> int:
    number = int(raw)
    if not 0 <= number <= 8:
        raise ValueError("a box holds 0 through 8 items")
    return number
```
## Good numbers leave first
A good number returns inside the `if`. Whatever reaches the last line must be out of range. `range(9)` holds the numbers 0 through 8: the end of a range is never included, so writing `range(8)` here is an easy mistake. Your test for `"8"` catches it.
```python
def parse_box(raw: str) -> int:
    number = int(raw)
    if number in range(9):
        return number
    raise ValueError("outside the range 0 through 8")
```
## A clear message for each problem
The error from `int()` mentions "invalid literal", which does not help the person at the desk. Here each problem gets its own message in plain words. The type of the error stays `ValueError`, so the tests do not notice a difference.
```python
def parse_box(raw: str) -> int:
    try:
        number = int(raw)
    except ValueError:
        raise ValueError("please enter a whole number")
    if number < 0:
        raise ValueError("a box cannot hold fewer than 0 items")
    if number > 8:
        raise ValueError("a box holds at most 8 items")
    return number
```

# LAB-12
## Stop at the first problem
Labels: common
`add` looks for one problem after another. Each one counts the row and leaves the method, so only a clean row reaches the last line. `audit` reads the header with `next(reader, None)`, which gives `None` for empty input.
```python
class Catalog:
    def __init__(self):
        self.totals: dict[str, int] = {}
        self.rejected = 0

    def add(self, row: list[str]) -> None:
        if len(row) != 2 or not row[0].strip():
            self.rejected += 1
            return
        tag = row[0].strip()
        try:
            count = int(row[1])
        except ValueError:
            self.rejected += 1
            return
        if count < 0:
            self.rejected += 1
            return
        self.totals[tag] = self.totals.get(tag, 0) + count

    def ranked(self) -> list[tuple[str, int]]:
        return sorted(self.totals.items(), key=quantity, reverse=True)


def audit(lines: list[str]) -> Catalog:
    reader = csv.reader(lines)
    if next(reader, None) != ["tag", "count"]:
        raise ValueError("wrong header")
    result = Catalog()
    for row in reader:
        result.add(row)
    return result
```
## One except for every bad row
Inside `try`, every problem ends in a `ValueError`. Unpacking helps here: `tag, text = row` raises `ValueError` by itself when a row does not have exactly two fields. So the rejected counter appears only once, and the `else` part stores the good rows.
```python
class Catalog:
    def __init__(self):
        self.totals: dict[str, int] = {}
        self.rejected = 0

    def add(self, row: list[str]) -> None:
        try:
            tag, text = row
            tag = tag.strip()
            count = int(text)
            if tag == "" or count < 0:
                raise ValueError("blank tag or negative count")
        except ValueError:
            self.rejected += 1
        else:
            self.totals[tag] = self.totals.get(tag, 0) + count

    def ranked(self) -> list[tuple[str, int]]:
        pairs = list(self.totals.items())
        pairs.sort(key=quantity, reverse=True)
        return pairs


def audit(lines: list[str]) -> Catalog:
    rows = list(csv.reader(lines))
    if not rows or rows[0] != ["tag", "count"]:
        raise ValueError("the first line must be tag,count")
    result = Catalog()
    for row in rows[1:]:
        result.add(row)
    return result
```
## Separate reading from storing
`read_row` decides whether a row is good and returns a clean pair or `None`. The class only counts and stores. You can test the rules for a row without a `Catalog`, and the class would not change if the rules did.
```python
def read_row(row: list[str]):
    if len(row) != 2:
        return None
    tag = row[0].strip()
    try:
        count = int(row[1])
    except ValueError:
        return None
    if tag and count >= 0:
        return tag, count
    return None


class Catalog:
    def __init__(self):
        self.totals: dict[str, int] = {}
        self.rejected = 0

    def add(self, row: list[str]) -> None:
        pair = read_row(row)
        if pair is None:
            self.rejected += 1
        else:
            tag, count = pair
            if tag not in self.totals:
                self.totals[tag] = 0
            self.totals[tag] += count

    def ranked(self) -> list[tuple[str, int]]:
        pairs = [(tag, total) for tag, total in self.totals.items()]
        return sorted(pairs, key=quantity, reverse=True)


def audit(lines: list[str]) -> Catalog:
    result = Catalog()
    reader = csv.reader(lines)
    header = next(reader, [])
    if header != ["tag", "count"]:
        raise ValueError("wrong header")
    for row in reader:
        result.add(row)
    return result
```
