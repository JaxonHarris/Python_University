# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
# Pack 7 | Catalog lookup study | Sat Feb 6, 2027 before the quiz
# 60–90 minutes, flexible, open-book. Work in a separate copy.
# Meridian Library is deciding how to search its synthetic catalog.
# Use increasing, unique integer IDs. Compare the SAME catalog and
# target for both searches. One probe is one inspected position.
#
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_07/lab_week_07.py and
#      work only in that copy.
#   2. Do Parts 1 to 5 in order. Every place you type is marked TODO.
#      Answers go in the ANSWER spaces, which are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_07/check_lab_week_07.py
#      It runs your copy and lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

sizes = [7, 15, 31]


# =====================================================================
# PARTS 1 AND 2 · TWO SEARCHES (25–35 min)


def linear(ids, target):
    # YOUR CODE, Part 1 (10–15 min): return (index, probes) using a
    # forward scan. Stop at the first match. Use -1 for an absent index.
    probes = 0
    for i in range(len(ids)):
        probes += 1
        if ids[i] == target:
            return i, probes
    return -1, probes


def binary(ids, target):
    # YOUR CODE, Part 2 (15–20 min): return the same pair using
    # inclusive bounds, the lower middle index and strictly shrinking
    # candidate intervals. Read the middle ID once per pass and count
    # that pass as one probe. Do not sort, slice, validate or use
    # built-in searches in this function.
    low = 0
    high = len(ids) - 1
    probes = 0
    while low <= high:
        mid = (low + high) // 2
        value = ids[mid]
        probes += 1
        if value == target:
            return mid, probes
        if value < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, probes


# =====================================================================
# PART 3 · COMPARISON TABLE (15–20 min)
# For each n in sizes, build a list containing 1 through n inclusive.
# Try four targets: 1, (n + 1) // 2, n and n + 1. Print a table of 12
# rows under this heading:
#   size | target | linear index | binary index | linear probes | binary probes
# Use your functions for every result. Flag any disagreement in index.
# A disagreement in probe counts is expected on some rows.
# YOUR CODE: write the table loop below this line. When it works,
# save a text copy of the printed table as table.txt next to your copy.
print("size | target | linear index | binary index | linear probes | binary probes")
for n in sizes:
    ids = list(range(1, n + 1))
    for target in [1, (n + 1) // 2, n, n + 1]:
        i, a = linear(ids, target)
        j, b = binary(ids, target)
        flag = "" if i == j else "  <-- index disagreement"
        print(n, "|", target, "|", i, "|", j, "|", a, "|", b, flag)


# =====================================================================
# PART 4 · EDGE CASES AND A TRACE (10–15 min)
# Check three edge cases with both functions:
#   "empty"          ids [] and target 5
#   "one-item hit"   ids [5] and target 5
#   "one-item miss"  ids [5] and target 9
# ANSWER: write your (index, probes) prediction BEFORE running and
# the pair your functions returned AFTER.

EDGE_PREDICTED = {
    "empty": (-1, 0),
    "one-item hit": (0, 1),
    "one-item miss": (-1, 1),
}
EDGE_OBSERVED = {
    "empty": (-1, 0),
    "one-item hit": (0, 1),
    "one-item miss": (-1, 1),
}

# Trace binary for a missing 6 in [2, 4, 8, 10]. List one
# (low, high, mid) triple per pass, in order, for example (0, 3, 1).
# If a loop repeats its bounds, interrupt the run and inspect the update.
BINARY_TRACE = [(0, 3, 1), (2, 3, 2)]


# =====================================================================
# PART 5 · RECOMMENDATION MEMO (10–20 min)
# ANSWER: write a 70–110 word memo. Recommend a method for one
# search on a short arrival log and another for repeated lookups on a
# verified sorted catalog. Cite two measured probe counts, describe the
# growth you observed and name one cost your study omits. No time
# measurements or real borrower data are required.

MEMO = """
For one search of a short arrival log, use linear search: it needs no
sorting and keeps arrival positions, and a 7-item list took at most 7
probes. For repeated lookups on a verified sorted catalog, use binary
search. At 31 items linear search needed 31 probes for the last ID or a
missing one, while binary search needed only 5. Linear probes grew with
the list size, but binary probes rose by one each time the size roughly
doubled. This study omits the cost of sorting and verifying the catalog.
"""


# Credit /40: two searches 16, comparison table 8, edge checks and
# trace 8, evidence-based recommendation and limitations 8.
# Submit your finished copy and table.txt together as the Pack 7 lab.
