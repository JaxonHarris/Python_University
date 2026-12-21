# Pack 7 | Catalog lookup study
# 60–90 minutes, flexible, open-book.
# Meridian Library is deciding how to search its synthetic catalog.
# Use increasing, unique integer IDs. Compare the SAME catalog and
# target for both searches. One probe is one inspected position.
#
# HOW TO DO THIS LAB
#   1. Do Parts 1 to 5 in order. Every place you type is marked TODO.
#      Answers go in the ANSWER spaces, which are ordinary Python values.
#   2. Click Check my lab as often as you like. It runs your program
#      and lists each part as done, fix or to do.
#   3. Submit when nothing is left to fix or to do.

sizes = [7, 15, 31]


# =====================================================================
# PARTS 1 AND 2 · TWO SEARCHES (25–35 min)


def linear(ids, target):
    # TODO YOUR CODE, Part 1 (10–15 min): return (index, probes) using a
    # forward scan. Stop at the first match. Use -1 for an absent index.
    return None


def binary(ids, target):
    # TODO YOUR CODE, Part 2 (15–20 min): return the same pair using
    # inclusive bounds, the lower middle index and strictly shrinking
    # candidate intervals. Read the middle ID once per pass and count
    # that pass as one probe. Do not sort, slice, validate or use
    # built-in searches in this function.
    return None


# =====================================================================
# PART 3 · COMPARISON TABLE (15–20 min)
# For each n in sizes, build a list containing 1 through n inclusive.
# Try four targets: 1, (n + 1) // 2, n and n + 1. Print a table of 12
# rows under this heading:
#   size | target | linear index | binary index | linear probes | binary probes
# Use your functions for every result. Flag any disagreement in index.
# A disagreement in probe counts is expected on some rows.
# TODO YOUR CODE: write the table loop below this line. When it works,
# click ＋ file, name the new file table.txt and paste the printed table
# into it.


# =====================================================================
# PART 4 · EDGE CASES AND A TRACE (10–15 min)
# Check three edge cases with both functions:
#   "empty"          ids [] and target 5
#   "one-item hit"   ids [5] and target 5
#   "one-item miss"  ids [5] and target 9
# TODO ANSWER: write your (index, probes) prediction BEFORE running and
# the pair your functions returned AFTER.

EDGE_PREDICTED = {
    "empty": ...,
    "one-item hit": ...,
    "one-item miss": ...,
}
EDGE_OBSERVED = {
    "empty": ...,
    "one-item hit": ...,
    "one-item miss": ...,
}

# Trace binary for a missing 6 in [2, 4, 8, 10]. List one
# (low, high, mid) triple per pass, in order, for example (0, 3, 1).
# If a loop repeats its bounds, interrupt the run and inspect the update.
BINARY_TRACE = []


# =====================================================================
# PART 5 · RECOMMENDATION MEMO (10–20 min)
# TODO ANSWER: write a 70–110 word memo. Recommend a method for one
# search on a short arrival log and another for repeated lookups on a
# verified sorted catalog. Cite two measured probe counts, describe the
# growth you observed and name one cost your study omits. No time
# measurements or real borrower data are required.

MEMO = """

"""


# Credit /40: two searches 16, comparison table 8, edge checks and
# trace 8, evidence-based recommendation and limitations 8.
# When you submit, table.txt is saved with your lab.
