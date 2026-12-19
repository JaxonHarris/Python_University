"""HW-025 · Shared renderer choices · 30 minutes, open-book
Due Tue Mar 23, 2027 by 11:59 p.m. CT.
Submit submissions/hw_025/hw_025.py with tests and reasoning in comments.
Work only with the fictional tuples. No package tools or installs.

A version is a pair of nonnegative integers. Each component requirement
is (inclusive lower pair, exclusive upper pair). A build is a pair
(version, target string). The team permits prebuilt files only.
"""
import unittest

BUILDS = [((1, 10), "east"), ((1, 9), "east"), ((1, 11), "west"),
          ((1, 10), "east"), ((1, 12), "east")]
REPORT = ((1, 9), (2, 0))
DESK = ((1, 10), (1, 12))


def choices(builds, first, second, target):
    # TODO (12 min) Return a sorted list of unique version pairs for
    # the requested target satisfying both requirements. Preserve inputs.
    # Example: choices(BUILDS, REPORT, DESK, "west") gives [(1, 11)].
    raise NotImplementedError


class ChoiceTests(unittest.TestCase):
    # TODO (12 min) Cover both endpoints, duplicates, numeric ordering,
    # missing target, disjoint ranges and unchanged input.
    def test_pending(self):
        self.fail("Write your own cases")


# TODO (6 min) Compare an empty result from a missing build with one
# caused by disjoint requirements. Give one next step for each.

if __name__ == "__main__":
    unittest.main()
