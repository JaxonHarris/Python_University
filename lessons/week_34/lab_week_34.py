"""Pack 34 lab · Meridian queue limits
Saturday Aug 21, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_34.py with tests, results and a decision note in comments.

Use synthetic lists of strings. Each character is a unique request ID.
One worker completes the oldest waiting request at the start of each tick,
if possible. Admit arrivals in listed order up to the waiting limit.
Reject excess arrivals immediately. Start empty and stop with the last
given tick. Limit is a nonnegative integer. Do not change the inputs.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_34/lab_week_34.py and
#      work only in that copy.
#   2. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_34/check_lab_week_34.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

from collections import deque
import unittest

BURST = ["ABC", "D", "", "", ""]


# =====================================================================
# PART 1 · THE QUEUE (20–30 min)


def simulate(batches, limit):
    # TODO YOUR CODE: Return (completed, rejected, pending).
    # completed lists (ID, ticks_waited) pairs in departure order.
    # rejected and pending list IDs in rejection and FIFO order respectively.
    # Example ["AB", "C"] at limit 1 gives ([("A", 1)], ["B"], ["C"]).
    raise NotImplementedError


# =====================================================================
# PART 2 · YOUR TESTS (25–35 min)


class QueueTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_queue with at least three test
    # methods. Test zero space, exact fit, a full line receiving
    # arrivals after service, multiple ticks of waiting, surviving
    # pending work, no arrivals and conservation of IDs. Check BURST at
    # 1 and 3.
    # Run them with:  python3 lab_week_34.py -v
    def test_queue(self):
        self.fail("Check order as well as counts")


# =====================================================================
# PART 3 · RESULTS AND DECISION NOTE (15–25 min)


# TODO ANSWER: run python3 lab_week_34.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# What simulate(BURST, 1) returned.
BURST_AT_1 = ...

# What simulate(BURST, 3) returned.
BURST_AT_3 = ...

# Can either limit accept everyone with no wait above two ticks?
# True or False.
EITHER_MEETS_BOTH = ...

# In 100 words or fewer, report both limits for BURST to the director.
# Compare rejected counts and maximum completed waits, then propose one
# change to investigate without promising it will succeed.
DIRECTOR_NOTE = """

"""


if __name__ == "__main__":
    unittest.main()
