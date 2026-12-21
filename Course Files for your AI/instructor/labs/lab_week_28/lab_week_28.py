# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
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
from copy import deepcopy

EXPECTED = {("desk", "2"), ("cards", "4"), ("ink", "1")}
OBSERVED = {("desk", "2"), ("cards", "3")}
SOURCE = {"complete": True, "open": ["SRC-4"]}
DEPENDENCIES = {"complete": False, "open": []}
# SRC-4 means an unreviewed dynamic evaluation warning.
# No raw source, secret or vulnerability details are needed.


# =====================================================================
# PART 1 · COVERAGE (15 min)


def coverage(expected, observed):
    # YOUR CODE: Return a pair of sorted lists: (missing, unexpected).
    # Compare full pairs. A wrong version can appear on both sides
    # under different version strings. Preserve all inputs.
    return sorted(expected - observed), sorted(observed - expected)


# =====================================================================
# PART 2 · THE DECISION (25 min)


def decision(expected, observed, source, dependencies):
    # YOUR CODE: Use coverage. Return ("hold", sorted_reasons) when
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
    missing, unexpected = coverage(expected, observed)
    reasons = []
    if not expected:
        reasons.append("empty-target")
    if missing:
        reasons.append("missing")
    if unexpected:
        reasons.append("unexpected")
    for kind, report in [("source", source), ("dependency", dependencies)]:
        if report["complete"] is not True:
            reasons.append(kind + "-incomplete")
        if report["open"]:
            reasons.append(kind + "-open")
    return ("hold", sorted(reasons)) if reasons else ("review", [])


# =====================================================================
# PART 3 · YOUR TESTS (20 min)


class EvidenceTests(unittest.TestCase):
    # YOUR CODE: replace test_pending with at least five test
    # methods. Check the supplied case, clean evidence, empty target, a
    # transitive omission, wrong version, a numeric completion flag,
    # several unresolved findings and unchanged inputs.
    # Run them with:  python3 lab_week_28.py -v
    def setUp(self):
        self.expected = {("desk", "2"), ("cards", "4"), ("ink", "1")}
        self.clean = {"complete": True, "open": []}

    def test_sample(self):
        seen = {("desk", "2"), ("cards", "3")}
        src = {"complete": True, "open": ["SRC-4"]}
        deps = {"complete": False, "open": []}
        before = deepcopy((self.expected, seen, src, deps))
        self.assertEqual(coverage(self.expected, seen),
                         ([("cards", "4"), ("ink", "1")], [("cards", "3")]))
        self.assertEqual(decision(self.expected, seen, src, deps),
                         ("hold", ["dependency-incomplete", "missing", "source-open", "unexpected"]))
        self.assertEqual((self.expected, seen, src, deps), before)

    def test_clean(self):
        self.assertEqual(decision(self.expected, self.expected.copy(), self.clean, self.clean),
                         ("review", []))

    def test_empty(self):
        self.assertEqual(decision(set(), set(), self.clean, self.clean),
                         ("hold", ["empty-target"]))

    def test_transitive(self):
        seen = self.expected - {("ink", "1")}
        self.assertEqual(decision(self.expected, seen, self.clean, self.clean),
                         ("hold", ["missing"]))

    def test_flag(self):
        src = {"complete": 1, "open": []}
        self.assertEqual(decision(self.expected, self.expected, src, self.clean),
                         ("hold", ["source-incomplete"]))

    def test_findings(self):
        bad = {"complete": False, "open": ["CASE-8", "CASE-9"]}
        self.assertEqual(decision(self.expected, self.expected, bad, bad),
                         ("hold", ["dependency-incomplete", "dependency-open",
                                   "source-incomplete", "source-open"]))


# =====================================================================
# PART 4 · DECISION RECORD AND MESSAGES (15 min)


# Keep both messages in this file. Send nothing.

# ANSWER: run python3 lab_week_28.py -v and record what you saw.
TESTS_RUN = 6   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# What decision(EXPECTED, OBSERVED, SOURCE, DEPENDENCIES) returned.
SAMPLE_DECISION = ("hold", ["dependency-incomplete", "missing", "source-open", "unexpected"])

# The affected dependency path. 1 to 2 sentences.
DEPENDENCY_PATH = """
The path is desk -> cards -> ink. The checks saw cards 3 instead of the
selected 4 and never saw ink at all, so the transitive dependency was
not covered.
"""

# Owners, and what would count as a successful retest. 2 to 4 sentences.
OWNERS_AND_RETEST = """
The dependency maintainers own the cards version and the incomplete
dependency check, and the source review owner resolves SRC-4. A
successful retest observes exactly desk 2, cards 4 and ink 1, with both
reports complete as the Boolean True and no open findings, so decision
returns review. The release lead still makes the final call.
"""

# Draft message for maintainers (send nothing). 2 to 5 sentences.
MAINTAINER_MESSAGE = """
The release evidence for desk 2 is on hold. The dependency check did not
complete, it observed cards 3 instead of the selected cards 4, and ink 1
was never checked. The source check also has an open finding, SRC-4,
about unreviewed dynamic evaluation. Please rerun the dependency check
against the selected versions and resolve or document SRC-4.
"""

# Draft message for the release lead (send nothing). 2 to 4 sentences.
LEAD_MESSAGE = """
Recommendation: hold desk 2. The evidence is incomplete, with a missing
dependency check for ink, a wrong cards version and an open source
finding. Maintainers are rerunning the checks, and I will bring the
results back for your decision.
"""

# Why can a passing report not authorize distribution by itself?
# 1 to 3 sentences.
WHY_NOT_AUTHORIZE = """
A passing report only shows that the checks we ran found nothing; it
cannot show that the checks were complete or that the risk is
acceptable. Distribution is a separate decision that needs the release
lead's approval.
"""


if __name__ == "__main__":
    unittest.main()
