"""Pack 45 lab · Meridian monitoring review
Saturday Oct 30, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_45.py with tests, results and a decision note in comments.

Use only fictional counts from two consecutive weeks. A window is a dict
mapping channel to (offers, total). Assume exact integers with
0 <= offers <= total and keys drawn from "web" and "kiosk".
"""
from fractions import Fraction
import unittest

BEFORE = {"web": (8,80), "kiosk": (8,20)}
AFTER = {"web": (2,20), "kiosk": (32,80)}


def monitor(before, after):
    # TODO (20–30 min) Return both channels mapped to (label, delta).
    # Missing key or zero total in either week gives ("missing", None).
    # Otherwise delta is the exact Fraction for later rate minus earlier
    # rate, in units of one. Use "sparse" if either total is below 20.
    # With adequate counts, an increase >= 1/10 gives "review", else
    # "stable". Keep the delta even for sparse cases. Preserve inputs.
    raise NotImplementedError


class MonitorTests(unittest.TestCase):
    # TODO (20–35 min) Check exact and below thresholds, decreases,
    # 19 versus 20 observations, missing and zero totals, preservation
    # and both supplied windows. A rise from 2/20 to 4/20 is "review".
    def test_monitor(self):
        self.fail("Check labels and exact fractions")


# TODO (20–25 min) Record results and both pooled referral rates for
# BEFORE and AFTER. In 100 words explain any difference between pooled
# and channel findings, one limitation of channel-only evidence and a
# concrete check before changing the router. Use counts, no visitor text.
if __name__ == "__main__":
    unittest.main()
