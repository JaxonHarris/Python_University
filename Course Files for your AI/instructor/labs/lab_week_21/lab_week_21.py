# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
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
    # YOUR CODE: Implement the full contract as a Boolean decision.
    # A dictionary containing only {"unit": True} is incomplete.
    required = {"unit", "restore", "license"}
    return required.issubset(checks) and all(v is True for v in checks.values())


# =====================================================================
# PART 2 · YOUR TESTS (25–40 min)


class ReviewTests(unittest.TestCase):
    # YOUR CODE: replace test_pending with at least four test
    # methods. Demonstrate two distinct counterexamples for the
    # unchanged proposal. Test the corrected decision on all required
    # checks, each missing key, extra pass/fail checks, empty input,
    # truthy non-Booleans and unchanged input. Use independent
    # expectations.
    # Run them with:  python3 lab_week_21.py -v
    def setUp(self):
        self.good = dict(unit=True, restore=True, license=True)

    def test_proposal(self):
        for case in [{}, dict(self.good, license=1)]:
            self.assertIs(proposal(case), True)
            self.assertIs(ready_for_review(case), False)

    def test_success(self):
        before = self.good.copy()
        self.assertIs(ready_for_review(self.good), True)
        self.assertEqual(self.good, before)
        self.assertIs(ready_for_review(dict(self.good, extra=True)), True)

    def test_missing(self):
        for key in self.good:
            with self.subTest(key=key):
                partial = self.good.copy()
                del partial[key]
                self.assertIs(ready_for_review(partial), False)

    def test_values(self):
        for key in [*self.good, "extra"]:
            for value in [False, 1, "yes", None]:
                with self.subTest(key=key, value=value):
                    case = {**self.good, key: value}
                    before = case.copy()
                    self.assertIs(ready_for_review(case), False)
                    self.assertEqual(case, before)


# =====================================================================
# PART 3 · AI REVIEW AND RELEASE DECISION (20–35 min)


# Everything below stays in this file: no real messages, commits or
# deployment.

# ANSWER: run python3 lab_week_21.py -v and record what you saw.
TESTS_RUN = 4   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# Two distinct counterexamples: dictionaries that proposal accepts
# but the contract rejects, each failing for a different reason.
COUNTEREXAMPLES = [{}, {"unit": True, "restore": True, "license": 1}]

# Where did the suggestion come from? 1 to 2 sentences.
SUGGESTION_SOURCE = """
The suggestion came from an AI assistant during this classroom exercise.
It is the proposal fixture, which approves a release whenever every
supplied check passes.
"""

# An approved follow-up prompt you could send, using synthetic data
# only. 1 to 3 sentences.
FOLLOW_UP_PROMPT = """
Using only the synthetic checks dictionaries in this file, list inputs
for which proposal returns True although unit, restore or license is
missing or not exactly True. Explain each case in one sentence. Do not
edit files, run commands or contact any service.
"""

# Two findings about the proposal, one sentence each.
FINDINGS = [
    "An empty dictionary, or one missing restore or license, is accepted "
    "because all() of the remaining values is True.",
    "A truthy value that is not the Boolean True, such as license=1 or "
    "\"yes\", counts as a pass.",
]

# Your repair in plain words. 1 to 3 sentences.
REPAIR = """
ready_for_review first requires unit, restore and license to be present,
then requires every value, extras included, to be the Boolean True using
is True. It only reads the dictionary and returns a Boolean.
"""

# Compare repairing it yourself with letting an agent edit the file,
# including permissions and cost. 2 to 4 sentences.
MANUAL_VS_AGENT = """
A manual repair keeps the change small and lets me read every line, but
it costs my own time. An agent edit could be faster, but it would need
write permission to the file and possibly a shell to run tests, and
every change it makes still needs the same review and tests. For a
three-line decision function the manual repair is cheaper and safer.
"""

# The restore test has failed and license provenance is unknown.
# Release decision: "ready for review" or "hold"?
RELEASE_DECISION = "hold"

# Blockers, assumptions, owners, mitigations, who approves and when you
# escalate. 3 to 6 sentences.
ESCALATION = """
The blockers are the failed restore test and the unknown license
provenance. I assume the unit result is current and the synthetic checks
match the real proposal. The developer owns fixing and rerunning the
restore test, and the licensing contact owns confirming provenance. As a
mitigation the current release stays in place and nothing is merged.
Only the release lead can approve deployment, and I escalate to the
release lead if either blocker is still open before the planned date.
"""

# A technical update for the team. 2 to 5 sentences.
TECH_UPDATE = """
ready_for_review now requires unit, restore and license and accepts only
the Boolean True, and my tests show that both proposal counterexamples
are rejected. The release is on hold because the restore test fails and
license provenance is unknown. Next steps are to fix and rerun the
restore test, confirm the license, and then ask the release lead for a
review.
"""

# A separate short note for desk staff, in plain words.
# 1 to 3 sentences.
DESK_NOTE = """
Nothing changes at the desk today. The update is paused while two checks
are finished, and we will tell you before anything new goes live.
"""


if __name__ == "__main__":
    unittest.main()

# /40 · decision function 10, counterexamples and tests 12, AI review 8,
# release decision and escalation 6, audience-specific updates 4.
