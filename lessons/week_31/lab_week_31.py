"""Pack 31 lab · Branch availability service
Saturday Jul 31, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_31.py with tests, results and a decision note in comments.

Use in-memory fixtures only. A trusted directory supplies a branch code.
read(code) returns a dict or raises TimeoutError. The required free field
must be an exact nonnegative integer. Other fields can change at any time.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_31/lab_week_31.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_31/check_lab_week_31.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest
from unittest.mock import Mock

SAMPLE = {"free": 2, "note": "staff planning"}


# =====================================================================
# PART 1 · THE RULE (10 min)


def classify(row):
    # TODO YOUR CODE: Pure rule. Return "space" for a positive count,
    # "full" for zero, "unknown" for missing or invalid counts.
    raise NotImplementedError


# =====================================================================
# PART 2 · THE DISPLAY (15 min)


def display(code, read):
    # TODO YOUR CODE: Read once. Return a fresh dict with exactly branch
    # and state. For Bay and SAMPLE expect {"branch":"Bay", "state":"space"}.
    # On TimeoutError use "unknown". Propagate other reader exceptions.
    # Preserve inputs and keep raw data out of logs and replies.
    raise NotImplementedError


# =====================================================================
# PART 3 · YOUR TESTS (25–40 min)


class DisplayTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_display with at least three test
    # methods. Assert complete replies for positive, zero, missing,
    # negative and Boolean counts. Add an unexpected field, check input
    # preservation, simulate timeout and a different reader exception.
    # Check calls and arguments. Verify consecutive replies are
    # independent.
    # Run them with:  python3 lab_week_31.py -v
    def test_display(self):
        self.fail("Add synthetic cases")


# =====================================================================
# PART 4 · RESULTS AND DECISION NOTE (10–25 min)


# TODO ANSWER: run python3 lab_week_31.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# The state display gives for each case: "space", "full" or "unknown".
STATES = {
    "free 2": ...,
    "free 0": ...,
    "free -1": ...,
    "free True": ...,
    "no free field": ...,
    "timeout": ...,
}

# In 80 words or fewer, tell the director why the sign may say
# unknown, its cost, and a minimal diagnostic signal.
DIRECTOR_NOTE = """

"""


if __name__ == "__main__":
    unittest.main()
