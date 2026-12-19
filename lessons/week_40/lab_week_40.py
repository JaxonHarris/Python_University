"""Pack 40 lab · Meridian field review
Saturday Sep 25, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_40.py with tests, results and a decision note in comments.

Use synthetic sets of field names and (branch, shift) tuples only.
Rules map a purpose string to (required_set, permitted_set).
Preserve inputs. Return only field names and aggregate findings.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_40/lab_week_40.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_40/check_lab_week_40.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

from collections import Counter
import unittest

RULES = {"staffing": ({"branch", "visits"}, {"branch", "visits", "shift"})}
ROWS = [("Bay", "AM"), ("Bay", "PM"), ("Hill", "AM"), ("Hill", "AM")]


# =====================================================================
# PART 1 · FIELD REVIEW (15–20 min)


def review(rules, purpose, observed):
    # TODO YOUR CODE: Return (sorted_missing_list, sorted_extra_list).
    # Raise ValueError for an unknown purpose or a selected rule whose
    # required set is not a subset of its permitted set. With RULES and
    # staffing, observing only branch gives (["visits"], []).
    raise NotImplementedError


# =====================================================================
# PART 2 · SMALL GROUPS (15–25 min)


def small_groups(rows, include_shift):
    # TODO YOUR CODE: Group by branch alone when False and by the pair
    # when True. Return (number of groups below 2 rows, total groups).
    # For ROWS with shift, expect (2, 3). Empty input gives (0, 0).
    raise NotImplementedError


# =====================================================================
# PART 3 · YOUR TESTS (20–30 min)


class ReviewTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_review with at least three test
    # methods. Test simultaneous defects, optional fields, absent and
    # inconsistent rules, both groupings, repeated rows, empty input,
    # threshold equality and input preservation.
    # Run them with:  python3 lab_week_40.py -v
    def test_review(self):
        self.fail("Test field decisions and aggregate results")


# =====================================================================
# PART 4 · RESULTS AND NOTE (10–15 min)


# TODO ANSWER: run python3 lab_week_40.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# What small_groups(ROWS, False) returned.
BY_BRANCH = ...

# What small_groups(ROWS, True) returned.
WITH_SHIFT = ...

# In 80 words or fewer, write to the staffing lead. Compare both
# groupings, describe a tradeoff, name an older copy to inspect and
# explain why the counts do not establish anonymity.
STAFFING_NOTE = """

"""


if __name__ == "__main__":
    unittest.main()
