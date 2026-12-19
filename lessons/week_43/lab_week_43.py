"""Pack 43 lab · Meridian evidence desk
Saturday Oct 16, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_43.py with tests, results and a decision note in comments.

Use only synthetic public notices. Each tuple contains a unique source
ID, branch, topic, approval flag, inclusive start, exclusive end and
standardized nonempty value. Assume valid intervals, Boolean approval
and nonempty exact branch and topic strings. Never change the input list.
"""
from datetime import date
import unittest

DAY = date(2027, 6, 21)
END = date(2027, 7, 1)
NOTICES = [("N2", "Bay", "closing", True, DAY, END, "18:00"),
           ("N1", "Bay", "closing", True, DAY, END, "18:00"),
           ("N3", "Hill", "closing", True, DAY, END, "17:00")]


def lookup(notices, branch, topic, day):
    # TODO (20–30 min) Require exact branch AND topic, approval and
    # effective date. Return ("answer", value, sorted_supporting_ids)
    # for one distinct eligible value. With no evidence return
    # ("missing", None, []). On disagreement return ("conflict", None, []).
    # For Bay closing on DAY expect ("answer", "18:00", ["N1", "N2"]).
    raise NotImplementedError


class EvidenceTests(unittest.TestCase):
    # TODO (25–40 min) Check wrong topic and branch, dates, draft,
    # no match, agreement, a minority disagreement, reordered sources and
    # preservation. Ensure ineligible records cannot appear in citations.
    def test_evidence(self):
        self.fail("Use one deliberate change per case")


# TODO (15–20 min) Record results. Give a visitor message using the
# supported fact and IDs. Then add an eligible conflicting notice and
# write the fallback. In 80 words explain to the owner why counting
# votes or adding a claim about returns would be risky.
if __name__ == "__main__":
    unittest.main()
