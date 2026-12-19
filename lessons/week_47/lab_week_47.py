"""Pack 47 lab · Meridian evidence gate
Saturday Nov 13, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_47.py with tests, results and a decision note in comments.

Use fictional IDs only. required maps control IDs to responsible roles.
records maps each ID to at most one (version, role, result, evidence_id)
tuple of strings. Assume version and roles in the policy are nonempty.
The evidence ID points to an imagined report. Never open any documents.
"""
import unittest

REQUIRED = {"scope": "content", "export": "data", "review": "desk"}
SAMPLE = {"scope": ("B", "content", "pass", "E1"),
          "export": ("B", "data", "fail", "E2"),
          "review": ("A", "desk", "pass", "E3")}


def gate(version, required, records):
    # TODO (20–30 min) Reject empty required with ValueError.
    # Examine mandatory IDs only. Missing record, wrong version, wrong
    # role, blank evidence ID or result outside pass/fail is a gap.
    # A valid current fail is a failure. Return (decision, sorted_failed,
    # sorted_gaps). Any failure means "stop", otherwise gaps mean "hold",
    # otherwise "review". No automatic approval. Preserve inputs.
    # For B with REQUIRED and SAMPLE expect ("stop", ["export"], ["review"]).
    raise NotImplementedError


class GateTests(unittest.TestCase):
    # TODO (25–40 min) Check all outcomes, simultaneous failures and gaps,
    # every unusable evidence condition, empty policy, unrelated evidence,
    # deterministic order and preservation.
    def test_gate(self):
        self.fail("Vary one evidence property at a time")


# TODO (15–20 min) Record results. Brief the director in 100 words on
# SAMPLE, naming the control owners, next checks and one risk remaining
# after valid passes. Explain who can authorize a simulated trial.
if __name__ == "__main__":
    unittest.main()
