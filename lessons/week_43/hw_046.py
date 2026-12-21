"""HW-046 · Effective source dates · 30 minutes, open-book
Due Thu Jun 24, 2027 by 11:59 p.m. CT.
Submit submissions/hw_046/hw_046.py with tests and notes in comments.

Meridian records carry date objects for the first active and first
inactive day. Assume approved is Boolean and all dates are valid objects.
"""
from datetime import date
import unittest


def active(approved, start, end, day):
    # TODO (12 min) Reject end <= start with ValueError even for drafts.
    # Otherwise return True only for approved records active on day.
    # Example June 1 through June 9 uses start June 1 and end June 10.
    raise NotImplementedError


class WindowTests(unittest.TestCase):
    # TODO (13 min) Check before, start, last active, end, draft,
    # equal endpoints and reversed endpoints.
    def test_window(self):
        self.fail("Use fixed synthetic dates")


# TODO (5 min) Explain how adjacent versions can share a boundary date
# and why a newest-publication rule can select the wrong version.
if __name__ == "__main__":
    unittest.main()
