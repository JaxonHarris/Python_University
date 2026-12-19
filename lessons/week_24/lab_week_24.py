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


def summarize(rows, requests):
    # TODO (20 min) Read rows once to build an index, then answer the
    # requests. Do not sort or deduplicate the request sequence.
    raise NotImplementedError


class SummaryTests(unittest.TestCase):
    # TODO (20 min) Include a smallest failing fixture for original,
    # repeated requests, interleaved deliveries, a missing branch,
    # a zero delivery, both empty cases and input preservation.
    def test_pending(self):
        self.fail("Write your tests")


# TODO (10 min) Sketch a conditional breakpoint for the faulty update.
# Record the first wrong transition in the smallest failing case and
# the change that fixes it. Describe a regression test independent of
# the observed faulty output.
#
# TODO (15 min) Interpret this separate synthetic baseline for 240
# requests and 800 rows. Each request calls scan once. No recursion.
# Function      Calls    Internal ms    Cumulative ms
# report            1              6              102
# scan            240             84               96
# format          240             12               12
# Call chain is report -> scan -> format. Explain the actual report
# duration, which work to target first, and the original number of row
# visits versus index construction visits. Account for request lookups.
#
# TODO (10 min) Traced live memory after equal batches at the same point
# was 12, 24, 24 KiB for the index and 8, 16, 24 KiB for saved reports.
# Explain one alternative to a leak and plan a follow-up experiment.
# Recommend a change, an outcome check and a cost measure. Treat all
# measurements above as invented examples, not results of your code.

if __name__ == "__main__":
    unittest.main()
