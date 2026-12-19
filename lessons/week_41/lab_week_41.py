"""Pack 41 lab · Meridian retention review
Saturday Oct 2, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_41.py with tests, results and a decision note in comments.

Dry run only. Use date objects and synthetic string IDs in memory.
Never modify the inputs or any stored data. The owner separately confirms
which reviewed IDs require a follow-up check. A due date alone is not
approval. No files, external services or deletion.
"""
from datetime import date, timedelta
import unittest


def due_ids(created, days, today):
    # TODO (15–20 min) created maps IDs to original creation dates.
    # Return a set of IDs due for review on or before today. Creation
    # is day zero. Reject future creation dates and periods other than
    # exact nonnegative integers with ValueError. Assume valid date types
    # and representable due dates. June 1 plus seven days is due June 8.
    raise NotImplementedError


def verify(targets, scope, observed):
    # TODO (15–25 min) targets and scope are nonempty sets of approved
    # IDs and expected location names. Reject either empty set with
    # ValueError. observed maps location names to sets of IDs present.
    # Return (counts, missing, unexpected). counts maps each observed
    # location in scope to its number of matching targets, including zero.
    # missing and unexpected are sets of location names. A known empty
    # copy gives a zero count. An absent copy belongs only in missing.
    raise NotImplementedError


class ReviewTests(unittest.TestCase):
    # TODO (20–30 min) Check before, exactly due, after, leap day, zero
    # days, invalid dates relative to today, invalid periods, missing and
    # unexpected locations, empty observations, remnants and preservation.
    def test_dry_run(self):
        self.fail("Use fixtures for both functions")


# TODO (10–15 min) Record results. Scope covers primary, cache and
# snapshot. Primary lists no IDs. Cache lists one approved target.
# Snapshot was not checked. Give an 80-word report with two follow-ups
# and a limitation of a future complete zero-match result.
if __name__ == "__main__":
    unittest.main()
