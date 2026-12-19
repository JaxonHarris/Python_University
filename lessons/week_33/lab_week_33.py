"""Pack 33 lab · Reader latency review
Saturday Aug 7, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_33.py with tests, results and a decision note in comments.

All observations are synthetic successful waits in whole milliseconds.
The lists represent a matched replay with the same hit and miss counts.
Use the provided data in memory. No live benchmarks or network access.
"""
import unittest
from math import ceil
from statistics import mean

BASE = {"hit": [10] * 38, "miss": [80, 80]}
TRIAL = {"hit": [8] * 38, "miss": [80, 120]}


def summary(times):
    # TODO (15–20 min) Require a nonempty list of exact nonnegative
    # integers. Raise ValueError for empty or invalid observations.
    # Return (count, mean, nearest-rank p95, maximum, count above 100).
    # Example [100, 101] gives (2, 100.5, 101, 101, 1). Preserve order.
    raise NotImplementedError


def report(groups):
    # TODO (10–15 min) Assume exactly hit and miss keys with list values.
    # Return a dict with hit, miss and all mapped to summary tuples.
    # Pool raw observations for all. Leave the input unchanged.
    raise NotImplementedError


class ReviewTests(unittest.TestCase):
    # TODO (20–30 min) Check sizes 19 and 20 with one slow outlier,
    # ties, invalid inputs, threshold equality, unequal group sizes,
    # preservation and both supplied replays.
    def test_reports(self):
        self.fail("Write independent expectations")


# TODO (15–25 min) Record both reports and your test results. In 100
# words or fewer advise the director. A pilot requires overall p95 at
# most 15 ms and no observed wait above 100 ms. Explain the role of each
# criterion and one limitation of this sample.
if __name__ == "__main__":
    unittest.main()
