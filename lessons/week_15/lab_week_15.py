"""Pack 15 lab · Meridian display labels
Saturday Mar 27, 2027 · Flexible 60–90 minutes, open-book
Submit submissions/lab_week_15/lab_week_15.py including your trace,
test results and a short explanation in comments. Use fictional data.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_15/lab_week_15.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO.
#      Your trace, test results and explanation go in the ANSWER spaces,
#      which are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_15/check_lab_week_15.py
#      It runs your copy and your tests and lists each part as done,
#      fix or to do.
#   4. Submit when nothing is left to fix or to do.

from functools import wraps
import unittest


def label(code, *, branch="Lake"):
    """Render one shelf label."""
    if code == "":
        raise ValueError("empty")
    return f"{branch}/{code}"


# =====================================================================
# PARTS 1 AND 2 · TWO DECORATOR FACTORIES (35 min)


def tag(mark):
    # TODO YOUR CODE, Part 1 (20 min): build a decorator factory. For a
    # text result s, return mark + "[" + s + "]". Pass every argument
    # through, call the wrapped function once, preserve metadata and
    # propagate errors.
    # Example with mark "A" and result "Map" gives "A[Map]".
    raise NotImplementedError


def record(events):
    # TODO YOUR CODE, Part 2 (15 min): build a second factory. Append
    # ("try", function name) before calling and ("ok", result) only on
    # success. Return the exact result object. Preserve metadata and
    # forward all arguments. Do not catch failures. Each configured
    # recorder uses its supplied list.
    raise NotImplementedError


# =====================================================================
# PART 3 · TWO ORDERS (10 min)
# Create two versions of label without changing the original. Use mark
# "Desk". In outside, record surrounds tag. In inside, tag surrounds
# record. Use the two lists below.
out_log = []
in_log = []
# TODO YOUR CODE: define outside and inside below this line.


# Call each version once with "K" (a success) and once with "" (a
# failure, so catch the ValueError).
# TODO ANSWER: predict each list BEFORE running, then copy what it held
# AFTER the two calls, for example [("try", "label"), ...].
PREDICTED_OUT_LOG = []
PREDICTED_IN_LOG = []
OBSERVED_OUT_LOG = []
OBSERVED_IN_LOG = []

# How does changing the order affect what the logs record? 1 to 3 sentences.
ORDER_EFFECT = """

"""


# =====================================================================
# PART 4 · TESTS (15–45 min)


class DisplayTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_pending with at least five tests that
    # use fresh lists. Cover both orders, default and keyword override,
    # repeated calls, exceptions, metadata, exactly one original call and
    # identity for a non-string result under record alone.
    # Run them with:  python3 lab_week_15.py -v
    def test_pending(self):
        self.fail("Write display tests")


TESTS_RUN = ...   # TODO ANSWER: the number in "Ran N tests"


if __name__ == "__main__":
    unittest.main()

# /40 · tag 8, record 10, forwarding and metadata 6, both orders 6,
# test coverage 8, trace explanation and evidence 2.
