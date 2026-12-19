"""HW-052 · Evidence references · 30 minutes, open-book
Due Mon Jul 19, 2027 by 11:59 p.m. CT.
Submit submissions/hw_052/hw_052.py with tests and notes in comments.

Use invented claim IDs mapped to sets of required evidence IDs.
available is a set of IDs in the evidence index. Never open any records.
"""
import unittest


def gaps(claims, available):
    # TODO (12 min) Return a dict for claims with missing references only.
    # Values are sorted lists of missing IDs. Raise ValueError if any
    # listed claim requires an empty set. An empty claims dict gives {}.
    # Example {"C": {"E2","E1"}} with {"E1"} gives {"C": ["E2"]}.
    # Preserve inputs.
    raise NotImplementedError


class ReferenceTests(unittest.TestCase):
    # TODO (13 min) Check full coverage, shared IDs, multiple missing IDs,
    # unused evidence, empty mapping, empty requirement and preservation.
    def test_gaps(self):
        self.fail("Check exact findings")


# TODO (5 min) Explain why finding a report does not prove that it
# supports the claim. Give a specific mismatch to check.
if __name__ == "__main__":
    unittest.main()
