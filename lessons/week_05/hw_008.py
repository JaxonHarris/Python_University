# HW-008 | Meridian Library branch returns | 30 minutes, open-book
# Due Mon Jan 11, 2027 by 11:59 p.m. CT. Use a copy and synthetic data.
#
# A manager wants to preview a late scan before accepting it into the log.
# Every record is a pair in the order (book ID, branch).
records = [("R3", "West"), ("R8", "East"), ("R3", "West")]
late = ("R6", "West")


def preview(rows, extra):
    # TODO 1 (7 min) Return a new list with extra added at the end.
    # Do not change rows. Preserve every existing event in order.
    return []


def branch_ids(rows, wanted):
    # TODO 2 (8 min) Unpack each pair. Return the book IDs from the
    # requested branch in order, including any repeated scans.
    return []


def distinct_count(ids):
    # TODO 3 (5 min) Return how many different IDs appear, using a set.
    return 0


# TODO 4 (10 min) Replace the placeholder returns above. Pass the preview
# to branch_ids for West, then pass that result to distinct_count.
# Print the original records, West's list and its distinct count.
# In comments, predict then record the results for an absent branch,
# an empty starting list with one new scan, and an extra repeated scan.
# Explain how you checked that preview left its input unchanged.
#
# Credit /20: independent copy 5, correct filtering and order 5,
# distinct count 4, linked calls and evidence from three checks 6.
# Submit your completed copy as submissions/hw_008/hw_008.py.
