# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Catalog request audit · Sat Mar 13, 2027 before quiz
Open-book, flexible 60–90 minutes. Submit lab_week_12.py as Pack 12 lab
with test evidence in the answer spaces. Work only with these synthetic records.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_12/lab_week_12.py and
#      work only in that copy.
#   2. Do Parts 1 to 5 in order. Every place you type is marked TODO.
#      Answers go in the ANSWER spaces, which are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_12/check_lab_week_12.py
#      It runs your copy and your tests and lists each part as done,
#      fix or to do.
#   4. Submit when nothing is left to fix or to do.

import csv
import unittest

SAMPLE = [
    "tag,count", "Z,2", "A,3", "Z,1", "M,?", "K,-1",
    '"Bay, East",0', ",2", "short",
]


def quantity(pair):
    return pair[1]


# =====================================================================
# PARTS 1 TO 3 · THE CATALOG (30–45 min)


class Catalog:
    def __init__(self):
        # YOUR CODE, Part 1 (5–10 min): create a fresh totals
        # dictionary and rejected counter per catalog. Annotate totals
        # with key and value types.
        self.totals: dict[str, int] = {}
        self.rejected = 0

    def add(self, row: list[str]) -> None:
        # YOUR CODE, Part 2 (15–20 min): accept exactly two fields.
        # Strip outer spaces from the ID and reject a blank ID. Use int for
        # count and reject negatives or conversion errors. Increment
        # rejected once per bad row with no other change. Sum valid
        # quantities by cleaned ID. Preserve first valid appearance.
        # Include zero. Never edit row.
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
        # YOUR CODE, Part 3 (10 min): annotate the return type. Return
        # a new list of (ID, total) pairs sorted by descending total. Ties
        # keep first valid appearance. Use a named key function. Leave
        # totals intact.
        return sorted(self.totals.items(), key=quantity, reverse=True)


# =====================================================================
# PART 4 · READ THE CSV LINES (10–15 min)


def audit(lines: list[str]) -> Catalog:
    # YOUR CODE: parse these in-memory CSV lines with csv.reader.
    # Require exactly ["tag", "count"] as header. Missing or different
    # header raises ValueError. Header alone is valid. Return a populated
    # Catalog. Assume valid CSV quoting. Do not mutate the input list.
    reader = csv.reader(lines)
    if next(reader, None) != ["tag", "count"]:
        raise ValueError("wrong header")
    result = Catalog()
    for row in reader:
        result.add(row)
    return result


# =====================================================================
# PART 5 · YOUR TESTS AND EVIDENCE (20–35 min)


class AuditTests(unittest.TestCase):
    # YOUR CODE: write at least five test methods covering the full
    # sample, header alone, bad or missing header, two independent
    # reports and a tie where the first raw occurrence is invalid.
    # Example: X,bad then Y,1 then X,1 should rank Y first.
    # Verify exact order, quoted name, rejection counts and input
    # preservation. Run them with:  python3 lab_week_12.py -v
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


# YOUR CODE: add a guarded unittest.main() below this line.
if __name__ == "__main__":
    unittest.main()


# ANSWER: predict the sample ranking BEFORE running, then record
# what audit(SAMPLE).ranked() returned, as lists of (ID, total) pairs.
PREDICTED_RANKING = [("Z", 3), ("A", 3), ("Bay, East", 0)]
OBSERVED_RANKING = [("Z", 3), ("A", 3), ("Bay, East", 0)]
SAMPLE_REJECTED = 4     # audit(SAMPLE).rejected
TESTS_RUN = 5           # the number in "Ran N tests" when you run with -v

# Why can't a search by ID assume the ranking is in ID order? 1 to 3 sentences.
WHY_NOT_ID_ORDER = """
The ranking is ordered by total, so Z comes before A even though A is
earlier alphabetically. Binary search by ID needs the list sorted by ID,
so it would skip past IDs that are actually present.
"""


# Credit /40: state and hints 6, row validation and totals 10,
# stable ranking 6, CSV and header 6, tests 9, evidence and reasoning 3.
