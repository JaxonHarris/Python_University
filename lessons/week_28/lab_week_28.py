"""Pack 28 lab · Meridian release evidence review
Saturday Jul 10, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_28.py with tests, results and a short decision record.
All data below are fictional. No actual tools, credentials, network,
package operations or scans. Assume valid input shapes.

The direct requirement desk depends on cards, which depends on ink.
All three selected versions belong to the reviewed release target.
Each inventory is a set of (package name, version string) pairs.
Only completed checks count in the observed inventory.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_28/lab_week_28.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_28/check_lab_week_28.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest

EXPECTED = {("desk", "2"), ("cards", "4"), ("ink", "1")}
OBSERVED = {("desk", "2"), ("cards", "3")}
SOURCE = {"complete": True, "open": ["SRC-4"]}
DEPENDENCIES = {"complete": False, "open": []}
# SRC-4 means an unreviewed dynamic evaluation warning.
# No raw source, secret or vulnerability details are needed.


# =====================================================================
# PART 1 · COVERAGE (15 min)


def coverage(expected, observed):
    # TODO YOUR CODE: Return a pair of sorted lists: (missing, unexpected).
    # Compare full pairs. A wrong version can appear on both sides
    # under different version strings. Preserve all inputs.
    raise NotImplementedError


# =====================================================================
# PART 2 · THE DECISION (25 min)


def decision(expected, observed, source, dependencies):
    # TODO YOUR CODE: Use coverage. Return ("hold", sorted_reasons) when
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


# =====================================================================
# PART 3 · YOUR TESTS (20 min)


class EvidenceTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_pending with at least five test
    # methods. Check the supplied case, clean evidence, empty target, a
    # transitive omission, wrong version, a numeric completion flag,
    # several unresolved findings and unchanged inputs.
    # Run them with:  python3 lab_week_28.py -v
    def test_pending(self):
        self.fail("Replace with evidence tests")


# =====================================================================
# PART 4 · DECISION RECORD AND MESSAGES (15 min)


# Keep both messages in this file. Send nothing.

# TODO ANSWER: run python3 lab_week_28.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# What decision(EXPECTED, OBSERVED, SOURCE, DEPENDENCIES) returned.
SAMPLE_DECISION = ...

# The affected dependency path. 1 to 2 sentences.
DEPENDENCY_PATH = """

"""

# Owners, and what would count as a successful retest. 2 to 4 sentences.
OWNERS_AND_RETEST = """

"""

# Draft message for maintainers (send nothing). 2 to 5 sentences.
MAINTAINER_MESSAGE = """

"""

# Draft message for the release lead (send nothing). 2 to 4 sentences.
LEAD_MESSAGE = """

"""

# Why can a passing report not authorize distribution by itself?
# 1 to 3 sentences.
WHY_NOT_AUTHORIZE = """

"""


if __name__ == "__main__":
    unittest.main()
