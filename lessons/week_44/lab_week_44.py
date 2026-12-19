"""Pack 44 lab · Meridian classifier comparison
Saturday Oct 23, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_44.py with tests, results and a decision note in comments.

Use fictional case IDs only. Truth values are H or L. Predictions are H,
L or DESK. H is positive. These are invented outputs, not measured results.
"""
import unittest

TRUTH = dict(A="H", B="L", C="H", D="L", E="H", F="L")
BASE = dict(A="H", B="DESK", C="DESK", D="L", E="DESK", F="DESK")
TRIAL = dict(A="H", B="H", C="H", D="L", E="DESK", F="L")


def evaluate(truth, predicted, fp_cost):
    # TODO (25–35 min) Reject unequal ID sets or invalid labels with
    # ValueError. Assume fp_cost is a nonnegative integer. Match by ID.
    # Return (tp, fp, fn, tn, offers, coverage, cost). Count the four
    # cells only on automatic choices. Coverage is automatic / total,
    # None on empty input. Each FP costs fp_cost, each FN costs 3, each
    # desk offer costs 1. Example for one L predicted H and fp_cost 2
    # gives (0, 1, 0, 0, 0, 1.0, 2). Preserve inputs.
    raise NotImplementedError


class ComparisonTests(unittest.TestCase):
    # TODO (20–35 min) Include all four cells, reordered keys, missing
    # and unexpected IDs, invalid labels, empty input, all referrals,
    # the supplied fixtures, and preservation. Reconcile cells plus offers.
    def test_comparison(self):
        self.fail("Write independently calculated expectations")


# TODO (15–20 min) Record both policies at FP costs 2 and 6. In 100
# words advise the director. Discuss coverage, ranking under each cost,
# the meaning of an offer and one limitation of the synthetic cases.
if __name__ == "__main__":
    unittest.main()
