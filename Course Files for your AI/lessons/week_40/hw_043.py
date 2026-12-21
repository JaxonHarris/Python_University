"""HW-043 · Copy inventory · 30 minutes, open-book
Due Thu Jun 10, 2027 by 11:59 p.m. CT.
Submit submissions/hw_043/hw_043.py with tests and notes in comments.

Use a list of synthetic transfers. Each tuple is (source, destination,
fields), with string names and a set of field names. No actual values.
"""
import unittest

FLOWS = [("desk", "trace", {"token", "branch"}),
         ("trace", "chart", {"branch"})]


def destinations(flows, field):
    # TODO (12 min) Return an alphabetically sorted list of distinct
    # destinations receiving field directly on any arrow. No mutation.
    # Example destinations(FLOWS, "branch") gives ["chart", "trace"].
    raise NotImplementedError


class FlowTests(unittest.TestCase):
    # TODO (13 min) Check duplicate destinations, unsorted transfers,
    # missing field, empty input and a downstream copy omitting the field.
    def test_flows(self):
        self.fail("Supply your own synthetic transfers")


# TODO (5 min) Give a purpose and owner for each FLOWS transfer. Explain
# why a missing destination in this inventory cannot prove absence.
if __name__ == "__main__":
    unittest.main()
