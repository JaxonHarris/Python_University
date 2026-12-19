"""Pack 49 lab · Meridian decision rehearsal
Saturday Nov 27, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_49.py with tests, results and a decision note in comments.

Rehearse a fictional trial decision in memory. No real service, release
or messages. Mandatory checks are scope, appeal and fallback. Records map
check names to (version, result), with result "pass" or "fail". Assume
valid tuples. Missing or different-version records leave gaps. Ignore
unrelated checks. A fallback pass covers the previous reader on the
candidate's stored records. An independent menu is a separate option.
"""
import unittest

SAMPLE = {"scope": ("C", "fail"), "appeal": ("B", "pass"),
          "fallback": ("C", "pass")}


def rehearse(version, active, records):
    # TODO (25–35 min) Return (recommendation, sorted_failures, sorted_gaps).
    # If every mandatory check passes, return "review" for human decision.
    # For a proposal with issues, use "stop" on any failure, else "hold".
    # For an active trial with issues, use "recommend_restore" only when
    # fallback has a current pass. Otherwise use "contain_and_escalate".
    # Neither performs an action. Preserve inputs. Example for C, False,
    # SAMPLE gives ("stop", ["scope"], ["appeal"]).
    raise NotImplementedError


class RehearsalTests(unittest.TestCase):
    # TODO (20–35 min) Check all five recommendations, stale and missing
    # fallback, simultaneous failures and gaps, unrelated checks, both
    # phases with all passing, deterministic order and preservation.
    def test_decision(self):
        self.fail("Test the phase and evidence together")


# TODO (15–20 min) Record results. Rehearse a 100-word briefing for
# active C with SAMPLE. The lead then reveals the fallback report
# actually covers B. Update the advice, give a reversible option and name
# an owner and a recovery check. Explain what evidence changed the choice.
if __name__ == "__main__":
    unittest.main()
