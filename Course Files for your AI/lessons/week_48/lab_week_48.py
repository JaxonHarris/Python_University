"""Pack 48 lab · Meridian trial briefing
Flexible 60–90 minutes, open-book

All figures are synthetic. Compare a four-week baseline and a trial
using identical weekly volumes. Option tuples contain one-time setup,
weekly monitoring units and units per request. Assume nonnegative integers.
Keep resource units separate from staff minutes.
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
    # Click Run tests to run them.
    def test_trial(self):
        self.fail("Calculate independent totals before testing")


# =====================================================================
# PART 4 · RESULTS AND BRIEFING (15–20 min)


# TODO ANSWER: click Run tests and record what you saw.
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
