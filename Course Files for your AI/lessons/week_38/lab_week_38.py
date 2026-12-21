"""Pack 38 lab · Meridian incident timeline
Saturday Sep 18, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_38.py with tests, results and a decision note in comments.

Use invented events (minute, sequence, token, event) with unique
integer sequence values. Windows are (start_minute, entries, outcomes,
bad) for five-minute intervals. Assume nonnegative counts, bad <= outcomes
and distinct final outcomes linked to eligible entries. Use lists only.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_38/lab_week_38.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_38/check_lab_week_38.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest

EVENTS = [(9, 3, "A", "timeout"), (6, 2, "B", "ok"), (5, 1, "A", "start")]
WINDOWS = [(10, 50, 50, 1), (15, 100, 100, 2)]


# =====================================================================
# PART 1 · THE TIMELINE (15–20 min)


def timeline(events, token):
    # TODO YOUR CODE: Return full matching tuples in increasing order of
    # (minute, sequence). Preserve inputs. Missing token gives [].
    raise NotImplementedError


# =====================================================================
# PART 2 · RECOVERY (20–30 min)


def recovered(change, windows):
    # TODO YOUR CODE: Expect exactly two rows already in time order.
    # Return True only if they start at change and change + 5, each
    # entry count matches its outcome count, and each has >= 50 entries
    # with <= 2 percent bad. Otherwise return False. Preserve inputs.
    # Example recovered(10, WINDOWS) should be True.
    raise NotImplementedError


# =====================================================================
# PART 3 · YOUR TESTS (15–25 min)


class IncidentTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_incident with at least three test
    # methods. Include a tie, unrelated token, missing token, empty
    # windows, one window, gap, mismatched counts, too little traffic,
    # exact limit, excess failures and input preservation.
    # Run them with:  python3 lab_week_38.py -v
    def test_incident(self):
        self.fail("Use a separate expectation for each condition")


# =====================================================================
# PART 4 · RESULTS AND UPDATE (10–15 min)


# TODO ANSWER: run python3 lab_week_38.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# What timeline(EVENTS, "A") returned.
TIMELINE_A = ...

# What recovered(10, WINDOWS) returned.
RECOVERED_AT_10 = ...

# The new reader started at minute 4. Six of 60 visitors had bad
# outcomes from minute 5 to just before 10. The lead restored the prior
# reader at 10. Using EVENTS and WINDOWS, write a 100-word update
# covering impact, action, evidence, uncertainty and a follow-up owner
# and time. Omit individual tokens and visitor details.
UPDATE = """

"""


if __name__ == "__main__":
    unittest.main()
