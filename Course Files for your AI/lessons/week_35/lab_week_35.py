"""Pack 35 lab · Meridian readiness review
Flexible 60–90 minutes, open-book

Use only synthetic data. expected is a set of eligible integer IDs.
results is a dict mapping IDs to one (status, ms) tuple each. Assume
unique IDs, valid statuses and valid durations. "ok" means a correct
answer with a nonnegative integer duration. Other possible statuses are
"timeout", "rejected" and "unknown", each paired with None.
"""
# HOW TO DO THIS LAB
#   1. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   2. Click Check my lab as often as you like. It runs hidden checks
#      on your functions, runs your own tests and lists each part as
#      done, fix or to do.
#   3. Submit when nothing is left to fix or to do.

import unittest

SAMPLE = {1: ("ok", 200), 2: ("rejected", None)}


# =====================================================================
# PART 1 · THE REVIEW (20–30 min)


def review(expected, results):
    # TODO YOUR CODE: Return ("incomplete", None, None) if no eligible
    # requests or if IDs differ in either direction. Otherwise return
    # (decision, bad_count, signed_balance). Good requires "ok" within
    # 200 ms inclusive. The objective is at least 99.5 percent good.
    # Negative balance means "miss", zero means "hold", positive means
    # "ready". Preserve inputs. For {1, 2} and SAMPLE expect ("miss", 1, -1).
    raise NotImplementedError


# =====================================================================
# PART 2 · YOUR TESTS (25–40 min)


class ReviewTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_window with at least three test
    # methods. Check no traffic, swapped IDs, missing and extra results,
    # both sides of 200 ms and every failure status. Use a 400-request
    # window with zero through three failures. Verify inputs.
    # Click Run tests to run them.
    def test_window(self):
        self.fail("Write synthetic cases")


# =====================================================================
# PART 3 · RESULTS AND BRIEFING (15–20 min)


# TODO ANSWER: click Run tests and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# Of 400 eligible requests, 398 are known good, one timed out and one
# is missing. Best and worst failure counts, as (best, worst).
FAILURE_RANGE = ...

# The signed balance in each of those cases, as (best, worst).
BALANCE_RANGE = ...

# What review returns today, with the missing result left out.
TODAY_RESULT = ...

# In 100 words or fewer, brief the director: best and worst failure
# counts, possible balances, today's release decision and the next
# check. Avoid personal data.
DIRECTOR_BRIEF = """

"""


if __name__ == "__main__":
    unittest.main()
