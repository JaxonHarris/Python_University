"""Catalog request audit · Sat Mar 13, 2027 before quiz
Open-book, flexible 60–90 minutes. Submit lab_week_12.py as Pack 12 lab
with test evidence in comments. Work only with these synthetic records.
"""
import csv
import unittest

SAMPLE = [
    "tag,count", "Z,2", "A,3", "Z,1", "M,?", "K,-1",
    '"Bay, East",0', ",2", "short",
]


class Catalog:
    def __init__(self):
        # TODO (5–10 min) Create a fresh totals dictionary and rejected
        # counter per catalog. Annotate totals with key and value types.
        pass

    def add(self, row: list[str]) -> None:
        # TODO (15–20 min) Accept exactly two fields. Strip outer spaces
        # from the ID and reject a blank ID. Use int for count and reject
        # negatives or conversion errors. Increment rejected once per bad
        # row with no other change. Sum valid quantities by cleaned ID.
        # Preserve first valid appearance. Include zero. Never edit row.
        pass

    def ranked(self):
        # TODO (10 min) Annotate the return type. Return a new list of
        # (ID, total) pairs sorted by descending total. Ties keep first
        # valid appearance. Use a named key function. Leave totals intact.
        pass


def audit(lines: list[str]) -> Catalog:
    # TODO (10–15 min) Parse these in-memory CSV lines with csv.reader.
    # Require exactly ["tag", "count"] as header. Missing or different
    # header raises ValueError. Header alone is valid. Return a populated
    # Catalog. Assume valid CSV quoting. Do not mutate the input list.
    pass


class AuditTests(unittest.TestCase):
    # TODO (20–35 min) Write at least five test methods covering the
    # full sample, header alone, bad or missing header, two independent
    # reports and a tie where the first raw occurrence is invalid.
    # Example: X,bad then Y,1 then X,1 should rank Y first.
    # Verify exact order, quoted name, rejection counts and input
    # preservation. Add a guarded unittest.main(). Run with -v.
    pass


# In comments include your predicted and observed sample ranking,
# number of tests run, and why a search by ID cannot assume ID order.
# Credit /40: state and hints 6, row validation and totals 10,
# stable ranking 6, CSV and header 6, tests 9, evidence and reasoning 3.
