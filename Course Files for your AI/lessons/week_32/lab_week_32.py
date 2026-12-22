"""Pack 32 lab · Desk feed migration
Flexible 60–90 minutes, open-book

Use only synthetic pairs of feeds. Each feed is a list of (id, row) tuples.
Assume nonempty string IDs and dict rows. The ID denotes one observation.
Order may differ. No files or services. Do not mutate inputs.
"""
# HOW TO DO THIS LAB
#   1. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   2. Click Check my lab as often as you like. It runs hidden checks
#      on your functions, runs your own tests and lists each part as
#      done, fix or to do.
#   3. Submit when nothing is left to fix or to do.

import unittest
from dataclasses import dataclass

OLD = [("A", {"version": 1, "free": 2})]
NEW = [("A", {"version": 2, "capacity": 5, "held": 3})]


@dataclass(frozen=True)
class Snapshot:
    free: int


# =====================================================================
# PART 1 · NORMALIZE (15–20 min)


def normalize(row):
    # TODO YOUR CODE: Return a Snapshot. Require exact integer version
    # 1 (free) or 2 (capacity minus held). All counts are exact nonnegative
    # integers. Holds cannot exceed capacity. Ignore unrelated fields.
    # Raise ValueError for missing or invalid data.
    raise NotImplementedError


# =====================================================================
# PART 2 · COMPARE THE FEEDS (15–25 min)


def compare(old, new):
    # TODO YOUR CODE: Require v1 on the left and v2 on the right.
    # Raise ValueError on invalid records, empty feeds, duplicate IDs
    # within a feed or different ID sets. Otherwise return a sorted list
    # of IDs whose normalized counts differ. OLD vs NEW should give [].
    raise NotImplementedError


# =====================================================================
# PART 3 · YOUR TESTS (20–30 min)


class MigrationTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_migration with at least three test
    # methods. Test equivalent reordered feeds, changed counts with the
    # same sign label, invalid counts, wrong versions, missing fields,
    # duplicates, empty and unpaired feeds. Check preservation.
    # Click Run tests to run them.
    def test_migration(self):
        self.fail("Add tests and an independent expected count")


# =====================================================================
# PART 4 · RESULTS AND DECISION NOTE (10–15 min)


# TODO ANSWER: click Run tests and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# The free count of normalize(row) for the A row in OLD and in NEW.
FREE_COUNTS = {"OLD A": ..., "NEW A": ...}

# In 80 words or fewer, give the director a decision rule, what to do
# on incomplete evidence and a rollback trigger.
DIRECTOR_NOTE = """

"""


if __name__ == "__main__":
    unittest.main()
