"""Pack 44 lab · Meridian classifier comparison
Flexible 60–90 minutes, open-book

Use fictional case IDs only. Truth values are H or L. Predictions are H,
L or DESK. H is positive. These are invented outputs, not measured results.
"""
# HOW TO DO THIS LAB
#   1. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   2. Click Check my lab as often as you like. It runs hidden checks
#      on your functions, runs your own tests and lists each part as
#      done, fix or to do.
#   3. Submit when nothing is left to fix or to do.

import unittest

TRUTH = dict(A="H", B="L", C="H", D="L", E="H", F="L")
BASE = dict(A="H", B="DESK", C="DESK", D="L", E="DESK", F="DESK")
TRIAL = dict(A="H", B="H", C="H", D="L", E="DESK", F="L")


# =====================================================================
# PART 1 · THE EVALUATION (25–35 min)


def evaluate(truth, predicted, fp_cost):
    # TODO YOUR CODE: Reject unequal ID sets or invalid labels with
    # ValueError. Assume fp_cost is a nonnegative integer. Match by ID.
    # Return (tp, fp, fn, tn, offers, coverage, cost). Count the four
    # cells only on automatic choices. Coverage is automatic / total,
    # None on empty input. Each FP costs fp_cost, each FN costs 3, each
    # desk offer costs 1. Example for one L predicted H and fp_cost 2
    # gives (0, 1, 0, 0, 0, 1.0, 2). Preserve inputs.
    raise NotImplementedError


# =====================================================================
# PART 2 · YOUR TESTS (20–35 min)


class ComparisonTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_comparison with at least three test
    # methods. Include all four cells, reordered keys, missing and
    # unexpected IDs, invalid labels, empty input, all referrals, the
    # supplied fixtures, and preservation. Reconcile cells plus offers.
    # Click Run tests to run them.
    def test_comparison(self):
        self.fail("Write independently calculated expectations")


# =====================================================================
# PART 3 · RESULTS AND ADVICE (15–20 min)


# TODO ANSWER: click Run tests and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# evaluate(TRUTH, policy, cost) for both policies at FP costs 2 and 6,
# as (tp, fp, fn, tn, offers, coverage, cost). Coverage may be rounded
# to two decimals.
RESULTS = {
    "BASE at 2": ...,
    "BASE at 6": ...,
    "TRIAL at 2": ...,
    "TRIAL at 6": ...,
}

# In 100 words or fewer, advise the director. Discuss coverage, ranking
# under each cost, the meaning of an offer and one limitation of the
# synthetic cases.
DIRECTOR_ADVICE = """

"""


if __name__ == "__main__":
    unittest.main()
