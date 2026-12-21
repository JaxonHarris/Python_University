# Pack 13 · Private instructor guide

Discuss homework after an attempt. Withhold quiz explanations until full submission. Run each listing separately.

## HW-016 · 20 points

```python
import unittest

class ShelfError(ValueError):
    pass

def parse_shelf(text: str) -> int:
    code = text.strip()
    if len(code) != 2 or not code.isascii() or not code.isdigit():
        raise ValueError("invalid format")
    number = int(code)
    if not 1 <= number <= 24:
        raise ShelfError("outside range")
    return number

def tally(codes: list[str]) -> dict[str, int]:
    counts = dict(attempts=0, accepted=0, format=0, range=0)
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

class ShelfTests(unittest.TestCase):
    def test_limits(self):
        self.assertEqual(parse_shelf("01"), 1)
        self.assertEqual(parse_shelf("24"), 24)

    def test_outside(self):
        with self.assertRaises(ShelfError):
            parse_shelf("00")

    def test_batch(self):
        result = tally([" 01 ", "00", "24", "25", "7", "１２"])
        self.assertEqual(result, dict(attempts=6, accepted=2, format=2, range=2))
        self.assertEqual(result["attempts"], result["accepted"] + result["format"] + result["range"])

    def test_empty(self):
        self.assertEqual(tally([]), dict(attempts=0, accepted=0, format=0, range=0))

if __name__ == "__main__":
    unittest.main()
```

Award 4 for strip, length, ASCII and digit checks. Conversion and range 4 including specific error. Ordered handlers, else and finally 2 each. Four test categories 1 each. Explanation 2 for showing how the broad handler absorbs both range errors.

## Lab · 40 points

```python
import unittest

class BlankLabel(ValueError):
    pass

class TooWide(ValueError):
    pass

class Base:
    def prepare(self, text: str) -> str:
        return text

class Clean(Base):
    def prepare(self, text: str) -> str:
        value = text.strip()
        if not value:
            raise BlankLabel("blank")
        return super().prepare(value)

class Limit(Base):
    def prepare(self, text: str) -> str:
        if len(text.encode("utf-8")) > 4:
            raise TooWide("over budget")
        return super().prepare(text)

class Printer(Clean, Limit):
    pass

def process(labels):
    printer = Printer()
    accepted = []
    blank = wide = attempts = 0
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

class PrinterTests(unittest.TestCase):
    def test_sample(self):
        rows = [" ABCD\n", "  ", "éAB", "e\u0301AB", "Ω7", "12345"]
        before = rows.copy()
        result = process(rows)
        self.assertEqual(result, (["ABCD", "éAB", "Ω7"], 1, 2, 6))
        self.assertEqual(rows, before)
        good, blank, wide, attempts = result
        self.assertEqual(len(good) + blank + wide, attempts)

    def test_empty(self):
        self.assertEqual(process([]), ([], 0, 0, 0))

    def test_blank(self):
        with self.assertRaises(BlankLabel):
            Printer().prepare("  ")

    def test_wide(self):
        with self.assertRaises(TooWide):
            Printer().prepare("e\u0301AB")

    def test_boundary(self):
        self.assertEqual(Printer().prepare("éAB"), "éAB")
        self.assertEqual(Printer().prepare("ABCD\n"), "ABCD")

if __name__ == "__main__":
    unittest.main()
```

Award 4 for the order Printer, Clean, Limit, Base, object and 4 for forwarding each successful step exactly once. Cleaning and encoded size 4 each. Exception separation 4, success list 3, finally 3. Award 2 per test category including conservation and source preservation in the sample. Trace 2 for showing that stripping reduces the first label from six bytes to four. Reversing the bases rejects it. Explanation 2 for distinguishing four bytes for éAB from five for e plus combining acute plus AB.

## Quiz · 20 points

Award one point for each answer and one for supporting reasoning.

1. Two code points and three bytes. A needs one byte and é needs two.
2. Two. The combining mark attaches visually to the preceding letter.
3. 0 and -1. Zero is false and -1 true, reversing the intended interpretation for those cases.
4. Strings are immutable. Assign `tag = tag.strip()` to retain the result.
5. value then done. Put LimitError before ValueError because it is a subclass.
6. ok from else and done from finally. Four passes without an exception.
7. done prints and TypeError propagates. Neither handler matches.
8. Pair, Left, Right, End, object. The shared base occurs once.
9. XLR becomes XL. The direct call skips Right.
10. True then False. Pair inherits Right but Pair is the exact type.

## Recovery

Check text (1–4), errors (5–7) and inheritance (8–10) separately against 85% with related practical evidence. Trace one UTF-8 conversion, mark the first matching handler or walk the MRO. Retest independently using a five-byte limit, a fresh error subclass and a new order of transformations. Preserve attempt history.
