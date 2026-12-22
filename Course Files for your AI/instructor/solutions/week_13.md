# HW-016
## Ask Python about the text
Labels: common
`.isascii()` and `.isdigit()` together accept only the digits 0 to 9. `tally` lists `ShelfError` before `ValueError`, because every `ShelfError` is also a `ValueError` and Python takes the first `except` that fits.
```python
class ShelfError(ValueError):
    pass


def parse_shelf(text: str) -> int:
    code = text.strip()
    if len(code) != 2 or not code.isascii() or not code.isdigit():
        raise ValueError("a shelf code has two digits")
    number = int(code)
    if not 1 <= number <= 24:
        raise ShelfError("shelves run from 01 to 24")
    return number


def tally(codes: list[str]) -> dict[str, int]:
    counts = {"range": 0, "format": 0, "accepted": 0, "attempts": 0}
    for text in codes:
        try:
            parse_shelf(text)
        except ShelfError:
            counts["range"] += 1
        except ValueError:
            counts["format"] += 1
        else:
            counts["accepted"] += 1
        finally:
            counts["attempts"] += 1
    return counts
```
## Look at each character yourself
The allowed characters stand in one string, and a loop checks each character against it. That leaves no doubt about which digits count. `tally` first gives the result a name, `outcome`, and then uses that name as the dictionary key.
```python
class ShelfError(ValueError):
    pass


def parse_shelf(text: str) -> int:
    code = text.strip()
    if len(code) != 2:
        raise ValueError("wrong length")
    for character in code:
        if character not in "0123456789":
            raise ValueError("only the digits 0 to 9 are allowed")
    number = int(code)
    if number < 1 or number > 24:
        raise ShelfError("no such shelf")
    return number


def tally(codes: list[str]) -> dict[str, int]:
    counts = {"range": 0, "format": 0, "accepted": 0, "attempts": 0}
    for text in codes:
        try:
            parse_shelf(text)
        except ShelfError:
            outcome = "range"
        except ValueError:
            outcome = "format"
        else:
            outcome = "accepted"
        finally:
            counts["attempts"] += 1
        counts[outcome] += 1
    return counts
```
## Good shelves first, separate counters
Here the good number returns inside the `if`, and the error is the last line. `tally` counts in four plain variables and builds the dictionary once, at the end. A typing mistake in a variable name gives an error at once.
```python
class ShelfError(ValueError):
    pass


def parse_shelf(text: str) -> int:
    code = text.strip()
    digits = [c for c in code if "0" <= c <= "9"]
    if len(code) != 2 or len(digits) != 2:
        raise ValueError("a shelf code has two digits")
    number = int(code)
    if number in range(1, 25):
        return number
    raise ShelfError("outside 01 to 24")


def tally(codes: list[str]) -> dict[str, int]:
    out_of_range, bad_format, accepted, attempts = 0, 0, 0, 0
    for text in codes:
        try:
            parse_shelf(text)
        except ShelfError:
            out_of_range += 1
        except ValueError:
            bad_format += 1
        else:
            accepted += 1
        finally:
            attempts += 1
    return {
        "range": out_of_range,
        "format": bad_format,
        "accepted": accepted,
        "attempts": attempts,
    }
```
## Describe the format with a pattern
Labels: preview L049
A regular expression describes what a text looks like. `[0-9]{2}` means exactly two of the digits 0 to 9, and `re.fullmatch` checks the whole text against it. One short pattern replaces three questions about length, script and digits. The range from 1 to 24 is still easier with numbers.
```python
import re


class ShelfError(ValueError):
    pass


def parse_shelf(text: str) -> int:
    code = text.strip()
    if not re.fullmatch("[0-9]{2}", code):
        raise ValueError("a shelf code has two digits")
    number = int(code)
    if not 1 <= number <= 24:
        raise ShelfError("shelves run from 01 to 24")
    return number


def tally(codes: list[str]) -> dict[str, int]:
    counts = {"range": 0, "format": 0, "accepted": 0, "attempts": 0}
    for text in codes:
        try:
            parse_shelf(text)
        except ShelfError:
            counts["range"] += 1
        except ValueError:
            counts["format"] += 1
        else:
            counts["accepted"] += 1
        finally:
            counts["attempts"] += 1
    return counts
```

