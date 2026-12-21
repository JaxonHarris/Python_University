# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 27 lab · Meridian delivery runs
Saturday Jul 3, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_27.py with tests, observed results and decision notes.

Use only fictional rows (branch, count) with uppercase branch strings
and nonnegative integer counts. Each batch may be a one-pass iterator.
A run continues across a batch boundary if adjacent branch codes match.
Do not sort deliveries. Never mutate source lists. Assume valid inputs.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_27/lab_week_27.py and
#      work only in that copy.
#   2. Do Parts 1 to 5 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_27/check_lab_week_27.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

from functools import lru_cache
from itertools import chain, groupby
from operator import itemgetter
import unittest

BATCHES = [[("W", 2), ("E", 1)], [], [("E", 3), ("W", 0)]]
# Expected runs in order: [("W", 2), ("E", 4), ("W", 0)].


# =====================================================================
# PART 1 · DELIVERY RUNS (20 min)


def runs(batches):
    # YOUR CODE: Yield one (branch, sum) pair per consecutive run.
    # Use chain.from_iterable and groupby. Consume each group immediately.
    # Avoid building a list of all input records. Reading one record ahead
    # to establish the end of a run is fine.
    for code, group in groupby(chain.from_iterable(batches), key=itemgetter(0)):
        yield code, sum(count for _, count in group)


# =====================================================================
# PART 2 · THE LABELER (15 min)


def make_labeler(builds):
    # YOUR CODE: Return a new lru_cache-wrapped function with capacity
    # two. It takes (branch, revision), both strings passed positionally.
    # Return the string "branch@revision", for example "W@r1". On actual
    # computation append (branch, revision) to the supplied builds list.
    # Each labeler should start empty. Never cache the runs iterator.
    @lru_cache(maxsize=2)
    def label(branch, revision):
        builds.append((branch, revision))
        return f"{branch}@{revision}"
    return label


# =====================================================================
# PART 3 · THE REPORT (10 min)


def report(batches, revision, label):
    # YOUR CODE: Return a list of pairs (label text, run total) using
    # your runs generator and the supplied labeler. Preserve run order.
    # BATCHES above at r1 starts with ("W@r1", 2).
    return [(label(code, revision), n) for code, n in runs(batches)]


# =====================================================================
# PART 4 · YOUR TESTS (20 min)


class DeliveryTests(unittest.TestCase):
    # YOUR CODE: replace test_pending with at least five test
    # methods. Cover the sample, empty input, one-pass batches, repeated
    # keys, revision changes, eviction and independent caches. Check
    # actual build events, cache_info and cache_clear.
    # Run them with:  python3 lab_week_27.py -v
    def test_report(self):
        rows = [[("W", 2), ("E", 1)], [], [("E", 3), ("W", 0)]]
        original = [batch.copy() for batch in rows]
        events = []
        label = make_labeler(events)
        self.assertEqual(report(rows, "r1", label),
                         [("W@r1", 2), ("E@r1", 4), ("W@r1", 0)])
        self.assertEqual(rows, original)
        self.assertEqual(events, [("W", "r1"), ("E", "r1")])

    def test_once(self):
        batches = (iter(b) for b in [[("A", 3)], [("A", 4)], [("B", 2)]])
        self.assertEqual(list(runs(batches)), [("A", 7), ("B", 2)])
        self.assertEqual(list(runs([[], []])), [])
        self.assertEqual(list(runs([])), [])

    def test_stream(self):
        def source():
            yield ("A", 4)
            yield ("B", 2)
            raise AssertionError("eager read")
        stream = runs([source()])
        self.assertEqual(next(stream), ("A", 4))
        stream.close()

    def test_eviction(self):
        events = []
        label = make_labeler(events)
        keys = [("W", "r1"), ("E", "r1"), ("W", "r1"), ("W", "r2"), ("E", "r1")]
        self.assertEqual([label(*key) for key in keys],
                         ["W@r1", "E@r1", "W@r1", "W@r2", "E@r1"])
        self.assertEqual(events, [keys[0], keys[1], keys[3], keys[4]])
        self.assertEqual(tuple(label.cache_info()), (1, 4, 2, 2))
        label.cache_clear()
        self.assertEqual(label.cache_info().currsize, 0)
        label("W", "r2")
        self.assertEqual(len(events), 5)

    def test_independent(self):
        a, b = [], []
        first, second = make_labeler(a), make_labeler(b)
        first("X", "r1")
        self.assertEqual(b, [])
        second("X", "r1")
        self.assertEqual(a, [("X", "r1")])
        self.assertEqual(b, a)


# =====================================================================
# PART 5 · DECISION NOTES (10 min)


# ANSWER: run python3 lab_week_27.py -v and record what you saw.
TESTS_RUN = 5   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# When would sorting change the report's meaning? 1 to 3 sentences.
SORTING = """
A run is a group of consecutive deliveries, so sorting would merge the
two separate W runs into one W total of 2. The report would then lose
the order in which deliveries happened and show one run where there were
two.
"""

# Trace W@r1, E@r1, W@r1, W@r2, E@r1 with a two-entry cache: mark each
# call "hit" or "miss".
CACHE_TRACE = [
    ("W", "r1", "miss"),
    ("E", "r1", "miss"),
    ("W", "r1", "hit"),
    ("W", "r2", "miss"),
    ("E", "r1", "miss"),
]

# label.cache_info() after that trace, as (hits, misses, maxsize,
# currsize).
CACHE_INFO = (1, 4, 2, 2)

# Contrast retaining labels with caching a generator. 2 to 3 sentences.
LABELS_VS_GENERATOR = """
Cached labels are small finished strings, and the same arguments always
give the same label, so reusing them is safe. A generator is a one-pass
iterator with its own position; caching it would hand the same, possibly
exhausted, iterator to the next caller, whose report would silently come
out empty.
"""

# One memory trade. 1 to 2 sentences.
MEMORY_TRADE = """
A larger cache rebuilds fewer labels but keeps more strings alive.
maxsize two bounds memory at the price of extra builds, as the trace
shows four builds for five calls.
"""


if __name__ == "__main__":
    unittest.main()
