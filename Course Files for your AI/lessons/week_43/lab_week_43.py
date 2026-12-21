"""Pack 43 lab · Meridian evidence desk
Flexible 60–90 minutes, open-book

Use only synthetic public notices. Each tuple contains a unique source
ID, branch, topic, approval flag, inclusive start, exclusive end and
standardized nonempty value. Assume valid intervals, Boolean approval
and nonempty exact branch and topic strings. Never change the input list.
"""
# HOW TO DO THIS LAB
#   1. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   2. Click Check my lab as often as you like. It runs hidden checks
#      on your functions, runs your own tests and lists each part as
#      done, fix or to do.
#   3. Submit when nothing is left to fix or to do.

from datetime import date
import unittest

DAY = date(2027, 6, 21)
END = date(2027, 7, 1)
NOTICES = [("N2", "Bay", "closing", True, DAY, END, "18:00"),
           ("N1", "Bay", "closing", True, DAY, END, "18:00"),
           ("N3", "Hill", "closing", True, DAY, END, "17:00")]


# =====================================================================
# PART 1 · THE LOOKUP (20–30 min)


def lookup(notices, branch, topic, day):
    # TODO YOUR CODE: Require exact branch AND topic, approval and
    # effective date. Return ("answer", value, sorted_supporting_ids)
    # for one distinct eligible value. With no evidence return
    # ("missing", None, []). On disagreement return ("conflict", None, []).
    # For Bay closing on DAY expect ("answer", "18:00", ["N1", "N2"]).
    raise NotImplementedError


# =====================================================================
# PART 2 · YOUR TESTS (25–40 min)


class EvidenceTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_evidence with at least three test
    # methods. Check wrong topic and branch, dates, draft, no match,
    # agreement, a minority disagreement, reordered sources and
    # preservation. Ensure ineligible records cannot appear in
    # citations.
    # Click Run tests to run them.
    def test_evidence(self):
        self.fail("Use one deliberate change per case")


# =====================================================================
# PART 3 · RESULTS AND MESSAGES (15–20 min)


# TODO ANSWER: click Run tests and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# What lookup(NOTICES, "Bay", "closing", DAY) returned.
BAY_RESULT = ...

# A visitor message using the supported fact and its source IDs.
# 1 to 2 sentences.
VISITOR_MESSAGE = """

"""

# Add an eligible conflicting notice, for example
# ("N4", "Bay", "closing", True, DAY, END, "17:00"), and record
# what the same lookup returns.
CONFLICT_RESULT = ...

# The fallback message for that conflict. 1 to 2 sentences.
FALLBACK_MESSAGE = """

"""

# In 80 words or fewer, explain to the owner why counting votes or
# adding a claim about returns would be risky.
OWNER_NOTE = """

"""


if __name__ == "__main__":
    unittest.main()
