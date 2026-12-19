"""Pack 22 lab · Two-branch rebuild audit
Saturday May 15, 2027 before the quiz · Flexible 60–90 minutes, open-book
Submit lab_week_22.py with tests, results and a short decision record in
comments. Use invented data only. Do not inspect your machine or install
packages. These records model one approved platform after resolution.

Meridian's report must run on the approved interpreter and match its
entire reviewed inventory. A clean result permits a service test only.
Use exact string comparison for already selected version labels. All
package names and labels are nonempty strings. Assume valid input shapes.
"""
import unittest

EXPECTED = {"catalog": "4.2", "render": "1.9", "font": "3.0"}
RUNTIME = "py312-library"
BRANCHES = {
    "Lake": ("base", {"catalog": "4.2", "font": "3.0", "draft": "1.0"}),
    "Hill": ("py312-library", {"font": "3.0", "catalog": "4.2", "render": "1.8"}),
}


def differences(expected, observed):
    # TODO (15 min) Compare two dictionaries without mutating them.
    # Return (name, reason) tuples sorted by name for differences only.
    # Reasons: "missing", "unexpected", "changed".
    # Example: {"a": "1"} vs {"b": "2"} gives
    # [("a", "missing"), ("b", "unexpected")].
    raise NotImplementedError


def audit(expected, runtime, branches):
    # TODO (20 min) Reject an expected inventory lacking "catalog" with
    # ValueError even if branches is empty. Return one tuple per branch
    # sorted by branch name: (name, runtime_matches, differences_list).
    # Include clean branches. Report package changes even on a wrong
    # interpreter. Preserve all inputs. Example with a minimal inventory:
    # audit({"catalog": "1"}, "r", {"Bay": ("r", {"catalog": "1"})})
    # gives [("Bay", True, [])].
    raise NotImplementedError


class RebuildTests(unittest.TestCase):
    # TODO (20 min) Test all reasons, clean, wrong runtime only, combined
    # drift, ordering, empty branches, invalid expected data and preservation.
    def test_pending(self):
        self.fail("Replace with independent expectations")


# TODO (15 min) Trace BRANCHES and explain each hold. Plan a clean rebuild
# from reviewed inputs. Compare two tool workflows, state who verifies the
# artifact and propose a service test that checking labels alone cannot replace.
# Optional (10 min): explain why two target platforms may need distinct
# expected inventories even when they share one project declaration.

if __name__ == "__main__":
    unittest.main()
