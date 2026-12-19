"""HW-027 · First threshold crossing · 30 minutes, open-book
Due Wed Mar 31, 2027 by 11:59 p.m. CT.
Submit submissions/hw_027/hw_027.py including test evidence and a short
paper debugger trace in comments. Use only synthetic data.

Return the first zero-based index at which a queue reaches or exceeds
the limit. Return None if no queue qualifies. Inputs are a list of
nonnegative integers and a nonnegative integer limit. Preserve the list.
Example: [1, 4, 6] and 4 should return 1.
"""
import unittest


def original(sizes, limit):
    # Keep this deliberately faulty classroom fixture unchanged.
    for i, value in enumerate(sizes):
        if value > limit:
            return i
    return None


def first_crossing(sizes, limit):
    # TODO (8 min) Implement the contract without changing original.
    raise NotImplementedError


class CrossingTests(unittest.TestCase):
    # TODO (12 min) Expose the original defect with a counterexample.
    # Verify your correction on equality, above, no match, empty input,
    # repeated matches, index zero and unchanged input.
    def test_pending(self):
        self.fail("Replace with independent expectations")


# TODO (10 min) Write a paper breakpoint condition for the comparison.
# Record i, value and limit at the first divergent decision. Explain
# what next would reveal and why a test using only larger values misses it.
# Name one safe log field for a shared incident report.

if __name__ == "__main__":
    unittest.main()
