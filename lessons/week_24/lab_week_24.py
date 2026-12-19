"""Pack 24 lab · Meridian summary diagnosis
Saturday May 29, 2027 before the quiz · Flexible 60–90 minutes, open-book
Submit lab_week_24.py with tests, observed results and a decision record
in comments. Work offline with fictional data. No real timing is required.

A row is a pair (branch code, number of returns). Codes are nonempty
strings and counts are nonnegative integers. Each row is a separate
delivery. A list of requested codes sets the exact output order and
can contain repeats. Return one total per request, using zero for an
absent branch. Preserve inputs. Assume valid lists.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_24/lab_week_24.py and
#      work only in that copy.
#   2. Do Parts 1 to 5 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_24/check_lab_week_24.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest

ROWS = [("W", 2), ("E", 5), ("W", 3)]
REQUESTS = ["W", "N", "W", "E"]
# Expected totals for this fixture: [5, 0, 5, 5].


def original(rows, requests):
    # Keep this faulty version as diagnostic evidence.
    output = []
    for code in requests:
        total = 0
        for branch, count in rows:
            if code == branch:
                total = count
        output.append(total)
    return output


# =====================================================================
# PART 1 · THE ONE-PASS SUMMARY (20 min)


def summarize(rows, requests):
    # TODO YOUR CODE: Read rows once to build an index, then answer the
    # requests. Do not sort or deduplicate the request sequence.
    raise NotImplementedError


# =====================================================================
# PART 2 · YOUR TESTS (20 min)


class SummaryTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_pending with at least five test
    # methods. Include a smallest failing fixture for original, repeated
    # requests, interleaved deliveries, a missing branch, a zero
    # delivery, both empty cases and input preservation.
    # Run them with:  python3 lab_week_24.py -v
    def test_pending(self):
        self.fail("Write your tests")


# =====================================================================
# PART 3 · THE LOST UPDATE (10 min)


# TODO ANSWER: run python3 lab_week_24.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# A conditional breakpoint for the faulty update: the line and the
# condition. 1 to 2 sentences.
BREAKPOINT = """

"""

# The smallest failing case for original, as (rows, requests),
# for example ([("A", 1)], ["A"]).
SMALLEST_FAILING = ...

# The first wrong transition in that case. 1 to 2 sentences.
FIRST_WRONG = """

"""

# The change that fixes it. 1 to 2 sentences.
THE_FIX = """

"""

# A regression test whose expected value does not come from the
# faulty output. 1 to 3 sentences.
REGRESSION_TEST = """

"""


# =====================================================================
# PART 4 · THE PROFILE (15 min)


# Interpret this separate synthetic baseline for 240 requests and 800
# rows. Each request calls scan once. No recursion.
# Function      Calls    Internal ms    Cumulative ms
# report            1              6              102
# scan            240             84               96
# format          240             12               12
# Call chain is report -> scan -> format. Account for request lookups.
# Treat these measurements as invented examples, not results of your code.

# TODO ANSWER: fill in each space below.

# The actual duration of report in milliseconds.
REPORT_MS = ...

# Row visits made by the original approach (one scan per request).
ORIGINAL_ROW_VISITS = ...

# Row visits needed to build the index once.
INDEX_ROW_VISITS = ...

# Dictionary lookups needed to answer the requests.
REQUEST_LOOKUPS = ...

# Explain the duration and which work to target first.
# 2 to 4 sentences.
PROFILE_NOTES = """

"""


# =====================================================================
# PART 5 · MEMORY AND RECOMMENDATION (10 min)


# Traced live memory after equal batches at the same point was 12, 24,
# 24 KiB for the index and 8, 16, 24 KiB for saved reports. Treat these
# measurements as invented examples, not results of your code.

# TODO ANSWER: fill in each space below.

# One alternative to a leak, and a follow-up experiment.
# 3 to 6 sentences.
MEMORY_NOTES = """

"""

# Recommend a change, an outcome check and a cost measure.
# 2 to 4 sentences.
RECOMMENDATION = """

"""


if __name__ == "__main__":
    unittest.main()