# LAB-13
## Refuse, then hand over
Labels: common
Each class does its own check and gives the text to the next class with `super()`. `Printer(Clean, Limit)` needs no code of its own: the order of the bases decides that trimming comes before measuring.
```python
class BlankLabel(ValueError):
    pass


class TooWide(ValueError):
    pass


class Clean(Base):
    def prepare(self, text: str) -> str:
        value = text.strip()
        if not value:
            raise BlankLabel("the label is blank")
        return super().prepare(value)


class Limit(Base):
    def prepare(self, text: str) -> str:
        if len(text.encode("utf-8")) > 4:
            raise TooWide("the label needs more than 4 bytes")
        return super().prepare(text)


class Printer(Clean, Limit):
    pass


def process(labels):
    printer = Printer()
    accepted = []
    blank, wide, attempts = 0, 0, 0
    for label in labels:
        try:
            value = printer.prepare(label)
        except BlankLabel:
            blank += 1
        except TooWide:
            wide += 1
        else:
            accepted.append(value)
        finally:
            attempts += 1
    return accepted, blank, wide, attempts
```
## Fixed messages and a named limit
Each exception sets its own message, so the line that raises it stays short. The limit is a class attribute with a name, `max_bytes`, and not a lonely 4 in the middle of the code. A printer with wider labels would change only that line.
```python
class BlankLabel(ValueError):
    def __init__(self):
        super().__init__("the label is blank")


class TooWide(ValueError):
    def __init__(self):
        super().__init__("the label is too wide")


class Clean(Base):
    def prepare(self, text: str) -> str:
        value = text.strip()
        if value:
            return super().prepare(value)
        raise BlankLabel()


class Limit(Base):
    max_bytes = 4

    def prepare(self, text: str) -> str:
        size = len(text.encode("utf-8"))
        if size <= self.max_bytes:
            return super().prepare(text)
        raise TooWide()


class Printer(Clean, Limit):
    pass


def process(labels):
    printer = Printer()
    counts = {"blank": 0, "wide": 0, "attempts": 0}
    accepted = []
    for label in labels:
        try:
            value = printer.prepare(label)
        except BlankLabel:
            counts["blank"] += 1
        except TooWide:
            counts["wide"] += 1
        else:
            accepted.append(value)
        finally:
            counts["attempts"] += 1
    return accepted, counts["blank"], counts["wide"], counts["attempts"]
```
## Pass it on first, check the answer
`Limit` can also hand the text over first and measure what comes back. The result is the same here, because `Base` returns the text unchanged. If a later class added a border to the label, this version would measure the finished label. `process` keeps the refused labels in lists and counts them at the end.
```python
class BlankLabel(ValueError):
    pass


class TooWide(ValueError):
    pass


class Clean(Base):
    def prepare(self, text: str) -> str:
        if text.strip() == "":
            raise BlankLabel("blank")
        return super().prepare(text.strip())


class Limit(Base):
    def prepare(self, text: str) -> str:
        finished = super().prepare(text)
        data = finished.encode("utf-8")
        if len(data) > 4:
            raise TooWide("over 4 bytes")
        return finished


class Printer(Clean, Limit):
    pass


def process(labels):
    printer = Printer()
    accepted, blank, wide = [], [], []
    attempts = 0
    for label in labels:
        try:
            value = printer.prepare(label)
        except BlankLabel:
            blank.append(label)
        except TooWide:
            wide.append(label)
        else:
            accepted.append(value)
        finally:
            attempts += 1
    return accepted, len(blank), len(wide), attempts
```
