# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 32 lab · Desk feed migration
Saturday Aug 7, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_32.py with tests, results and a decision note in comments.

Use only synthetic pairs of feeds. Each feed is a list of (id, row) tuples.
Assume nonempty string IDs and dict rows. The ID denotes one observation.
Order may differ. No files or services. Do not mutate inputs.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_32/lab_week_32.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_32/check_lab_week_32.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest
from dataclasses import dataclass
from copy import deepcopy

OLD = [("A", {"version": 1, "free": 2})]
NEW = [("A", {"version": 2, "capacity": 5, "held": 3})]


@dataclass(frozen=True)
class Snapshot:
    free: int


# =====================================================================
# PART 1 · NORMALIZE (15–20 min)


def normalize(row):
    # YOUR CODE: Return a Snapshot. Require exact integer version
    # 1 (free) or 2 (capacity minus held). All counts are exact nonnegative
    # integers. Holds cannot exceed capacity. Ignore unrelated fields.
    # Raise ValueError for missing or invalid data.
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


# =====================================================================
# PART 2 · COMPARE THE FEEDS (15–25 min)


def compare(old, new):
    # YOUR CODE: Require v1 on the left and v2 on the right.
    # Raise ValueError on invalid records, empty feeds, duplicate IDs
    # within a feed or different ID sets. Otherwise return a sorted list
    # of IDs whose normalized counts differ. OLD vs NEW should give [].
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


# =====================================================================
# PART 3 · YOUR TESTS (20–30 min)


class MigrationTests(unittest.TestCase):
    # YOUR CODE: replace test_migration with at least three test
    # methods. Test equivalent reordered feeds, changed counts with the
    # same sign label, invalid counts, wrong versions, missing fields,
    # duplicates, empty and unpaired feeds. Check preservation.
    # Run them with:  python3 lab_week_32.py -v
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


# =====================================================================
# PART 4 · RESULTS AND DECISION NOTE (10–15 min)


# ANSWER: run python3 lab_week_32.py -v and record what you saw.
TESTS_RUN = 3   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# The free count of normalize(row) for the A row in OLD and in NEW.
FREE_COUNTS = {"OLD A": 2, "NEW A": 2}

# In 80 words or fewer, give the director a decision rule, what to do
# on incomplete evidence and a rollback trigger.
DIRECTOR_NOTE = """
Switch to the new feed only when both feeds list the same branches once
each, every record is valid and the normalized free counts all agree. If
any record is invalid or a branch is missing, keep the current reader
and investigate, because incomplete evidence is not a pass. After
switching, keep comparing for a week and restore the old reader as soon
as verified counts disagree for any branch.
"""


if __name__ == "__main__":
    unittest.main()
