# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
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
from copy import deepcopy

EXPECTED = {"catalog": "4.2", "render": "1.9", "font": "3.0"}
RUNTIME = "py312-library"
BRANCHES = {
    "Lake": ("base", {"catalog": "4.2", "font": "3.0", "draft": "1.0"}),
    "Hill": ("py312-library", {"font": "3.0", "catalog": "4.2", "render": "1.8"}),
}


# =====================================================================
# PART 1 · DIFFERENCES (15 min)


def differences(expected, observed):
    # YOUR CODE: Compare two dictionaries without mutating them.
    # Return (name, reason) tuples sorted by name for differences only.
    # Reasons: "missing", "unexpected", "changed".
    # Example: {"a": "1"} vs {"b": "2"} gives
    # [("a", "missing"), ("b", "unexpected")].
    changes = []
    for name in sorted(expected.keys() | observed.keys()):
        if name not in expected:
            changes.append((name, "unexpected"))
        elif name not in observed:
            changes.append((name, "missing"))
        elif expected[name] != observed[name]:
            changes.append((name, "changed"))
    return changes


# =====================================================================
# PART 2 · THE AUDIT (20 min)


def audit(expected, runtime, branches):
    # YOUR CODE: Reject an expected inventory lacking "catalog" with
    # ValueError even if branches is empty. Return one tuple per branch
    # sorted by branch name: (name, runtime_matches, differences_list).
    # Include clean branches. Report package changes even on a wrong
    # interpreter. Preserve all inputs. Example with a minimal inventory:
    # audit({"catalog": "1"}, "r", {"Bay": ("r", {"catalog": "1"})})
    # gives [("Bay", True, [])].
    if "catalog" not in expected:
        raise ValueError("catalog required")
    report = []
    for name in sorted(branches):
        actual, inventory = branches[name]
        report.append((name, actual == runtime, differences(expected, inventory)))
    return report


# =====================================================================
# PART 3 · YOUR TESTS (20 min)


class RebuildTests(unittest.TestCase):
    # YOUR CODE: replace test_pending with at least five test
    # methods. Test all reasons, clean, wrong runtime only, combined
    # drift, ordering, empty branches, invalid expected data and
    # preservation.
    # Run them with:  python3 lab_week_22.py -v
    def test_changes(self):
        self.assertEqual(differences({"x": "2", "a": "3"}, {"b": "2", "x": "1"}),
                         [("a", "missing"), ("b", "unexpected"), ("x", "changed")])

    def test_order_clean(self):
        spec = {"catalog": "2"}
        sites = {"Z": ("r", spec.copy()), "A": ("s", spec.copy())}
        self.assertEqual(audit(spec, "r", sites), [("A", False, []), ("Z", True, [])])

    def test_combined(self):
        spec = {"catalog": "2"}
        sites = {"L": ("s", {"x": "1"})}
        before = deepcopy((spec, sites))
        self.assertEqual(audit(spec, "r", sites),
                         [("L", False, [("catalog", "missing"), ("x", "unexpected")])])
        self.assertEqual((spec, sites), before)

    def test_empty(self):
        self.assertEqual(audit({"catalog": "1"}, "r", {}), [])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            audit({"chart": "1"}, "r", {})


# =====================================================================
# PART 4 · TRACE AND DECISION RECORD (15 min)


# ANSWER: run python3 lab_week_22.py -v and record what you saw.
TESTS_RUN = 5   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# What audit(EXPECTED, RUNTIME, BRANCHES) returned.
BRANCH_RESULTS = [
    ("Hill", True, [("render", "changed")]),
    ("Lake", False, [("draft", "unexpected"), ("render", "missing")]),
]

# Explain why each branch is on hold. 2 to 4 sentences.
HOLD_REASONS = """
Hill runs the approved py312-library interpreter but has render 1.8
instead of the reviewed 1.9, so it holds on a changed package. Lake runs
the base interpreter, lacks render and carries an unreviewed draft
package, so it holds on the runtime and on two inventory differences.
Neither branch is clean, so neither may go on to a service test.
"""

# Plan a clean rebuild from reviewed inputs. 2 to 5 sentences.
REBUILD_PLAN = """
Start from a fresh environment on the approved py312-library
interpreter. Install exactly the reviewed inventory, catalog 4.2, render
1.9 and font 3.0, from the reviewed lock file, with nothing extra such
as draft. Rerun the audit and accept the rebuild only when it reports
the right runtime and an empty difference list.
"""

# Compare two tool workflows and say who verifies the artifact.
# 2 to 4 sentences.
TOOL_COMPARISON = """
A lock-file workflow pins exact versions, so every rebuild resolves to
the reviewed inventory and the audit can compare one file. A workflow
that installs from loose version ranges can pick up different versions
on each rebuild, as Hill's render 1.8 shows. A second reviewer, not the
person who built it, verifies the artifact against the reviewed
inventory before any service test.
"""

# Propose a service test that checking labels alone cannot replace.
# 1 to 3 sentences.
SERVICE_TEST = """
Run the report end to end on the rebuilt platform with a fixed sample
and compare its output with a reviewed expected report. Matching labels
cannot show that the packages import, run on that interpreter and
produce the right output.
"""

# Optional (10 min): why might two target platforms need distinct
# expected inventories even when they share one project declaration?
PLATFORMS = """
One project declaration can resolve to different packages on different
platforms, for example a dependency that only applies on one operating
system or a package that needs a platform-specific build. Each target
therefore needs its own reviewed inventory.
"""


if __name__ == "__main__":
    unittest.main()
