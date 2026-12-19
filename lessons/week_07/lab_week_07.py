# Pack 7 | Catalog lookup study | Sat Jan 30, 2027 before the quiz
# 60–90 minutes, flexible, open-book. Work in a separate copy.
# Meridian Library is deciding how to search its synthetic catalog.
# Use increasing, unique integer IDs. Compare the SAME catalog and
# target for both searches. One probe is one inspected position.
sizes = [7, 15, 31]


def linear(ids, target):
    # TODO 1 (10–15 min) Return (index, probes) using a forward scan.
    # Stop at the first match. Record -1 for an absent index.
    return None


def binary(ids, target):
    # TODO 2 (15–20 min) Return the same pair using inclusive bounds,
    # the lower middle index and strictly shrinking candidate intervals.
    # Read the middle ID once per pass and count that pass as one probe.
    # Do not sort, slice, validate or use built-in searches in this function.
    return None


# TODO 3 (15–20 min) For each n, build a list containing 1 through n
# inclusive. Try four targets: 1, (n + 1) // 2, n and n + 1.
# Print a table of 12 rows with these headings:
# size | target | linear index | binary index | linear probes | binary probes
# Use your functions for every result. Flag any disagreement in index.
# A disagreement in probe counts is expected on some rows.
#
# TODO 4 (10–15 min) Check an empty list, a one-item hit and a one-item
# miss. Record predicted and observed pairs in comments. Draw the binary
# trace for a missing 6 in [2, 4, 8, 10]. Show low, high and mid per pass.
# If a loop repeats its bounds, interrupt the run and inspect the update.
#
# TODO 5 (10–20 min) Write a 70–110 word memo in comments. Recommend a
# method for one search on a short arrival log and another for repeated
# lookups on a verified sorted catalog. Cite two measured probe counts,
# describe the growth you observed and name one cost your study omits.
# No time measurements or real borrower data are required.
#
# Credit /40: two searches 16, comparison table 8, edge checks and
# trace 8, evidence-based recommendation and limitations 8.
# Submit your finished copy and a text copy of the printed table together
# as the Pack 7 lab.
