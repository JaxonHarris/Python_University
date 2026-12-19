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


# =====================================================================
# PARTS 1 TO 3 · THE CATALOG (30–45 min)


class Catalog:
    def __init__(self):
        # TODO YOUR CODE, Part 1 (5–10 min): create a fresh totals
        # dictionary and rejected counter per catalog. Annotate totals
        # with key and value types.
        pass

    def add(self, row: list[str]) -> None:
        # TODO YOUR CODE, Part 2 (15–20 min): accept exactly two fields.
        # Strip outer spaces from the ID and reject a blank ID. Use int for
        # count and reject negatives or conversion errors. Increment
        # rejected once per bad row with no other change. Sum valid
        # quantities by cleaned ID. Preserve first valid appearance.
        # Include zero. Never edit row.
        pass

    def ranked(self):
        # TODO YOUR CODE, Part 3 (10 min): annotate the return type. Return
        # a new list of (ID, total) pairs sorted by descending total. Ties
        # keep first valid appearance. Use a named key function. Leave
        # totals intact.
        pass


# =====================================================================
# PART 4 · READ THE CSV LINES (10–15 min)


def audit(lines: list[str]) -> Catalog:
    # TODO YOUR CODE: parse these in-memory CSV lines with csv.reader.
    # Require exactly ["tag", "count"] as header. Missing or different
    # header raises ValueError. Header alone is valid. Return a populated
    # Catalog. Assume valid CSV quoting. Do not mutate the input list.
    pass


# =====================================================================
# PART 5 · YOUR TESTS AND EVIDENCE (20–35 min)


class AuditTests(unittest.TestCase):
    # TODO YOUR CODE: write at least five test methods covering the full
    # sample, header alone, bad or missing header, two independent
    # reports and a tie where the first raw occurrence is invalid.
    # Example: X,bad then Y,1 then X,1 should rank Y first.
    # Verify exact order, quoted name, rejection counts and input
    # preservation. Run them with:  python3 lab_week_12.py -v
    pass


# TODO YOUR CODE: add a guarded unittest.main() below this line.


# TODO ANSWER: predict the sample ranking BEFORE running, then record
# what audit(SAMPLE).ranked() returned, as lists of (ID, total) pairs.
PREDICTED_RANKING = []
OBSERVED_RANKING = []
SAMPLE_REJECTED = ...   # audit(SAMPLE).rejected
TESTS_RUN = ...         # the number in "Ran N tests" when you run with -v

# Why can't a search by ID assume the ranking is in ID order? 1 to 3 sentences.
WHY_NOT_ID_ORDER = """

"""


# Credit /40: state and hints 6, row validation and totals 10,
# stable ranking 6, CSV and header 6, tests 9, evidence and reasoning 3.
