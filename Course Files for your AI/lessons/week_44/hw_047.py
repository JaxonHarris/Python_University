"""HW-047 · Precision and recall · 30 minutes, open-book
Due Tue Jun 29, 2027 by 11:59 p.m. CT.
Submit submissions/hw_047/hw_047.py with tests and notes in comments.

The positive class is hours (H). Use counts from automatic decisions
only. Arguments are true positives, false positives and false negatives.
"""
import unittest


def scores(tp, fp, fn):
    # TODO (12 min) Require exact nonnegative integers or raise ValueError.
    # Return (precision, recall) as unrounded fractions. Use None separately
    # for each undefined result. Example (2, 2, 0) gives (0.5, 1.0).
    raise NotImplementedError


class ScoreTests(unittest.TestCase):
    # TODO (13 min) Test ordinary counts, each denominator zero separately,
    # both zero, measured zero, negative counts and a Boolean.
    def test_scores(self):
        self.fail("Compare both measures")


# TODO (5 min) Explain what these scores omit when the router can abstain.
if __name__ == "__main__":
    unittest.main()
