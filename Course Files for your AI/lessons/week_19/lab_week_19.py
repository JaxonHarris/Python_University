"""Pack 19 lab · Shelf helper review
Flexible 60–90 minutes, open-book
Use only small fixed samples. Never execute or import the source strings
below.
"""
# HOW TO DO THIS LAB
#   1. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   2. Click Check my lab as often as you like. It runs hidden checks
#      on your functions, runs your own tests and lists each part as
#      done, fix or to do.
#   3. Submit when nothing is left to fix or to do.

import ast
import unittest


SAMPLE = (
    'def reserve():\n'
    '    return 1\n'
    'def _draft():\n'
    '    return 0\n'
)


# =====================================================================
# PART 1 · THE STATIC CHECK (20 min)


def findings(source):
    # TODO YOUR CODE: Parse source with ast.parse. Return a list of
    # (lineno, name) pairs in source order for public top-level ordinary
    # functions with a missing or blank docstring. Public means the name
    # does not start with "_". Exclude methods and nested functions.
    # Propagate SyntaxError. SAMPLE should give [(1, "reserve")].
    raise NotImplementedError


# =====================================================================
# PART 2 · THE SHELF CONTRACT (15 min)


def shelf_size(count):
    # TODO YOUR CODE: Implement this contract. Assume an integer count.
    # Raise ValueError below zero. Start at "small". At 5 or above set
    # size to "medium". At 10 or above set size to "large". Use three
    # separate if statements and one final return. Document the function.
    raise NotImplementedError


# =====================================================================
# PART 3 · YOUR TESTS (25–55 min)


class ReviewTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_pending with at least five test
    # methods. Check multiple findings, private helpers, valid and blank
    # docstrings, class methods, nested functions, empty source and
    # malformed syntax. Check shelf_size below zero, at zero and
    # immediately below, on and above each size threshold.
    # Click Run tests to run them.
    def test_pending(self):
        self.fail("Write review tests")


# =====================================================================
# PART 4 · REVIEW NOTES (15 min)


# TODO ANSWER: click Run tests and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# Decision table for shelf_size. For each count, mark the three
# decisions (below zero, at least 5, at least 10) as True, False or
# "skipped" when the line is never reached, then the result:
# "small", "medium", "large" or "ValueError". The first row is
# done for you.
DECISION_TABLE = {
    -1: (True, "skipped", "skipped", "ValueError"),
    0: ...,
    4: ...,
    5: ...,
    9: ...,
    10: ...,
    11: ...,
}

# Change >= 10 to > 10 for a moment and run your tests. Which count's
# assertion failed? Put the original back afterwards.
CHANGED_FAILS_AT = ...

# Which of your tests failed with the changed comparison, and what did
# it report? 1 to 2 sentences.
CHANGED_REPORT = """

"""

# One limitation of the static docstring check. 1 to 2 sentences.
STATIC_LIMIT = """

"""

# One limitation of decision coverage. 1 to 2 sentences.
COVERAGE_LIMIT = """

"""

# One limitation of checking a single changed comparison.
# 1 to 2 sentences.
CHANGED_LIMIT = """

"""


if __name__ == "__main__":
    unittest.main()

# /40 · static rule and scope 10, shelf behavior and documentation 8,
# test quality 10, decision table 6, changed comparison and reasoning 6.
