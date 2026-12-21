# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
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
    # YOUR CODE: Require a nonempty list of exact nonnegative
    # integers. Raise ValueError for empty or invalid observations.
    # Return (count, mean, nearest-rank p95, maximum, count above 100).
    # Example [100, 101] gives (2, 100.5, 101, 101, 1). Preserve order.
    if not times or any(type(t) is not int or t < 0 for t in times):
        raise ValueError
    n = len(times)
    rank = ceil(95 * n / 100)
    return n, mean(times), sorted(times)[rank - 1], max(times), sum(t > 100 for t in times)


# =====================================================================
# PART 2 · THE REPORT (10–15 min)


def report(groups):
    # YOUR CODE: Assume exactly hit and miss keys with list values.
    # Return a dict with hit, miss and all mapped to summary tuples.
    # Pool raw observations for all. Leave the input unchanged.
    return {"hit": summary(groups["hit"]), "miss": summary(groups["miss"]),
            "all": summary(groups["hit"] + groups["miss"])}


# =====================================================================
# PART 3 · YOUR TESTS (20–30 min)


class ReviewTests(unittest.TestCase):
    # YOUR CODE: replace test_reports with at least three test
    # methods. Check sizes 19 and 20 with one slow outlier, ties,
    # invalid inputs, threshold equality, unequal group sizes,
    # preservation and both supplied replays.
    # Run them with:  python3 lab_week_33.py -v
    def test_rank(self):
        self.assertEqual(summary([500]+[10]*18)[2], 500)
        self.assertEqual(summary([500]+[10]*19)[2], 10)
        values = [101, 100, 100]
        self.assertEqual(summary(values), (3, 301/3, 101, 101, 1))
        self.assertEqual(values, [101, 100, 100])

    def test_invalid(self):
        for times in [[], [True], [-1], [1.5]]:
            with self.assertRaises(ValueError):
                summary(times)

    def test_replays(self):
        base = {"hit":[10]*38, "miss":[80,80]}
        trial = {"hit":[8]*38, "miss":[80,120]}
        self.assertEqual(report(base), {"all":(40,13.5,10,80,0),
            "hit":(38,10,10,10,0), "miss":(2,80,80,80,0)})
        self.assertEqual(report(trial), {"all":(40,12.6,8,120,1),
            "hit":(38,8,8,8,0), "miss":(2,100,120,120,1)})
        self.assertEqual(trial, {"hit":[8]*38, "miss":[80,120]})


# =====================================================================
# PART 4 · REPORTS AND ADVICE (15–25 min)


# ANSWER: run python3 lab_week_33.py -v and record what you saw.
TESTS_RUN = 3   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# What report(BASE) returned.
BASE_REPORT = {
    "hit": (38, 10, 10, 10, 0),
    "miss": (2, 80, 80, 80, 0),
    "all": (40, 13.5, 10, 80, 0),
}

# What report(TRIAL) returned.
TRIAL_REPORT = {
    "hit": (38, 8, 8, 8, 0),
    "miss": (2, 100, 120, 120, 1),
    "all": (40, 12.6, 8, 120, 1),
}

# In 100 words or fewer, advise the director. A pilot requires overall
# p95 at most 15 ms and no observed wait above 100 ms. Explain the role
# of each criterion and one limitation of this sample.
DIRECTOR_ADVICE = """
Hold the pilot. The trial improves typical waits: overall p95 falls from
10 to 8 ms, well inside the 15 ms limit. But one miss waited 120 ms,
which breaks the rule that no observed wait may exceed 100 ms. The p95
criterion protects the typical visitor, while the ceiling protects every
visitor from a very slow lookup that a percentile can hide. Each replay
has only two misses, so this sample says little about miss behavior.
"""


if __name__ == "__main__":
    unittest.main()
