"""HW-041 · Reader outcome counts · 30 minutes, open-book
Due Fri May 28, 2027 by 11:59 p.m. CT.
Submit submissions/hw_041/hw_041.py with tests and notes in comments.

Use a synthetic list of (version, outcome) tuples with versions "old"
and "new". Outcomes are "ok", "timeout" or "rejected". Each row is one
eligible lookup. Assume valid inputs and preserve their original order.
"""
import unittest
from collections import Counter


def counts(rows):
    # TODO (12 min) Return a dict for both versions. Each value is
    # (bad, total, alert). Both non-ok outcomes are bad. Alert when
    # total >= 20 and bad fraction >= 10 percent. No traffic gives
    # (0, 0, False). Use whole-number comparisons.
    raise NotImplementedError


class CountTests(unittest.TestCase):
    # TODO (13 min) Check both groups, empty input, mixed failures,
    # exact threshold, below threshold and insufficient volume.
    def test_counts(self):
        self.fail("Check counts and decision together")


# TODO (5 min) Explain why request IDs are unsuitable as counter labels
# and why an alert does not establish the cause of failures.
if __name__ == "__main__":
    unittest.main()
