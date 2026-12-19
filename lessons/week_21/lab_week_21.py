"""Pack 21 lab · Meridian release review
Saturday May 15, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_21.py as the Pack 21 lab with test evidence and your
decision record in comments. Work offline. No Git or live AI action.

Case: An assistant suggested releasing a change if all supplied checks
pass. Its proposal is a classroom fixture. The required keys are unit,
restore and license. Extra keys are allowed and must pass too. A check
passes only if its value is the Boolean True. Input is an ordinary
dictionary with string keys. Never change it. A passing result means
ready for human review. Only the release lead can approve deployment.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_21/lab_week_21.py and
#      work only in that copy.
#   2. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_21/check_lab_week_21.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest


def proposal(checks):
    """Keep this fixture unchanged for comparison."""
    return all(checks.values())


# =====================================================================
# PART 1 · THE DECISION (15 min)


def ready_for_review(checks):
    # TODO YOUR CODE: Implement the full contract as a Boolean decision.
    # A dictionary containing only {"unit": True} is incomplete.
    raise NotImplementedError


# =====================================================================
# PART 2 · YOUR TESTS (25–40 min)


class ReviewTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_pending with at least four test
    # methods. Demonstrate two distinct counterexamples for the
    # unchanged proposal. Test the corrected decision on all required
    # checks, each missing key, extra pass/fail checks, empty input,
    # truthy non-Booleans and unchanged input. Use independent
    # expectations.
    # Run them with:  python3 lab_week_21.py -v
    def test_pending(self):
        self.fail("Write release tests")


# =====================================================================
# PART 3 · AI REVIEW AND RELEASE DECISION (20–35 min)


# Everything below stays in this file: no real messages, commits or
# deployment.

# TODO ANSWER: run python3 lab_week_21.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# Two distinct counterexamples: dictionaries that proposal accepts
# but the contract rejects, each failing for a different reason.
COUNTEREXAMPLES = [..., ...]

# Where did the suggestion come from? 1 to 2 sentences.
SUGGESTION_SOURCE = """

"""

# An approved follow-up prompt you could send, using synthetic data
# only. 1 to 3 sentences.
FOLLOW_UP_PROMPT = """

"""

# Two findings about the proposal, one sentence each.
FINDINGS = ["", ""]

# Your repair in plain words. 1 to 3 sentences.
REPAIR = """

"""

# Compare repairing it yourself with letting an agent edit the file,
# including permissions and cost. 2 to 4 sentences.
MANUAL_VS_AGENT = """

"""

# The restore test has failed and license provenance is unknown.
# Release decision: "ready for review" or "hold"?
RELEASE_DECISION = ...

# Blockers, assumptions, owners, mitigations, who approves and when you
# escalate. 3 to 6 sentences.
ESCALATION = """

"""

# A technical update for the team. 2 to 5 sentences.
TECH_UPDATE = """

"""

# A separate short note for desk staff, in plain words.
# 1 to 3 sentences.
DESK_NOTE = """

"""


if __name__ == "__main__":
    unittest.main()

# /40 · decision function 10, counterexamples and tests 12, AI review 8,
# release decision and escalation 6, audience-specific updates 4.
