"""Pack 28 lab · Meridian release evidence review
Saturday Jul 3, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_28.py with tests, results and a short decision record.
All data below are fictional. No actual tools, credentials, network,
package operations or scans. Assume valid input shapes.

The direct requirement desk depends on cards, which depends on ink.
All three selected versions belong to the reviewed release target.
Each inventory is a set of (package name, version string) pairs.
Only completed checks count in the observed inventory.
"""
import unittest

EXPECTED = {("desk", "2"), ("cards", "4"), ("ink", "1")}
OBSERVED = {("desk", "2"), ("cards", "3")}
SOURCE = {"complete": True, "open": ["SRC-4"]}
DEPENDENCIES = {"complete": False, "open": []}
# SRC-4 means an unreviewed dynamic evaluation warning.
# No raw source, secret or vulnerability details are needed.


def coverage(expected, observed):
    # TODO (15 min) Return a pair of sorted lists: (missing, unexpected).
    # Compare full pairs. A wrong version can appear on both sides
    # under different version strings. Preserve all inputs.
    raise NotImplementedError


def decision(expected, observed, source, dependencies):
    # TODO (25 min) Use coverage. Return ("hold", sorted_reasons) when
    # any issue exists, otherwise ("review", []). No auto-approval.
    # Each report is a dict with keys "complete" and "open". The latter
    # is a list of finding IDs. Only the Boolean True means completed.
    # Include each applicable label once, even when another check fails:
    # "empty-target"          expected has no entries
    # "missing"               at least one missing selected pair
    # "unexpected"            at least one unexpected checked pair
    # "source-incomplete"     source check did not complete
    # "dependency-incomplete" dependency check did not complete
    # "source-open"           unresolved source findings
    # "dependency-open"       unresolved dependency findings
    # Example: equal nonempty sets and two completed, empty reports
    # give ("review", []). Never mutate reports or inventories.
    raise NotImplementedError


class EvidenceTests(unittest.TestCase):
    # TODO (20 min) Check the supplied case, clean evidence, empty target,
    # a transitive omission, wrong version, a numeric completion flag,
    # several unresolved findings and unchanged inputs.
    def test_pending(self):
        self.fail("Replace with evidence tests")


# TODO (15 min) Record the decision for the supplied case, affected
# dependency path, owners and what would count as a successful retest.
# Draft one message for maintainers and one for the release lead.
# Explain why a passing report cannot authorize distribution by itself.
# Keep both messages in this file. Send nothing.

if __name__ == "__main__":
    unittest.main()
