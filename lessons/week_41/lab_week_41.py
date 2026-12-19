"""Pack 41 lab · Meridian retention review
Saturday Oct 9, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_41.py with tests, results and a decision note in comments.

Dry run only. Use date objects and synthetic string IDs in memory.
Never modify the inputs or any stored data. The owner separately confirms
which reviewed IDs require a follow-up check. A due date alone is not
approval. No files, external services or deletion.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_41/lab_week_41.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_41/check_lab_week_41.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

from datetime import date, timedelta
import unittest


# =====================================================================
# PART 1 · DUE FOR REVIEW (15–20 min)


def due_ids(created, days, today):
    # TODO YOUR CODE: created maps IDs to original creation dates.
    # Return a set of IDs due for review on or before today. Creation
    # is day zero. Reject future creation dates and periods other than
    # exact nonnegative integers with ValueError. Assume valid date types
    # and representable due dates. June 1 plus seven days is due June 8.
    raise NotImplementedError


# =====================================================================
# PART 2 · VERIFY THE COPIES (15–25 min)


def verify(targets, scope, observed):
    # TODO YOUR CODE: targets and scope are nonempty sets of approved
    # IDs and expected location names. Reject either empty set with
    # ValueError. observed maps location names to sets of IDs present.
    # Return (counts, missing, unexpected). counts maps each observed
    # location in scope to its number of matching targets, including zero.
    # missing and unexpected are sets of location names. A known empty
    # copy gives a zero count. An absent copy belongs only in missing.
    raise NotImplementedError


# =====================================================================
# PART 3 · YOUR TESTS (20–30 min)


class ReviewTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_dry_run with at least three test
    # methods. Check before, exactly due, after, leap day, zero days,
    # invalid dates relative to today, invalid periods, missing and
    # unexpected locations, empty observations, remnants and
    # preservation.
    # Run them with:  python3 lab_week_41.py -v
    def test_dry_run(self):
        self.fail("Use fixtures for both functions")


# =====================================================================
# PART 4 · RESULTS AND REPORT (10–15 min)


# TODO ANSWER: run python3 lab_week_41.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# Scope covers primary, cache and snapshot. Primary lists no IDs, cache
# lists one approved target and snapshot was not checked. Run
# verify({"T1", "T2"}, {"primary", "cache", "snapshot"},
#        {"primary": set(), "cache": {"T2"}})
# and record the counts dictionary it returns.
COUNTS = ...

# The missing locations it returns, as a sorted list.
MISSING_LOCATIONS = ...

# The unexpected locations it returns, as a sorted list.
UNEXPECTED_LOCATIONS = ...

# In 80 words or fewer, report the dry run with two follow-ups and a
# limitation of a future complete zero-match result.
DRY_RUN_REPORT = """

"""


if __name__ == "__main__":
    unittest.main()
