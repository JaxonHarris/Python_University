# HW-010 | First and last scans | Tue Jan 19, 2027 by 11:59 p.m. CT
# Open-book, 30 minutes. Use a copy and keep scan order unchanged.
# Inputs are synthetic integer IDs. One probe inspects one list position.
scans = [42, 17, 42, 8, 23]


def first_scan(ids, target):
    # TODO 1 (7 min) Scan from left to right. Return (index, probes)
    # immediately on the first match. Use -1 for the index on a miss.
    # Do not use list.index, membership shortcuts or sorting.
    return None


def last_scan(ids, target):
    # TODO 2 (8 min) Scan from left to right through every position.
    # Remember the most recent match. Return (index, probes) using the
    # same missing index rule. Keep count even after an earlier match.
    return None


# TODO 3 (10 min) Call both functions for 42, 23 and 99 in the seed
# list and for 42 in an empty list. Print a labeled pair for each call.
# Record predictions and actual results as comments. Verify that a hit
# at index zero is reported correctly and a miss never reads ids[-1].
#
# TODO 4 (5 min) Explain which search can stop early and why. State a
# worst-case probe count for each on a list of length n.
# Credit /20: first search 6, last search 6, four comparisons 4,
# early termination and growth reasoning 4.
# Submit your copy as submissions/hw_010/hw_010.py.
