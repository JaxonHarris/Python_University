"""HW-050 · Risk coverage · 30 minutes, open-book
Due Tue Jul 13, 2027 by 11:59 p.m. CT.
Submit submissions/hw_050/hw_050.py with tests and notes in comments.

Use synthetic risk and control IDs. risks is a set. links maps risk IDs
to sets of control IDs. owners maps control IDs to role strings. A role
is assigned only when its stripped string is nonempty.
"""
import unittest


def uncovered(risks, links, owners):
    # TODO (12 min) Return sorted risk IDs with no linked control having
    # an assigned owner. Missing and empty links count as uncovered.
    # Ignore links outside risks. Preserve inputs. One owned control
    # suffices for this mapping exercise. With no risks return [].
    raise NotImplementedError


class CoverageTests(unittest.TestCase):
    # TODO (13 min) Test missing, blank and valid owners, mixed controls,
    # unknown risks, empty links, order and input preservation.
    def test_coverage(self):
        self.fail("Write independent fixtures")


# TODO (5 min) Explain why an assigned owner cannot prove effectiveness.
# Give one piece of evidence for a control protecting a public response.
if __name__ == "__main__":
    unittest.main()
