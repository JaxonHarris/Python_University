"""HW-044 · Staffing projection · 30 minutes, open-book
Due Mon Jun 14, 2027 by 11:59 p.m. CT.
Submit submissions/hw_044/hw_044.py with tests and notes in comments.

Project a synthetic daily summary. Each input dict may have extra fields.
Only the branch code and visit count belong in the staffing report.
"""
import unittest


def project(rows):
    # TODO (12 min) Return a new list of fresh dictionaries in source order.
    # Each must contain exactly branch ("Bay" or "Hill") and visits
    # (exact nonnegative integer). Reject missing or invalid values with
    # ValueError. Preserve input. Example {"branch":"Bay","visits":2,
    # "detail":"x"} becomes {"branch":"Bay","visits":2}.
    raise NotImplementedError


class ProjectionTests(unittest.TestCase):
    # TODO (13 min) Test empty input, extra fields, zero, Boolean count,
    # missing visits, unknown branch, negative count and independence.
    def test_projection(self):
        self.fail("Compare complete results and check the source")


# TODO (5 min) Explain why the source still needs a retention rule.
if __name__ == "__main__":
    unittest.main()
