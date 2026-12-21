"""HW-049 · Review disposition · 30 minutes, open-book
Due Thu Jul 8, 2027 by 11:59 p.m. CT.
Submit submissions/hw_049/hw_049.py with tests and notes in comments.

Use only invented page labels and reason codes. Original page is H or L.
A reviewer supplies a final H or L, or None for unresolved evidence.
"""
import unittest


def disposition(original, final, reason):
    # TODO (12 min) Return "confirmed" for unchanged page and "match",
    # "corrected" for changed page and "mismatch", or "escalated" for
    # None and "conflict". Raise ValueError for every other combination,
    # including an invalid original. Example H, L, mismatch gives corrected.
    raise NotImplementedError


class ReviewTests(unittest.TestCase):
    # TODO (13 min) Test both correction directions, confirmation, conflict,
    # invalid page codes and reasons inconsistent with the supplied pages.
    def test_disposition(self):
        self.fail("Test the review contract")


# TODO (5 min) Give the reviewer an independent source to check and
# explain why a time delay alone cannot establish that review occurred.
if __name__ == "__main__":
    unittest.main()
