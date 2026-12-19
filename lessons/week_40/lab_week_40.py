"""Pack 40 lab · Meridian field review
Saturday Sep 25, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_40.py with tests, results and a decision note in comments.

Use synthetic sets of field names and (branch, shift) tuples only.
Rules map a purpose string to (required_set, permitted_set).
Preserve inputs. Return only field names and aggregate findings.
"""
from collections import Counter
import unittest

RULES = {"staffing": ({"branch", "visits"}, {"branch", "visits", "shift"})}
ROWS = [("Bay", "AM"), ("Bay", "PM"), ("Hill", "AM"), ("Hill", "AM")]


def review(rules, purpose, observed):
    # TODO (15–20 min) Return (sorted_missing_list, sorted_extra_list).
    # Raise ValueError for an unknown purpose or a selected rule whose
    # required set is not a subset of its permitted set. With RULES and
    # staffing, observing only branch gives (["visits"], []).
    raise NotImplementedError


def small_groups(rows, include_shift):
    # TODO (15–25 min) Group by branch alone when False and by the pair
    # when True. Return (number of groups below 2 rows, total groups).
    # For ROWS with shift, expect (2, 3). Empty input gives (0, 0).
    raise NotImplementedError


class ReviewTests(unittest.TestCase):
    # TODO (20–30 min) Test simultaneous defects, optional fields, absent
    # and inconsistent rules, both groupings, repeated rows, empty input,
    # threshold equality and input preservation.
    def test_review(self):
        self.fail("Test field decisions and aggregate results")


# TODO (10–15 min) Record results and an 80-word note to the staffing
# lead. Compare both groupings, describe a tradeoff, and name an older
# copy to inspect. Explain why the counts do not establish anonymity.
if __name__ == "__main__":
    unittest.main()
