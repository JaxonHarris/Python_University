"""Pack 22 lab · Two-branch rebuild audit
Saturday May 22, 2027 before the quiz · Flexible 60–90 minutes, open-book
Submit lab_week_22.py with tests, results and a short decision record in
comments. Use invented data only. Do not inspect your machine or install
packages. These records model one approved platform after resolution.

Meridian's report must run on the approved interpreter and match its
entire reviewed inventory. A clean result permits a service test only.
Use exact string comparison for already selected version labels. All
package names and labels are nonempty strings. Assume valid input shapes.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_22/lab_week_22.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_22/check_lab_week_22.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest

EXPECTED = {"catalog": "4.2", "render": "1.9", "font": "3.0"}
RUNTIME = "py312-library"
BRANCHES = {
    "Lake": ("base", {"catalog": "4.2", "font": "3.0", "draft": "1.0"}),
    "Hill": ("py312-library", {"font": "3.0", "catalog": "4.2", "render": "1.8"}),
}


# =====================================================================
# PART 1 · DIFFERENCES (15 min)


def differences(expected, observed):
    # TODO YOUR CODE: Compare two dictionaries without mutating them.
    # Return (name, reason) tuples sorted by name for differences only.
    # Reasons: "missing", "unexpected", "changed".
    # Example: {"a": "1"} vs {"b": "2"} gives
    # [("a", "missing"), ("b", "unexpected")].
    raise NotImplementedError


# =====================================================================
# PART 2 · THE AUDIT (20 min)


def audit(expected, runtime, branches):
    # TODO YOUR CODE: Reject an expected inventory lacking "catalog" with
    # ValueError even if branches is empty. Return one tuple per branch
    # sorted by branch name: (name, runtime_matches, differences_list).
    # Include clean branches. Report package changes even on a wrong
    # interpreter. Preserve all inputs. Example with a minimal inventory:
    # audit({"catalog": "1"}, "r", {"Bay": ("r", {"catalog": "1"})})
    # gives [("Bay", True, [])].
    raise NotImplementedError


# =====================================================================
# PART 3 · YOUR TESTS (20 min)


class RebuildTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_pending with at least five test
    # methods. Test all reasons, clean, wrong runtime only, combined
    # drift, ordering, empty branches, invalid expected data and
    # preservation.
    # Run them with:  python3 lab_week_22.py -v
    def test_pending(self):
        self.fail("Replace with independent expectations")


# =====================================================================
# PART 4 · TRACE AND DECISION RECORD (15 min)


# TODO ANSWER: run python3 lab_week_22.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# What audit(EXPECTED, RUNTIME, BRANCHES) returned.
BRANCH_RESULTS = ...

# Explain why each branch is on hold. 2 to 4 sentences.
HOLD_REASONS = """

"""

# Plan a clean rebuild from reviewed inputs. 2 to 5 sentences.
REBUILD_PLAN = """

"""

# Compare two tool workflows and say who verifies the artifact.
# 2 to 4 sentences.
TOOL_COMPARISON = """

"""

# Propose a service test that checking labels alone cannot replace.
# 1 to 3 sentences.
SERVICE_TEST = """

"""

# Optional (10 min): why might two target platforms need distinct
# expected inventories even when they share one project declaration?
PLATFORMS = """

"""


if __name__ == "__main__":
    unittest.main()
