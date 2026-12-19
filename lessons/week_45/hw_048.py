"""HW-048 · Channel outcomes · 30 minutes, open-book
Due Wed Jun 30, 2027 by 11:59 p.m. CT.
Submit submissions/hw_048/hw_048.py with tests and notes in comments.

Each synthetic tuple is (channel, truth, prediction). Channel is "web"
or "kiosk". Truth is H or L. Prediction is H, L or DESK. Inputs are valid.
"""
import unittest


def outcomes(rows):
    # TODO (12 min) For both channels return a dict mapping channel to
    # (total, automatic, wrong_automatic). DESK counts only toward total.
    # One kiosk row ("kiosk","H","L") gives kiosk (1,1,1) and web (0,0,0).
    # Preserve input. Include both channels even when empty.
    raise NotImplementedError


class OutcomeTests(unittest.TestCase):
    # TODO (13 min) Test empty input, all referrals, both error directions,
    # a correct page and unequal channel volumes.
    def test_counts(self):
        self.fail("Check each channel and reconcile totals")


# TODO (5 min) Explain why a channel with no automatic routes has
# undefined automatic error fraction even with zero recorded errors.
if __name__ == "__main__":
    unittest.main()
