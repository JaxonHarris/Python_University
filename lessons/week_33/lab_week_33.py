"""Pack 33 lab · Reader latency review
Saturday Aug 14, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_33.py with tests, results and a decision note in comments.

All observations are synthetic successful waits in whole milliseconds.
The lists represent a matched replay with the same hit and miss counts.
Use the provided data in memory. No live benchmarks or network access.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_33/lab_week_33.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_33/check_lab_week_33.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest
from math import ceil
from statistics import mean

BASE = {"hit": [10] * 38, "miss": [80, 80]}
TRIAL = {"hit": [8] * 38, "miss": [80, 120]}


# =====================================================================
# PART 1 · THE SUMMARY (15–20 min)


def summary(times):
    # TODO YOUR CODE: Require a nonempty list of exact nonnegative
    # integers. Raise ValueError for empty or invalid observations.
    # Return (count, mean, nearest-rank p95, maximum, count above 100).
    # Example [100, 101] gives (2, 100.5, 101, 101, 1). Preserve order.
    raise NotImplementedError


# =====================================================================
# PART 2 · THE REPORT (10–15 min)


def report(groups):
    # TODO YOUR CODE: Assume exactly hit and miss keys with list values.
    # Return a dict with hit, miss and all mapped to summary tuples.
    # Pool raw observations for all. Leave the input unchanged.
    raise NotImplementedError


# =====================================================================
# PART 3 · YOUR TESTS (20–30 min)


class ReviewTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_reports with at least three test
    # methods. Check sizes 19 and 20 with one slow outlier, ties,
    # invalid inputs, threshold equality, unequal group sizes,
    # preservation and both supplied replays.
    # Run them with:  python3 lab_week_33.py -v
    def test_reports(self):
        self.fail("Write independent expectations")


# =====================================================================
# PART 4 · REPORTS AND ADVICE (15–25 min)


# TODO ANSWER: run python3 lab_week_33.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# What report(BASE) returned.
BASE_REPORT = ...

# What report(TRIAL) returned.
TRIAL_REPORT = ...

# In 100 words or fewer, advise the director. A pilot requires overall
# p95 at most 15 ms and no observed wait above 100 ms. Explain the role
# of each criterion and one limitation of this sample.
DIRECTOR_ADVICE = """

"""


if __name__ == "__main__":
    unittest.main()
