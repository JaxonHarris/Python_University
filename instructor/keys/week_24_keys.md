# Pack 24 · Instructor only

## HW-027 · 20 points

Award 7 for inclusive comparison, first match, no match and preservation, 7 for independent boundary tests including a counterexample to the supplied function, 4 for tracing the decision and 2 for a safe diagnostic.

```python
import unittest


def original(sizes, limit):
    for i, value in enumerate(sizes):
        if value > limit:
            return i
    return None


def first_crossing(sizes, limit):
    for i, value in enumerate(sizes):
        if value >= limit:
            return i
    return None


class CrossingTests(unittest.TestCase):
    def test_equal(self):
        self.assertIsNone(original([4], 4))
        self.assertEqual(first_crossing([4], 4), 0)

    def test_first(self):
        self.assertEqual(first_crossing([1, 4, 6, 4], 4), 1)
        self.assertEqual(first_crossing([0, 0], 0), 0)

    def test_above(self):
        self.assertEqual(first_crossing([1, 5], 4), 1)

    def test_absent(self):
        self.assertIsNone(first_crossing([], 1))
        self.assertIsNone(first_crossing([0, 1], 2))

    def test_preserve(self):
        sizes = [3, 2]
        first_crossing(sizes, 2)
        self.assertEqual(sizes, [3, 2])


if __name__ == "__main__":
    unittest.main()
```

Pause at the comparison when value == limit. For [4] and limit 4, i is 0 and both values are 4. Next skips the return inside the loop. The original reaches None. A strictly larger input satisfies both comparisons and conceals the defect. Retain a synthetic case identifier or rule name rather than real queue data.

## Lab · 40 points

Award 6 for tracing the lost update, 10 for correct one-pass aggregation and ordered lookups, 8 for regression tests and preservation, 8 for profile reasoning and 8 for an evidence-based memory experiment and recommendation.

```python
import unittest


def original(rows, requests):
    output = []
    for code in requests:
        total = 0
        for branch, count in rows:
            if code == branch:
                total = count
        output.append(total)
    return output


def summarize(rows, requests):
    totals = {}
    for code, count in rows:
        totals[code] = totals.get(code, 0) + count
    return [totals.get(code, 0) for code in requests]


class SummaryTests(unittest.TestCase):
    def test_repeat(self):
        rows = [("W", 1), ("W", 2)]
        self.assertEqual(original(rows, ["W"]), [2])
        self.assertEqual(summarize(rows, ["W"]), [3])

    def test_order(self):
        rows = [("W", 2), ("E", 7), ("W", 3)]
        requests = ["W", "N", "W", "E"]
        before = rows.copy(), requests.copy()
        self.assertEqual(summarize(rows, requests), [5, 0, 5, 7])
        self.assertEqual((rows, requests), before)

    def test_zero(self):
        self.assertEqual(summarize([("A", 4), ("A", 0)], ["A"]), [4])

    def test_empty(self):
        self.assertEqual(summarize([], ["N"]), [0])
        self.assertEqual(summarize([("B", 1)], []), [])
        self.assertEqual(summarize([], []), [])

    def test_once(self):
        class Tracked(list):
            passes = 0
            def __iter__(self):
                self.passes += 1
                return super().__iter__()
        rows = Tracked([("W", 2), ("W", 1)])
        self.assertEqual(summarize(rows, ["W", "E", "W"]), [3, 0, 3])
        self.assertEqual(rows.passes, 1)


if __name__ == "__main__":
    unittest.main()
```

Break on the assignment when code == branch and total > 0 for the positive fixture. At the second W row the old total is 1 and the incoming count is 2. The assignment leaves 2 where accumulation requires 3. A two-row sum from the written contract supplies an independent oracle. Two deliveries to the same requested branch are the smallest way to expose this overwrite.

The whole report takes 102 ms in the invented profile. The 96 ms in scan already includes 12 ms in format. The disjoint internal times sum to 6 + 84 + 12. Target the 84 ms of scan work first. Repeated scans visit 192,000 rows. Building the index visits 800 rows, then answers 240 lookups. This does not imply a particular timing ratio. Compare identical results across several branch distributions and repeat timed runs with matched inputs. Count an equivalent single traversal even if implemented differently from the illustrative iteration check.

The index levels off at 24 KiB. Saved reports grow by 8 KiB per batch here, possibly from deliberate retention. Repeat with fixed keys and bounded report history. Compare snapshots at matching points before and after releasing references. Inspect allocation sites and owners separately. Recommend the index only if correct results, measured time and additional storage meet the agreed targets.

## Quiz · 20 points

One point per conclusion and one per supporting reason.

1. Two equal maxima such as [3, 3] should give index 0. A single item cannot expose a tie.
2. Step can enter the helper. Next normally stays in the caller until the next line or return.
3. Set a conditional break at the line with count == 0. A temporary stop deletes itself on its first hit. A disabled stop persists but will not trigger until enabled.
4. The failure surfaced in convert. If parse violated a documented precondition before passing the data, repair that boundary.
5. Use up for the older frame and down for the newer one. These alter the inspection context.
6. Handling the error prevents the normal unhandled-exception report. A sanitized exception type and selected function names can provide context.
7. 75 ms includes the child. Adding 60 again would double count it.
8. Match inputs, runtime and setup. Repeat with representative sizes after validating edge cases and identical results.
9. No. The line could support intentional retention. Repeat equivalent batches after cleanup and inspect references.
10. One pass can replace repeated scans. An index retains keys and totals, which consume additional memory.

## Recovery

Map HW and Q1–3 to debugger control, Q4–6 and the L071 ticket to failure tracing, and lab evidence with Q7–10 to profiling. Below 85% on a skill, revisit the relevant lesson and use a new tie, a different caller contract or a changed profile for an equivalent retest. Follow course policy for attempt history.
