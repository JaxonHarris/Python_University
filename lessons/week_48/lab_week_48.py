"""Pack 48 lab · Meridian trial briefing
Saturday Nov 20, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_48.py with tests, results and a decision note in comments.

All figures are synthetic. Compare a four-week baseline and a trial
using identical weekly volumes. Option tuples contain one-time setup,
weekly monitoring units and units per request. Assume nonnegative integers.
Keep resource units separate from staff minutes.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_48/lab_week_48.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_48/check_lab_week_48.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest

VOLUMES = [80, 120, 90, 110]
BASE = (0, 20, 4)
TRIAL = (250, 30, 3)
# Candidate staffing scenarios for the busiest week. Each tuple contains
# available minutes, fixed minutes, accepted cases and minutes per case.
SCENARIOS = [(240, 40, 30, 5), (240, 40, 45, 5)]


# =====================================================================
# PART 1 · THE COST TOTAL (10–15 min)


def total(volumes, option):
    # TODO YOUR CODE: Return cumulative cost units. Reject an empty
    # period with ValueError. A zero-request week still incurs monitoring.
    raise NotImplementedError


# =====================================================================
# PART 2 · THE ADVICE (15–20 min)


def advise(control, scenarios):
    # TODO YOUR CODE: Assume control is "fail", "missing" or "pass".
    # Return (status, list_of_signed_weekly_headrooms) in input order.
    # Failed control always gives "stop". Otherwise missing evidence,
    # no scenarios or any negative margin gives "hold". Else "review".
    # Zero fits under this policy. Return all margins even on stop.
    # Preserve inputs. No status constitutes automatic approval.
    raise NotImplementedError


# =====================================================================
# PART 3 · YOUR TESTS (20–35 min)


class TrialTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_trial with at least three test
    # methods. Check both options, unequal volumes, empty and zero-
    # volume periods, each status, mixed margins, exact fit, empty
    # scenarios, precedence and preservation.
    # Run them with:  python3 lab_week_48.py -v
    def test_trial(self):
        self.fail("Calculate independent totals before testing")


# =====================================================================
# PART 4 · RESULTS AND BRIEFING (15–20 min)


# TODO ANSWER: run python3 lab_week_48.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# What total(VOLUMES, BASE) returned.
BASE_TOTAL = ...

# What total(VOLUMES, TRIAL) returned.
TRIAL_TOTAL = ...

# What advise("pass", SCENARIOS) returned.
ADVICE_RESULT = ...

# Assume controls pass. In 100 words or fewer, brief the director using
# both totals, the staffing sensitivity, a reversible option, a stop
# trigger and a follow-up owner. Say what the costs omit.
DIRECTOR_BRIEF = """

"""


if __name__ == "__main__":
    unittest.main()
