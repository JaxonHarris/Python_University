"""HW-022 · Routing slip review · 30 minutes, open-book
Due Thu Mar 11, 2027 by 11:59 p.m. CT.
Submit submissions/hw_022/hw_022.py with review notes and test results
in comments. Use only fictional branch strings and integer counts.

The function below is working legacy code. Preserve its public name,
parameter names, defaults, return type and behavior for the stated inputs.
"""
import unittest


# TODO (5 min) Record three review findings and one change that would
# break an existing keyword caller. Write expectations before refactoring.
def slip(branch,copies=1):
    CleanName=branch.strip()
    if CleanName=="":
        CleanName="Main"
    return CleanName+" / "+str(copies)


# TODO (10 min) Refactor slip in place. Follow PEP 8 spacing, indentation
# and local naming. Add a PEP 257 docstring explaining the blank fallback.
# Example for branch " Bay " with omitted copies gives "Bay / 1".
class SlipTests(unittest.TestCase):
    # TODO (15 min) Test whitespace-only input, padded text, omitted count,
    # explicit zero and both keyword arguments. Compare before and after.
    # Identify which tests exercise each outcome of the blank check.
    def test_pending(self):
        self.fail("Write slip tests")


if __name__ == "__main__":
    unittest.main()

# /20 · behavior and signature 6, style and docstring 5, tests 6,
# review rationale and before/after evidence 3.
