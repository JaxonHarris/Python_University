"""Pack 47 lab · Meridian evidence gate
Flexible 60–90 minutes, open-book

Use fictional IDs only. required maps control IDs to responsible roles.
records maps each ID to at most one (version, role, result, evidence_id)
tuple of strings. Assume version and roles in the policy are nonempty.
The evidence ID points to an imagined report. Never open any documents.
"""
# HOW TO DO THIS LAB
#   1. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   2. Click Check my lab as often as you like. It runs hidden checks
#      on your functions, runs your own tests and lists each part as
#      done, fix or to do.
#   3. Submit when nothing is left to fix or to do.

import unittest

REQUIRED = {"scope": "content", "export": "data", "review": "desk"}
SAMPLE = {"scope": ("B", "content", "pass", "E1"),
          "export": ("B", "data", "fail", "E2"),
          "review": ("A", "desk", "pass", "E3")}


# =====================================================================
# PART 1 · THE EVIDENCE GATE (20–30 min)


def gate(version, required, records):
    # TODO YOUR CODE: Reject empty required with ValueError.
    # Examine mandatory IDs only. Missing record, wrong version, wrong
    # role, blank evidence ID or result outside pass/fail is a gap.
    # A valid current fail is a failure. Return (decision, sorted_failed,
    # sorted_gaps). Any failure means "stop", otherwise gaps mean "hold",
    # otherwise "review". No automatic approval. Preserve inputs.
    # For B with REQUIRED and SAMPLE expect ("stop", ["export"], ["review"]).
    raise NotImplementedError


# =====================================================================
# PART 2 · YOUR TESTS (25–40 min)


class GateTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_gate with at least three test
    # methods. Check all outcomes, simultaneous failures and gaps, every
    # unusable evidence condition, empty policy, unrelated evidence,
    # deterministic order and preservation.
    # Click Run tests to run them.
    def test_gate(self):
        self.fail("Vary one evidence property at a time")


# =====================================================================
# PART 3 · RESULTS AND BRIEFING (15–20 min)


# TODO ANSWER: click Run tests and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# What gate("B", REQUIRED, SAMPLE) returned.
SAMPLE_RESULT = ...

# In 100 words or fewer, brief the director on SAMPLE, naming the
# control owners, next checks and one risk remaining after valid passes.
DIRECTOR_BRIEF = """

"""

# Who can authorize a simulated trial? 1 to 2 sentences.
AUTHORIZER = """

"""


if __name__ == "__main__":
    unittest.main()
