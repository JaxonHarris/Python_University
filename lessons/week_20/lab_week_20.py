"""Pack 20 lab · Meridian stock updates
Saturday May 1, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_20.py as the Pack 20 lab with test results in comments.
Use an in-memory simulation of PUT /stock/7. No network or real records.

Assume text is a small synthetic string accepted or rejected by the
standard JSON decoder, with unique object keys. stock is an ordinary
dictionary holding one current count under "available". log is a Python
logger supplied by the caller. Use no file handlers or global configuration.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_20/lab_week_20.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_20/check_lab_week_20.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import json
import logging
import unittest


# =====================================================================
# PART 1 · READ THE COUNT (15 min)


def read_count(text):
    # TODO YOUR CODE: Decode text. Allow JSONDecodeError to propagate.
    # Require exactly {"available": n} with integer n from 0 to 50.
    # Reject booleans and floats. Raise ValueError for any contract
    # violation. Return the validated integer.
    raise NotImplementedError


# =====================================================================
# PART 2 · THE PUT HANDLER (20 min)


def put_stock(text, stock, log):
    # TODO YOUR CODE: Return (status, None). Use 400 for JSONDecodeError,
    # 422 for other validation errors and 204 for success. Remember that
    # JSONDecodeError inherits from ValueError. Change stock only on
    # success. Log one event per call, INFO on success and WARNING on
    # either rejection. Use the exact message "stock N" where N is the
    # integer status. Never log text or counts. Do not change log settings.
    # Example with initial count 8 and '{"available":0}' gives (204, None),
    # sets the count to 0 and records "stock 204" at INFO.
    raise NotImplementedError


# =====================================================================
# PART 3 · YOUR TESTS (25–55 min)


class StockTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_pending with at least five test
    # methods. Set up fresh stock and a named logger per test. Use
    # assertLogs to check exact message, severity and number of records.
    # Test 0, 50, repeated updates, malformed JSON, wrong shape, extra
    # keys, negatives, 51, true, a float and a quoted number. Verify an
    # invalid update preserves a preceding success.
    # Run them with:  python3 lab_week_20.py -v
    def test_pending(self):
        self.fail("Write stock tests")


# =====================================================================
# PART 4 · EVIDENCE AND EXPLANATION (5–10 min)


# TODO ANSWER: run python3 lab_week_20.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# Why does the order of the except clauses in put_stock matter?
# 1 to 3 sentences.
EXCEPTION_ORDER = """

"""

# Why can assertLogs alone not test a custom formatter?
# 1 to 3 sentences.
FORMATTER_LIMIT = """

"""


if __name__ == "__main__":
    unittest.main()

# /40 · parsing and contract 10, status and state 10, event discipline 8,
# assertions and boundary cases 10, evidence and explanation 2.
