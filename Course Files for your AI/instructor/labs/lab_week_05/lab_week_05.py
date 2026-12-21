# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
# Pack 5 lab | Meridian Library inventory reconciliation
# Sat Jan 23, 2027 before the quiz | Flexible 60–90 minutes, open-book
#
# The closing shift needs a report for ONE branch. A repeated scan is
# an extra event, not a new book. All data is synthetic.
# The expected set belongs to North. All rows are valid (book, branch)
# tuples. A scan at South does not count as a return at North.
#
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_05/lab_week_05.py and
#      work only in that copy.
#   2. Do Parts 1 to 5 in order. Every place you type is marked TODO.
#      Answers go in the ANSWER spaces, which are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_05/check_lab_week_05.py
#      It runs your copy and lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

expected = {"P4", "P9", "P2", "P5"}
log = [("P9", "North"), ("P2", "South"), ("P9", "North"),
       ("Q1", "North"), ("P4", "North"), ("Q1", "North")]
late_scan = ("P5", "North")


# =====================================================================
# PART 1 · TRACE (10–15 min)
# For each original event, predict how North's report treats it.
# ANSWER: replace each ... with "ignored", "first scan" or "repeat".

TRACE = [
    "first scan",  # ("P9", "North")
    "ignored",     # ("P2", "South")
    "repeat",      # ("P9", "North")
    "first scan",  # ("Q1", "North")
    "first scan",  # ("P4", "North")
    "repeat",      # ("Q1", "North")
]


# =====================================================================
# PARTS 2 AND 3 · RECONCILE (30–45 min)


def reconcile(rows, branch, expected_ids):
    # YOUR CODE, Part 2 (20–30 min): replace this placeholder.
    # Unpack each row. For this branch, collect a list of all scanned
    # IDs in order and a set of unique IDs. A repeat is every occurrence
    # after the first, even for an unexpected ID. Track each repeat in
    # arrival order.
    #
    # YOUR CODE, Part 3 (10–15 min): return a dictionary with
    # these exact fields:
    # "events"      number of scans at this branch, including repeats
    # "repeats"     list of repeated IDs, one per extra occurrence
    # "matched"     set of expected IDs observed
    # "missing"     set of expected IDs absent
    # "unexpected"  set of observed IDs outside expected_ids
    # Use intersection and both directions of difference.
    # Never change rows or expected_ids.
    visits = []
    seen = set()
    repeats = []
    for book, site in rows:
        if site != branch:
            continue
        visits.append(book)
        if book in seen:
            repeats.append(book)
        seen.add(book)
    return {
        "events": len(visits),
        "repeats": repeats,
        "matched": expected_ids & seen,
        "missing": expected_ids - seen,
        "unexpected": seen - expected_ids,
    }


# =====================================================================
# PART 4 · REPORT BEFORE AND AFTER (10–15 min)
# Keep an independent snapshot of the outer list before adding the late
# scan to a separate working list. Leave log and expected unchanged.
# Print a clearly labeled North report before and after the late scan,
# for example starting the lines with "Before:" and "After:". Compare
# the sets by membership, not by printed order.
# YOUR CODE: write the snapshot, working list and two reports below.
snapshot = log.copy()
working = log.copy()
working.append(late_scan)
print("Before:", reconcile(snapshot, "North", expected))
print("After:", reconcile(working, "North", expected))


# ANSWER: answer each question in 1 to 3 sentences.

# Which discrepancy changed after the late scan, and why?
WHAT_CHANGED = """
P5 moved from missing to matched, because the late scan is the first
North scan of an expected book. Events also rose from five to six.
"""
# Why didn't the list of repeats change?
WHY_REPEATS_SAME = """
P5 had never been scanned at North before, so its scan is a first scan,
not an extra occurrence. The repeats stay P9 then Q1.
"""


# =====================================================================
# PART 5 · EDGE CASES AND HANDOFF (10–20 min)
# Try each case by calling reconcile with your own small lists. Verify
# that matched and missing together account for every expected ID.
# ANSWER: record what you observed.

NO_SCANS_FIELD = "missing"   # with no scans at all, which field still lists the expected books?
THREE_SCANS_REPEATS = 2   # three identical scans at North, that book expected: how many repeats?
SOUTH_LATE_CHANGES_NORTH = False   # if the late scan were at South, would North's report change? True or False

# Two sentences for the next shift: tell apart a scanner problem worth
# investigating from a genuinely missing book.
HANDOFF = """
P9 and Q1 were each scanned twice at North, which looks like a scanner or
handling issue worth a quick look but does not mean any book is lost.
P2 has only a South scan, so treat it as missing from North until staff
confirm where it is.
"""


# Credit /40: snapshot and branch selection 8, ordered repeats and event
# count 8, set comparisons 12, labeled reports 4, checks and handoff 8.
# Submit the finished copy as submissions/lab_week_05/lab_week_05.py.
