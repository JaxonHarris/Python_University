"""Pack 39 lab · Meridian release review
Saturday Sep 18, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_39.py with tests, results and a decision note in comments.

Simulate a release review entirely in memory. expected maps unique
snapshot IDs to correct labels. control and candidate map the same kind
of IDs to (label, ms) pairs. Assume integer nonnegative times. A timeout
uses label "unknown", never an expected label. receipts is a list of
(JSON text, expected_key, expected_result) tuples for a separate rollback
check. Assume expected keys and results are strings.
"""
import json
import unittest


def previous(text):
    row = json.loads(text)
    return row["key"], row["result"]


def compatible(receipts):
    # TODO (15–20 min) Require a nonempty list. Each previous(text) must
    # equal the expected pair. Return False for malformed JSON, a wrong
    # structure, missing field or changed meaning. Preserve inputs.
    raise NotImplementedError


def decision(expected, control, candidate, receipts):
    # TODO (20–25 min) Apply in order. Return "hold" for fewer than
    # three expected IDs, mismatched ID sets or no receipts. Otherwise
    # "stop" for incompatible receipts, any wrong label on either side,
    # or any candidate more than 5 ms slower than its paired control.
    # Else return "widen" for one more simulated stage. Preserve inputs.
    raise NotImplementedError


class ReleaseTests(unittest.TestCase):
    # TODO (15–30 min) Test an exact 5 ms increase and a 6 ms increase,
    # bad labels, shared errors, missing evidence, empty and malformed
    # receipts, benign extra fields and a valid but changed result.
    def test_release(self):
        self.fail("Make a matched three-ID fixture and vary one fact")


# TODO (10–15 min) Record results. In 100 words advise the lead about
# correct, faster responses when new receipts replace result with outcome.
# State the decision with otherwise complete evidence, the visitor risk
# and a compatibility check required before another trial.
if __name__ == "__main__":
    unittest.main()
