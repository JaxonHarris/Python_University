# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 44 lab · Meridian classifier comparison
Saturday Oct 30, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_44.py with tests, results and a decision note in comments.

Use fictional case IDs only. Truth values are H or L. Predictions are H,
L or DESK. H is positive. These are invented outputs, not measured results.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_44/lab_week_44.py and
#      work only in that copy.
#   2. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_44/check_lab_week_44.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest
from collections import Counter

TRUTH = dict(A="H", B="L", C="H", D="L", E="H", F="L")
BASE = dict(A="H", B="DESK", C="DESK", D="L", E="DESK", F="DESK")
TRIAL = dict(A="H", B="H", C="H", D="L", E="DESK", F="L")


# =====================================================================
# PART 1 · THE EVALUATION (25–35 min)


def evaluate(truth, predicted, fp_cost):
    # YOUR CODE: Reject unequal ID sets or invalid labels with
    # ValueError. Assume fp_cost is a nonnegative integer. Match by ID.
    # Return (tp, fp, fn, tn, offers, coverage, cost). Count the four
    # cells only on automatic choices. Coverage is automatic / total,
    # None on empty input. Each FP costs fp_cost, each FN costs 3, each
    # desk offer costs 1. Example for one L predicted H and fp_cost 2
    # gives (0, 1, 0, 0, 0, 1.0, 2). Preserve inputs.
    if truth.keys() != predicted.keys():
        raise ValueError
    cells = Counter()
    offers = 0
    for key, actual in truth.items():
        result = predicted[key]
        if actual not in ("H","L") or result not in ("H","L","DESK"):
            raise ValueError
        if result == "DESK":
            offers += 1
        else:
            cells[actual, result] += 1
    tp, fp = cells["H","H"], cells["L","H"]
    fn, tn = cells["H","L"], cells["L","L"]
    coverage = (len(truth) - offers) / len(truth) if truth else None
    return tp, fp, fn, tn, offers, coverage, fp * fp_cost + fn * 3 + offers


# =====================================================================
# PART 2 · YOUR TESTS (20–35 min)


class ComparisonTests(unittest.TestCase):
    # YOUR CODE: replace test_comparison with at least three test
    # methods. Include all four cells, reordered keys, missing and
    # unexpected IDs, invalid labels, empty input, all referrals, the
    # supplied fixtures, and preservation. Reconcile cells plus offers.
    # Run them with:  python3 lab_week_44.py -v
    def test_fixtures(self):
        t = dict(A="H", B="L", C="H", D="L", E="H", F="L")
        a = dict(A="H", B="DESK", C="DESK", D="L", E="DESK", F="DESK")
        b = dict(F="L", E="DESK", D="L", C="H", B="H", A="H")
        before = t.copy(), a.copy(), b.copy()
        for cost in [2,6]:
            self.assertEqual(evaluate(t,a,cost), (1,0,0,1,4,2/6,4))
            out = evaluate(t,b,cost)
            self.assertEqual(out, (2,1,0,2,1,5/6,cost+1))
            self.assertEqual(sum(out[:5]), len(t))
        self.assertEqual((t,a,b), before)

    def test_edges(self):
        self.assertEqual(evaluate({}, {}, 2), (0,0,0,0,0,None,0))
        self.assertEqual(evaluate({"a":"H"},{"a":"L"},2), (0,0,1,0,0,1,3))
        self.assertEqual(evaluate({"a":"H"},{"a":"DESK"},2), (0,0,0,0,1,0,1))

    def test_invalid(self):
        a = {"a":"H"}
        for left, right in [(a,{}), ({},a), (a,{"b":"L"}), (a,{"a":"?"}), ({"a":"DESK"},a)]:
            with self.assertRaises(ValueError):
                evaluate(left,right,2)


# =====================================================================
# PART 3 · RESULTS AND ADVICE (15–20 min)


# ANSWER: run python3 lab_week_44.py -v and record what you saw.
TESTS_RUN = 3   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# evaluate(TRUTH, policy, cost) for both policies at FP costs 2 and 6,
# as (tp, fp, fn, tn, offers, coverage, cost). Coverage may be rounded
# to two decimals.
RESULTS = {
    "BASE at 2": (1, 0, 0, 1, 4, 0.33, 4),
    "BASE at 6": (1, 0, 0, 1, 4, 0.33, 4),
    "TRIAL at 2": (2, 1, 0, 2, 1, 0.83, 3),
    "TRIAL at 6": (2, 1, 0, 2, 1, 0.83, 7),
}

# In 100 words or fewer, advise the director. Discuss coverage, ranking
# under each cost, the meaning of an offer and one limitation of the
# synthetic cases.
DIRECTOR_ADVICE = """
The baseline decides only two of six cases automatically and costs 4
units under either false positive cost. The trial covers five of six and
costs 3 when a false positive costs 2, but 7 when it costs 6. So the
trial wins only if false positives are cheap. An offer means the visitor
was invited to ask staff, which may never become a staff request. These
six invented cases are far too few, so collect representative
independent cases before any trial.
"""


if __name__ == "__main__":
    unittest.main()
