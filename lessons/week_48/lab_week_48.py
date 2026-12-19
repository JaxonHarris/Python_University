"""Pack 48 lab · Meridian trial briefing
Saturday Nov 20, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_48.py with tests, results and a decision note in comments.

All figures are synthetic. Compare a four-week baseline and a trial
using identical weekly volumes. Option tuples contain one-time setup,
weekly monitoring units and units per request. Assume nonnegative integers.
Keep resource units separate from staff minutes.
"""
import unittest

VOLUMES = [80, 120, 90, 110]
BASE = (0, 20, 4)
TRIAL = (250, 30, 3)
# Candidate staffing scenarios for the busiest week. Each tuple contains
# available minutes, fixed minutes, accepted cases and minutes per case.
SCENARIOS = [(240, 40, 30, 5), (240, 40, 45, 5)]


def total(volumes, option):
    # TODO (10–15 min) Return cumulative cost units. Reject an empty
    # period with ValueError. A zero-request week still incurs monitoring.
    raise NotImplementedError


def advise(control, scenarios):
    # TODO (15–20 min) Assume control is "fail", "missing" or "pass".
    # Return (status, list_of_signed_weekly_headrooms) in input order.
    # Failed control always gives "stop". Otherwise missing evidence,
    # no scenarios or any negative margin gives "hold". Else "review".
    # Zero fits under this policy. Return all margins even on stop.
    # Preserve inputs. No status constitutes automatic approval.
    raise NotImplementedError


class TrialTests(unittest.TestCase):
    # TODO (20–35 min) Check both options, unequal volumes, empty and
    # zero-volume periods, each status, mixed margins, exact fit, empty
    # scenarios, precedence and preservation.
    def test_trial(self):
        self.fail("Calculate independent totals before testing")


# TODO (15–20 min) Record results. Assume controls pass. Brief the director
# in 100 words using both totals, the staffing sensitivity, a reversible
# option, a stop trigger and a follow-up owner. Say what the costs omit.
if __name__ == "__main__":
    unittest.main()
