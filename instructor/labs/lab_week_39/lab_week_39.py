# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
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
    # YOUR CODE: Require a nonempty list. Each previous(text) must
    # equal the expected pair. Return False for malformed JSON, a wrong
    # structure, missing field or changed meaning. Preserve inputs.
    if not receipts:
        return False
    for text, key, result in receipts:
        try:
            pair = previous(text)
        except (json.JSONDecodeError, KeyError, TypeError):
            return False
        if pair != (key, result):
            return False
    return True


# =====================================================================
# PART 2 · THE DECISION (20–25 min)


def decision(expected, control, candidate, receipts):
    # YOUR CODE: Apply in order. Return "hold" for fewer than
    # three expected IDs, mismatched ID sets or no receipts. Otherwise
    # "stop" for incompatible receipts, any wrong label on either side,
    # or any candidate more than 5 ms slower than its paired control.
    # Else return "widen" for one more simulated stage. Preserve inputs.
    if len(expected) < 3 or not (control.keys() == expected.keys() == candidate.keys()) or not receipts:
        return "hold"
    if not compatible(receipts):
        return "stop"
    for key, label in expected.items():
        old, before = control[key]
        new, after = candidate[key]
        if old != label or new != label or after - before > 5:
            return "stop"
    return "widen"


# =====================================================================
# PART 3 · YOUR TESTS (15–30 min)


class ReleaseTests(unittest.TestCase):
    # YOUR CODE: replace test_release with at least three test
    # methods. Test an exact 5 ms increase and a 6 ms increase, bad
    # labels, shared errors, missing evidence, empty and malformed
    # receipts, benign extra fields and a valid but changed result.
    # Run them with:  python3 lab_week_39.py -v
    def setUp(self):
        self.e = dict(A="full", B="space", C="full")
        self.a = {k:(v,100) for k,v in self.e.items()}
        self.b = {k:(v,105) for k,v in self.e.items()}
        self.r = [('{"key":"A","result":"reserved","v":2}',"A","reserved")]

    def verdict(self):
        return decision(self.e, self.a, self.b, self.r)

    def test_pairs(self):
        before = (self.e.copy(), self.a.copy(), self.b.copy(), self.r.copy())
        self.assertEqual(self.verdict(), "widen")
        self.assertEqual((self.e,self.a,self.b,self.r), before)
        self.b["A"] = ("full",106)
        self.assertEqual(self.verdict(), "stop")
        self.b["A"] = ("unknown",90)
        self.assertEqual(self.verdict(), "stop")
        self.a["A"] = self.b["A"] = ("space",100)
        self.assertEqual(self.verdict(), "stop")

    def test_coverage(self):
        self.assertFalse(compatible([]))
        self.assertEqual(decision(self.e,self.a,self.b,[]), "hold")
        self.b.pop("A")
        self.assertEqual(self.verdict(), "hold")
        self.a.pop("A")
        self.e.pop("A")
        self.assertEqual(self.verdict(), "hold")

    def test_receipts(self):
        for text in ["{", "[]", "{}", '{"key":"A","result":"unavailable"}']:
            self.r.append((text,"A","reserved"))
            self.assertEqual(self.verdict(), "stop")
            self.r.pop()


# =====================================================================
# PART 4 · RESULTS AND ADVICE (10–15 min)


# ANSWER: run python3 lab_week_39.py -v and record what you saw.
TESTS_RUN = 3   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# What compatible([('{"key": "A", "outcome": "reserved"}', "A",
# "reserved")]) returned.
NEW_RECEIPT_COMPATIBLE = False

# With otherwise complete, correct and faster evidence, what does
# decision return when the receipts use outcome? "hold", "stop" or
# "widen".
DECISION_WITH_NEW_RECEIPTS = "stop"

# In 100 words or fewer, advise the lead about correct, faster
# responses when new receipts replace result with outcome. State the
# decision, the visitor risk and a compatibility check required before
# another trial.
LEAD_ADVICE = """
Stop the rollout, even though the new reader answers correctly and
faster. Its receipts store outcome instead of result, so the previous
reader cannot read them if we roll back. Visitors whose receipts were
written during the trial could then be told nothing was reserved, and
repeat work or lose a hold. Before another trial, keep the result field
next to outcome and replay newly written success and refusal receipts
through the previous reader.
"""


if __name__ == "__main__":
    unittest.main()
