"""Pack 36 lab · Meridian recovery probe
Saturday Aug 28, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_36.py with tests, results and a decision note in comments.

Model one reader with ordered, sequential events. Times are nondecreasing
integer ticks. Each event is ("arrive", tick) or ("finish", tick, success)
with a Boolean outcome. Start closed. For simplicity allow only one call
in flight, even when closed. Every finish corresponds to one admitted
call. Assume valid streams. No clocks, sleeps or external services.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_36/lab_week_36.py and
#      work only in that copy.
#   2. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_36/check_lab_week_36.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest

SAMPLE = [("arrive", 0), ("finish", 1, False), ("arrive", 2),
          ("finish", 3, False), ("arrive", 7), ("arrive", 8)]


# =====================================================================
# PART 1 · THE BREAKER (25–35 min)


def decisions(events):
    # TODO YOUR CODE: Return one label per arrival. Use "normal" when
    # closed and idle. Two consecutive failures open the breaker for five
    # ticks from the second finish. Success clears the streak. Use "skip"
    # while busy or before expiry. Skips change nothing. At or after expiry
    # allow one "probe". Its success resets to closed. Its failure opens
    # for another five ticks from that finish. Preserve input events.
    # SAMPLE gives ["normal", "normal", "skip", "probe"].
    raise NotImplementedError


# =====================================================================
# PART 2 · YOUR TESTS (20–35 min)


class RecoveryTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_decisions with at least three test
    # methods. Test early and exact arrivals, two arrivals at expiry,
    # both probe outcomes, normal success between failures, a new
    # failure after recovery and preservation of the trace.
    # Run them with:  python3 lab_week_36.py -v
    def test_decisions(self):
        self.fail("Test ordered events")


# =====================================================================
# PART 3 · RESULTS AND REPORT (15–20 min)


# TODO ANSWER: run python3 lab_week_36.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# Extend SAMPLE with another arrival at tick 8, a successful finish at
# 9 and an arrival at 10. The labels decisions returns.
EXTENDED_LABELS = ...

# Skipped visitors in the extended trace.
SKIPPED = ...

# Admitted calls in the extended trace.
ADMITTED = ...

# Admitted calls still unresolved at the end.
UNRESOLVED = ...

# In 100 words or fewer, report skipped visitors, admitted calls,
# unresolved work and one limitation of the simulation. Treat skips as
# failed visitor lookups.
DIRECTOR_REPORT = """

"""


if __name__ == "__main__":
    unittest.main()
