# Pack 8 | Meridian Library reservation desk audit
# Sat Feb 13, 2027 before the quiz | Flexible 60–90 minutes, open-book
#
# The desk serves the longest wait first. Equal waits follow arrival
# order. Each row is (ticket, waiting days, number of books).
# All data is synthetic. Keep the original queue intact for audit.
#
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_08/lab_week_08.py and
#      work only in that copy.
#   2. Do Parts 1 to 5 in order. Every place you type is marked TODO.
#      Answers go in the ANSWER spaces, which are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_08/check_lab_week_08.py
#      It runs your copy and lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

arrivals = [("R8", 4, 2), ("Z1", 7, 3), ("A3", 7, 1),
            ("F5", 0, 4), ("C6", 4, 2)]


# =====================================================================
# PART 1 · SERVICE ORDER (10–15 min)
# TODO ANSWER: before coding, predict the service order as a list of
# ticket IDs, for example ["R8", "Z1", ...].

PREDICTED_ORDER = []

# TODO YOUR CODE: define a named key function. Record a snapshot of
# arrivals before sorting. Create a separate service view, longest wait
# first, with no ticket ID tie-breaker. Print both lists of ticket IDs
# with labels such as Arrival: and Service:.


# =====================================================================
# PARTS 2 AND 3 · TWO WAYS TO COUNT BOOKS (25–35 min)


def books_recursive(rows, n):
    # TODO YOUR CODE, Part 2 (15–20 min): return the number of BOOKS in
    # the first n service rows. Assume n is an integer from 0 through
    # len(rows). Use the same list for every recursive call. No slicing
    # or sum().
    return None


def books_loop(rows, n):
    # TODO YOUR CODE, Part 3 (10–15 min): calculate the same prefix total
    # independently using a loop. Do not call the recursive
    # implementation here.
    return None


# =====================================================================
# PART 4 · COMPARISON TABLE (15–20 min)
# For every prefix length from zero through the full queue, print n,
# both totals and whether they agree, one row per line, for example
#   2 4 4 True
# Then verify that the original list equals its snapshot and print the
# result with a label such as Preserved:. When it works, save the
# printed output as table.txt next to your copy.
# TODO YOUR CODE: write the table and the snapshot check below.

# A shared mistake can pass an agreement check, so check the first two
# nonempty prefixes by hand as well.
# TODO ANSWER: replace each ... with the number of books you worked out.
HAND_CHECK = {
    1: ...,   # books in the first service row
    2: ...,   # books in the first two service rows
}


# =====================================================================
# PART 5 · EDGE CASES AND ADVICE (10–20 min)
# Call your functions on an empty queue, one record, three tied records
# in reverse alphabetical ID order, and a queue whose last row holds
# more books than all earlier rows combined. Keep recursive trials small.
# TODO ANSWER: record what you expected and observed for each case
# (2 to 6 sentences).

EDGE_NOTES = """

"""

# Why might an operator choose the loop for a very long queue
# (1 to 3 sentences)?
LONG_QUEUE_REASON = """

"""


# Credit /40: correct stable ordering and snapshot 10, recursive 8,
# independent loop 6, complete comparison table and hand checks 8,
# edge evidence and recommendation 8.
# Submit your completed copy and the printed table (table.txt) as Pack 8 lab.
