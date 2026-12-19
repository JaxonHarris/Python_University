"""Pack 45 lab · Meridian monitoring review
Saturday Oct 30, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_45.py with tests, results and a decision note in comments.

Use only fictional counts from two consecutive weeks. A window is a dict
mapping channel to (offers, total). Assume exact integers with
0 <= offers <= total and keys drawn from "web" and "kiosk".
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_45/lab_week_45.py and
#      work only in that copy.
#   2. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_45/check_lab_week_45.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

from fractions import Fraction
import unittest

BEFORE = {"web": (8,80), "kiosk": (8,20)}
AFTER = {"web": (2,20), "kiosk": (32,80)}


# =====================================================================
# PART 1 · THE MONITOR (20–30 min)


def monitor(before, after):
    # TODO YOUR CODE: Return both channels mapped to (label, delta).
    # Missing key or zero total in either week gives ("missing", None).
    # Otherwise delta is the exact Fraction for later rate minus earlier
    # rate, in units of one. Use "sparse" if either total is below 20.
    # With adequate counts, an increase >= 1/10 gives "review", else
    # "stable". Keep the delta even for sparse cases. Preserve inputs.
    raise NotImplementedError


# =====================================================================
# PART 2 · YOUR TESTS (20–35 min)


class MonitorTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_monitor with at least three test
    # methods. Check exact and below thresholds, decreases, 19 versus 20
    # observations, missing and zero totals, preservation and both
    # supplied windows. A rise from 2/20 to 4/20 is "review".
    # Run them with:  python3 lab_week_45.py -v
    def test_monitor(self):
        self.fail("Check labels and exact fractions")


# =====================================================================
# PART 3 · RESULTS AND EXPLANATION (20–25 min)


# TODO ANSWER: run python3 lab_week_45.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# What monitor(BEFORE, AFTER) returned for each channel, with the
# delta written as text the way str() prints it, for example
# ("review", "1/10").
CHANNEL_RESULTS = {"web": ..., "kiosk": ...}

# Pooled referrals for BEFORE, as (offers, total).
POOLED_BEFORE = ...

# Pooled referrals for AFTER, as (offers, total).
POOLED_AFTER = ...

# In 100 words or fewer, explain any difference between pooled and
# channel findings, one limitation of channel-only evidence and a
# concrete check before changing the router. Use counts, no visitor text.
EXPLANATION = """

"""


if __name__ == "__main__":
    unittest.main()
