"""Pack 41 lab · Meridian retention review
Flexible 60–90 minutes, open-book

Dry run only. Use date objects and synthetic string IDs in memory.
Never modify the inputs or any stored data. The owner separately confirms
which reviewed IDs require a follow-up check. A due date alone is not
approval. No files, external services or deletion.
"""
# HOW TO DO THIS LAB
#   1. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   2. Click Check my lab as often as you like. It runs hidden checks
#      on your functions, runs your own tests and lists each part as
#      done, fix or to do.
#   3. Submit when nothing is left to fix or to do.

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
    # Click Run tests to run them.
    def test_dry_run(self):
        self.fail("Use fixtures for both functions")


# =====================================================================
# PART 4 · RESULTS AND REPORT (10–15 min)


# TODO ANSWER: click Run tests and record what you saw.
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
