"""Pack 21 lab · Meridian release review
Saturday May 8, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_21.py as the Pack 21 lab with test evidence and your
decision record in comments. Work offline. No Git or live AI action.

Case: An assistant suggested releasing a change if all supplied checks
pass. Its proposal is a classroom fixture. The required keys are unit,
restore and license. Extra keys are allowed and must pass too. A check
passes only if its value is the Boolean True. Input is an ordinary
dictionary with string keys. Never change it. A passing result means
ready for human review. Only the release lead can approve deployment.
"""
import unittest


def proposal(checks):
    """Keep this fixture unchanged for comparison."""
    return all(checks.values())


def ready_for_review(checks):
    # TODO (15 min) Implement the full contract as a Boolean decision.
    # A dictionary containing only {"unit": True} is incomplete.
    raise NotImplementedError


class ReviewTests(unittest.TestCase):
    # TODO (25–40 min) Demonstrate two distinct counterexamples for the
    # unchanged proposal. Test the corrected decision on all required
    # checks, each missing key, extra pass/fail checks, empty input,
    # truthy non-Booleans and unchanged input. Use independent expectations.
    def test_pending(self):
        self.fail("Write release tests")


# TODO (20–35 min) Record the source of the suggestion, an approved
# synthetic follow-up prompt, two findings, a repair and test evidence.
# Compare manual repair with an agent edit including permissions and cost.
# The restore test has failed and license provenance is unknown. Identify
# blockers, assumptions, owners, mitigations, approval and escalation.
# Write one technical update and a separate short note for desk staff.
# No real messages, commits or deployment.

if __name__ == "__main__":
    unittest.main()

# /40 · decision function 10, counterexamples and tests 12, AI review 8,
# release decision and escalation 6, audience-specific updates 4.
