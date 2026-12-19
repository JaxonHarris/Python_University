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
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_49/lab_week_49.py and
#      work only in that copy.
#   2. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_49/check_lab_week_49.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest

SAMPLE = {"scope": ("C", "fail"), "appeal": ("B", "pass"),
          "fallback": ("C", "pass")}


# =====================================================================
# PART 1 · THE REHEARSAL (25–35 min)


def rehearse(version, active, records):
    # TODO YOUR CODE: Return (recommendation, sorted_failures, sorted_gaps).
    # If every mandatory check passes, return "review" for human decision.
    # For a proposal with issues, use "stop" on any failure, else "hold".
    # For an active trial with issues, use "recommend_restore" only when
    # fallback has a current pass. Otherwise use "contain_and_escalate".
    # Neither performs an action. Preserve inputs. Example for C, False,
    # SAMPLE gives ("stop", ["scope"], ["appeal"]).
    raise NotImplementedError


# =====================================================================
# PART 2 · YOUR TESTS (20–35 min)


class RehearsalTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_decision with at least three test
    # methods. Check all five recommendations, stale and missing
    # fallback, simultaneous failures and gaps, unrelated checks, both
    # phases with all passing, deterministic order and preservation.
    # Run them with:  python3 lab_week_49.py -v
    def test_decision(self):
        self.fail("Test the phase and evidence together")


# =====================================================================
# PART 3 · RESULTS AND BRIEFING (15–20 min)


# TODO ANSWER: run python3 lab_week_49.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# What rehearse("C", True, SAMPLE) returned.
ACTIVE_RESULT = ...

# In 100 words or fewer, rehearse a briefing for active C with SAMPLE.
BRIEFING = """

"""

# The lead then reveals the fallback report actually covers B. What
# does rehearse("C", True, ...) return with fallback ("B", "pass")?
REVISED_RESULT = ...

# Update the advice: a reversible option, an owner and a recovery
# check, and what evidence changed the choice. 3 to 6 sentences.
UPDATED_ADVICE = """

"""


if __name__ == "__main__":
    unittest.main()
