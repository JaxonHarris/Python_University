"""Pack 39 lab · Meridian release review
Saturday Sep 25, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_39.py with tests, results and a decision note in comments.

Simulate a release review entirely in memory. expected maps unique
snapshot IDs to correct labels. control and candidate map the same kind
of IDs to (label, ms) pairs. Assume integer nonnegative times. A timeout
uses label "unknown", never an expected label. receipts is a list of
(JSON text, expected_key, expected_result) tuples for a separate rollback
check. Assume expected keys and results are strings.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_39/lab_week_39.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_39/check_lab_week_39.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import json
import unittest


def previous(text):
    row = json.loads(text)
    return row["key"], row["result"]


# =====================================================================
# PART 1 · COMPATIBLE RECEIPTS (15–20 min)


def compatible(receipts):
    # TODO YOUR CODE: Require a nonempty list. Each previous(text) must
    # equal the expected pair. Return False for malformed JSON, a wrong
    # structure, missing field or changed meaning. Preserve inputs.
    raise NotImplementedError


# =====================================================================
# PART 2 · THE DECISION (20–25 min)


def decision(expected, control, candidate, receipts):
    # TODO YOUR CODE: Apply in order. Return "hold" for fewer than
    # three expected IDs, mismatched ID sets or no receipts. Otherwise
    # "stop" for incompatible receipts, any wrong label on either side,
    # or any candidate more than 5 ms slower than its paired control.
    # Else return "widen" for one more simulated stage. Preserve inputs.
    raise NotImplementedError


# =====================================================================
# PART 3 · YOUR TESTS (15–30 min)


class ReleaseTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_release with at least three test
    # methods. Test an exact 5 ms increase and a 6 ms increase, bad
    # labels, shared errors, missing evidence, empty and malformed
    # receipts, benign extra fields and a valid but changed result.
    # Run them with:  python3 lab_week_39.py -v
    def test_release(self):
        self.fail("Make a matched three-ID fixture and vary one fact")


# =====================================================================
# PART 4 · RESULTS AND ADVICE (10–15 min)


# TODO ANSWER: run python3 lab_week_39.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# What compatible([('{"key": "A", "outcome": "reserved"}', "A",
# "reserved")]) returned.
NEW_RECEIPT_COMPATIBLE = ...

# With otherwise complete, correct and faster evidence, what does
# decision return when the receipts use outcome? "hold", "stop" or
# "widen".
DECISION_WITH_NEW_RECEIPTS = ...

# In 100 words or fewer, advise the lead about correct, faster
# responses when new receipts replace result with outcome. State the
# decision, the visitor risk and a compatibility check required before
# another trial.
LEAD_ADVICE = """

"""


if __name__ == "__main__":
    unittest.main()
