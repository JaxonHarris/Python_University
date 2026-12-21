# Pack 12 · Private instructor guide

Discuss homework only after a genuine attempt. Hold quiz explanations until complete submission. Run the two solutions separately.

## HW-015 · 20 points

```python
import unittest

def parse_box(raw: str) -> int:
    n = int(raw)
    if not 0 <= n <= 8:
        raise ValueError("outside box range")
    return n

class BoxTests(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(parse_box("0"), 0)

    def test_eight(self):
        self.assertEqual(parse_box("8"), 8)

    def test_low(self):
        with self.assertRaises(ValueError):
            parse_box("-1")

    def test_high(self):
        with self.assertRaises(ValueError):
            parse_box("9")

    def test_word(self):
        with self.assertRaises(ValueError):
            parse_box("bad")

if __name__ == "__main__":
    unittest.main()
```

Hints 3 for both types. Conversion 2 and inclusive bounds 3. Tests 5 for distinct cases plus 2 for precise success and exception assertions. Guard and five-test run 2. Fault evidence 3 for identifying test_eight, observing unexpected ValueError and explaining why the hint cannot express these bounds.

## Lab · 40 points

```python
import csv
import unittest

SAMPLE = ["tag,count", "Z,2", "A,3", "Z,1", "M,?", "K,-1",
          '"Bay, East",0', ",2", "short"]

def quantity(pair):
    return pair[1]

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
            amount = int(row[1])
        except ValueError:
            self.rejected += 1
            return
        if amount < 0:
            self.rejected += 1
            return
        self.totals[tag] = self.totals.get(tag, 0) + amount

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

class AuditTests(unittest.TestCase):
    def test_sample(self):
        before = SAMPLE.copy()
        result = audit(SAMPLE)
        self.assertEqual(result.ranked(), [("Z", 3), ("A", 3), ("Bay, East", 0)])
        self.assertEqual(result.rejected, 4)
        self.assertEqual(SAMPLE, before)

    def test_header_only(self):
        result = audit(["tag,count"])
        self.assertEqual(result.ranked(), [])
        self.assertEqual(result.rejected, 0)

    def test_bad_header(self):
        for lines in [[], ["count,tag"]]:
            with self.assertRaises(ValueError):
                audit(lines)

    def test_independent(self):
        first = audit(["tag,count", "K,1"])
        second = audit(["tag,count", " B ,3", "B,4", "A,1,2"])
        self.assertEqual(first.ranked(), [("K", 1)])
        self.assertEqual(second.ranked(), [("B", 7)])
        self.assertEqual(second.rejected, 1)

    def test_first_valid(self):
        result = audit(["tag,count", "X,bad", "Y,1", "X,1"])
        self.assertEqual(result.ranked(), [("Y", 1), ("X", 1)])
        self.assertEqual(result.rejected, 1)

if __name__ == "__main__":
    unittest.main()
```

State and annotations 3 each. Validation 2 each for field count, clean ID, conversion, range and accumulation. Ranking 2 each for direction, stable ties and preserving the source. CSV parsing and header 3 each. Tests 5 for distinct categories, 2 for precise counts and order, 2 for independence and preservation checks. Evidence 3 for prediction, observed run and explaining that quantity order cannot justify binary search by ID.

## Quiz · 20 points

One point for each answer and one for reasoning.

1. `def visits(names: list[str]) -> dict[str, int]:` maps names to integer counts.
2. The string "33". The hint does not enforce integer input and multiplication repeats text.
3. `[["A"]]` fits the element types but has one field instead of two.
4. "0" rejected, "1" accepted, "5" accepted, "6" rejected. Endpoints are included.
5. `self.assertEqual(parse("5"), 5)`. Even 4 would pass a truth check.
6. `with self.assertRaises(ValueError):` followed by indented `parse("6")`. Returning None raises no exception so the assertion fails.
7. Rename to test_zero and test_one. Verify both names and the count with a verbose run.
8. `['Lake, West', '2']`. A plain split treats the quoted comma as another delimiter.
9. `[("A", 2), ("Z", 2)]` and one rejected. Only valid rows establish tie order.
10. IDs Z, B, A with totals 3, 2, 1. An ascending search for Z discards the left side after comparing B. Scan linearly or sort by ID before binary search.

## Review worksheet · formative evidence

Check the student's reasoning before offering these signals.

- 1–4. String "77" versus integer 14. Test -1, 0, 8 and 9. K reaches 1, M reaches 1, K reaches 2. Return after the loop and close on leaving the context.
- 5–8. A tag set loses frequency and quantity. B totals 6 and A totals 1 across three rows. Probe 8 then 9. Stable order Z, A, F with prefix totals returning 0, 2, 4.
- 9–12. Move the list into the initializer and test two instances. Reject a blank tag before delegation and catch per call. The quoted branch stays one field, Hill's bad count is rejected, and the main guard defers parsing. Expect a list of integers to an integer, plus one zero equality and one negative exception check.

## Recovery

Evaluate hints and validation (1–4), tests (5–7) and cumulative reporting (8–10) separately against 85% with related practical evidence. Rehearse one conversion, one deliberately failing test or one tie trace as needed. Retest independently with a new upper bound, reversed title order and a different malformed row. Retain attempt history.
