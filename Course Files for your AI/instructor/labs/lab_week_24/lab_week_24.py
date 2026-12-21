# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 24 lab · Meridian summary diagnosis
Saturday Jun 5, 2027 before the quiz · Flexible 60–90 minutes, open-book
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
    # YOUR CODE: Read rows once to build an index, then answer the
    # requests. Do not sort or deduplicate the request sequence.
    totals = {}
    for code, count in rows:
        totals[code] = totals.get(code, 0) + count
    return [totals.get(code, 0) for code in requests]


# =====================================================================
# PART 2 · YOUR TESTS (20 min)


class SummaryTests(unittest.TestCase):
    # YOUR CODE: replace test_pending with at least five test
    # methods. Include a smallest failing fixture for original, repeated
    # requests, interleaved deliveries, a missing branch, a zero
    # delivery, both empty cases and input preservation.
    # Run them with:  python3 lab_week_24.py -v
    def test_repeat(self):
        rows = [("W", 1), ("W", 2)]
        self.assertEqual(original(rows, ["W"]), [2])
        self.assertEqual(summarize(rows, ["W"]), [3])

    def test_order(self):
        rows = [("W", 2), ("E", 7), ("W", 3)]
        requests = ["W", "N", "W", "E"]
        before = rows.copy(), requests.copy()
        self.assertEqual(summarize(rows, requests), [5, 0, 5, 7])
        self.assertEqual((rows, requests), before)

    def test_zero(self):
        self.assertEqual(summarize([("A", 4), ("A", 0)], ["A"]), [4])

    def test_empty(self):
        self.assertEqual(summarize([], ["N"]), [0])
        self.assertEqual(summarize([("B", 1)], []), [])
        self.assertEqual(summarize([], []), [])

    def test_once(self):
        class Tracked(list):
            passes = 0
            def __iter__(self):
                self.passes += 1
                return super().__iter__()
        rows = Tracked([("W", 2), ("W", 1)])
        self.assertEqual(summarize(rows, ["W", "E", "W"]), [3, 0, 3])
        self.assertEqual(rows.passes, 1)


# =====================================================================
# PART 3 · THE LOST UPDATE (10 min)


# ANSWER: run python3 lab_week_24.py -v and record what you saw.
TESTS_RUN = 5   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# A conditional breakpoint for the faulty update: the line and the
# condition. 1 to 2 sentences.
BREAKPOINT = """
Break on the line total = count in original with the condition code ==
branch and total != 0. It stops only when an earlier delivery for the
same branch is about to be overwritten.
"""

# The smallest failing case for original, as (rows, requests),
# for example ([("A", 1)], ["A"]).
SMALLEST_FAILING = ([("W", 1), ("W", 2)], ["W"])

# The first wrong transition in that case. 1 to 2 sentences.
FIRST_WRONG = """
With rows [("W", 1), ("W", 2)] and request W, total becomes 1 at the
first row and then 2 at the second row, when it should become 3. The
second assignment throws the first delivery away.
"""

# The change that fixes it. 1 to 2 sentences.
THE_FIX = """
Add each matching count to the running total, total += count, instead of
replacing it. summarize goes further and builds all totals in one pass.
"""

# A regression test whose expected value does not come from the
# faulty output. 1 to 3 sentences.
REGRESSION_TEST = """
Assert that summarize([("W", 1), ("W", 2)], ["W"]) equals [3], where 3
comes from adding the two deliveries by hand, not from running either
function.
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

# ANSWER: fill in each space below.

# The actual duration of report in milliseconds.
REPORT_MS = 102

# Row visits made by the original approach (one scan per request).
ORIGINAL_ROW_VISITS = 192_000

# Row visits needed to build the index once.
INDEX_ROW_VISITS = 800

# Dictionary lookups needed to answer the requests.
REQUEST_LOOKUPS = 240

# Explain the duration and which work to target first.
# 2 to 4 sentences.
PROFILE_NOTES = """
The report takes 102 ms: its cumulative time includes 6 ms of its own
work, 84 ms inside scan and 12 ms in format. Scan's own 84 ms is by far
the largest share, so the repeated row scanning is the work to target
first. The index replaces 192,000 row visits with 800 visits plus 240
dictionary lookups.
"""


# =====================================================================
# PART 5 · MEMORY AND RECOMMENDATION (10 min)


# Traced live memory after equal batches at the same point was 12, 24,
# 24 KiB for the index and 8, 16, 24 KiB for saved reports. Treat these
# measurements as invented examples, not results of your code.

# ANSWER: fill in each space below.

# One alternative to a leak, and a follow-up experiment.
# 3 to 6 sentences.
MEMORY_NOTES = """
The index grew from 12 to 24 KiB and then stayed flat, which fits a
structure that is full once every branch has appeared. Saved reports
grew by 8 KiB per batch, which could be intended retention because the
program keeps every report, not a leak. As a follow-up, run more equal
batches with saved reports capped or cleared and compare tracemalloc
snapshots at the same point. Growth that continues after clearing would
point to a real leak.
"""

# Recommend a change, an outcome check and a cost measure.
# 2 to 4 sentences.
RECOMMENDATION = """
Replace original with summarize, which builds the index once. The
outcome check is the regression suite, including the repeated delivery
case and the supplied fixture. The cost measure is row visits per
report, 800 instead of 192,000, or profiled time for the same batch.
"""


if __name__ == "__main__":
    unittest.main()
