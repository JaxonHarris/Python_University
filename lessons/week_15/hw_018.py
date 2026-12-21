"""HW-018 · Independent ticket rolls · 30 minutes, open-book
Due Wed Feb 24, 2027 by 11:59 p.m. CT. Use synthetic item codes.
Submit submissions/hw_018/hw_018.py with test results in comments.
"""
import unittest


def make_roll(prefix):
    # TODO (10 min) Return a closure accepting a code string. Start at 1,
    # advance only on success and return (prefix, number, stripped code).
    # Reject a blank code with ValueError. Each roll owns its count.
    # A new "Bay" roll given " A " should return ("Bay", 1, "A").
    raise NotImplementedError


def issue_all(issue, codes):
    # TODO (5 min) Return a list of results in order. Call issue once per
    # code, stop on the first error and let it reach the caller.
    raise NotImplementedError


class RollTests(unittest.TestCase):
    # TODO (15 min) Replace this placeholder with four tests. Check two
    # independent rolls, an alias, a blank between successes and a batch
    # including empty input. Explain where the state lives in a comment.
    def test_pending(self):
        self.fail("Write roll tests")


if __name__ == "__main__":
    unittest.main()

# /20 · independent state 6, validation and numbering 4, batch 4,
# four tests 4, explanation and evidence 2.
