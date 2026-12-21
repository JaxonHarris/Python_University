# Pack 32 · Instructor only

## HW-035 · 20 points

Award 5 for routing, 5 for validation, 3 for totals and preservation, 5 for tests and 2 for explaining that multiplication can repeat a string or accept Boolean counts.

```python
import unittest


def slots(record):
    def number(key):
        value = record.get(key)
        if type(value) is not int or value < 0:
            raise ValueError
        return value
    v = number("version")
    if v == 1:
        return number("slots")
    if v == 2 and number("per_row") > 0:
        return number("rows") * number("per_row")
    raise ValueError


class Cases(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(slots(dict(version=1, slots=12, note="x")), 12)
        self.assertEqual(slots(dict(version=2, rows=3, per_row=4)), 12)
        self.assertEqual(slots(dict(version=2, rows=0, per_row=3)), 0)

    def test_bad(self):
        for row in [dict(version=True, slots=1), dict(version=1),
                    dict(version=3, slots=1), dict(version=2, rows=2, per_row=0),
                    dict(version=1, slots=-1), dict(version=2, rows="2", per_row=1)]:
            with self.assertRaises(ValueError):
                slots(row)


unittest.main()
```

## Lab · 40 points

Award 10 for normalization, 10 for pairing and rejection, 6 for ordered differences and preservation, 8 for tests and 6 for results and reasoning. Require full matched evidence and known answers before switching. Keep the existing reader on incomplete comparisons and restore it if verified counts diverge after transition.

```python
from copy import deepcopy
from dataclasses import dataclass
import unittest


@dataclass(frozen=True)
class Snapshot:
    free: int


def normalize(row):
    def count(key):
        n = row.get(key)
        if type(n) is not int or n < 0:
            raise ValueError
        return n
    v = count("version")
    if v == 1:
        return Snapshot(count("free"))
    if v == 2:
        capacity, held = count("capacity"), count("held")
        if held <= capacity:
            return Snapshot(capacity - held)
    raise ValueError


def compare(old, new):
    def index(feed, version):
        result = {}
        for key, row in feed:
            if key in result or row.get("version") != version:
                raise ValueError
            result[key] = normalize(row)
        return result
    a, b = index(old, 1), index(new, 2)
    if not a or a.keys() != b.keys():
        raise ValueError
    return sorted(k for k in a if a[k] != b[k])


class Cases(unittest.TestCase):
    def setUp(self):
        self.a = [("Z", dict(version=1, free=2)), ("B", dict(version=1, free=0))]
        self.b = [("B", dict(version=2, capacity=2, held=2)),
                  ("Z", dict(version=2, capacity=5, held=3, note="x"))]

    def test_compare(self):
        before = deepcopy((self.a, self.b))
        self.assertEqual(normalize(self.b[1][1]), Snapshot(2))
        self.assertEqual(compare(self.a, self.b), [])
        self.assertEqual((self.a, self.b), before)
        self.b[1][1]["held"] = 1
        self.assertEqual(compare(self.a, self.b), ["Z"])
        self.b[0][1]["held"] = 0
        self.assertEqual(compare(self.a, self.b), ["B", "Z"])

    def test_fields(self):
        for row in [{}, dict(version=1, free=True), dict(version=1, free=-1),
                    dict(version=True, free=0), dict(version=3), dict(version=2, held=0),
                    dict(version=2, capacity=1, held=2)]:
            with self.assertRaises(ValueError):
                normalize(row)

    def test_feeds(self):
        a, b = self.a, self.b
        for left, right in [([], []), (a, b[:1]), (a+a, b), (a, b+b), (b, a)]:
            with self.assertRaises(ValueError):
                compare(left, right)


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. Use the explicit validated version. Optional fields can appear in several formats.
2. Reject it. A default could send an incomplete new row through the old parser.
3. Zero and absence both fail a truth test. Check presence and validate the value.
4. Zero. Each held desk consumes one of the eight available places.
5. It violates the model. Clamping would hide corrupt input as a legitimate full branch.
6. No. Freezing limits later assignments and the annotation alone does not validate inputs.
7. No. Generated equality compares field values for this class while identity tests the object itself.
8. No. It pairs by position and checks length, so verify IDs or index by unique ID.
9. Assigning to the same key replaces the previous value. Detect duplicates before inserting.
10. Both converters could share a mistaken assumption. A separately calculated case checks the underlying meaning.

## Recovery

Use Q1–3 and homework for routing, Q4–7 and normalization tests for conversion, and Q8–10 with the decision note for migration. Retry a duplicate in a reordered batch. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
