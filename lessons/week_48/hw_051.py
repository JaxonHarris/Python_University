"""HW-051 · Staffing headroom · 30 minutes, open-book
Due Wed Jul 14, 2027 by 11:59 p.m. CT.
Submit submissions/hw_051/hw_051.py with tests and notes in comments.

Use invented weekly staff minutes. Accepted is a count of actual cases
in the scenario, not a count of offers. No real staffing data.
"""
import unittest


def headroom(available, fixed, accepted, minutes):
    # TODO (12 min) Require exact nonnegative integers for all arguments
    # and strictly positive minutes per case. Raise ValueError otherwise.
    # Return (needed, signed_spare). Example (100, 20, 9, 10) gives
    # (110, -10). Keep a deficit visible.
    raise NotImplementedError


class CapacityTests(unittest.TestCase):
    # TODO (13 min) Check spare, exact fit, shortage, no accepted cases,
    # fixed work over capacity, invalid minutes, negative and Boolean input.
    def test_capacity(self):
        self.fail("Test totals as well as signed differences")


# TODO (5 min) Explain why enough minutes over a week cannot guarantee
# that all accepted requests are handled promptly.
if __name__ == "__main__":
    unittest.main()
