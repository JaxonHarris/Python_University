# Pack 5 lab | Meridian Library inventory reconciliation
# Sat Jan 16, 2027 before the quiz | Flexible 60–90 minutes, open-book
#
# The closing shift needs a report for ONE branch. A repeated scan is
# an extra event, not a new book. Work on a copy. All data is synthetic.
# The expected set belongs to North. All rows are valid (book, branch)
# tuples. A scan at South does not count as a return at North.
expected = {"P4", "P9", "P2", "P5"}
log = [("P9", "North"), ("P2", "South"), ("P9", "North"),
       ("Q1", "North"), ("P4", "North"), ("Q1", "North")]
late_scan = ("P5", "North")

# TODO 1 (10–15 min) Draw a trace table in comments. For each original
# event, predict whether it is ignored, a first scan or a repeat at North.
# Keep an independent outer-list snapshot before adding the late scan
# to a working list. Leave log and expected unchanged.


def reconcile(rows, branch, expected_ids):
    # TODO 2 (20–30 min) Replace this placeholder. Unpack each row.
    # For this branch, collect a list of all scanned IDs in order and
    # a set of unique IDs. A repeat is every occurrence after the first,
    # even for an unexpected ID. Track each repeat in arrival order.
    #
    # TODO 3 (10–15 min) Return a dictionary with these exact fields:
    # "events"      number of scans at this branch, including repeats
    # "repeats"     list of repeated IDs, one per extra occurrence
    # "matched"     set of expected IDs observed
    # "missing"     set of expected IDs absent
    # "unexpected"  set of observed IDs outside expected_ids
    # Use intersection and both directions of difference.
    return {}


# TODO 4 (10–15 min) Print a clearly labeled report before and after the
# late scan. Compare the sets by membership, not by printed order.
# Which discrepancy changed? Why didn't the count of repeats change?
#
# TODO 5 (10–15 min) Add predictions and observations as comments.
# - Try no scans. Which field should still describe the expected books?
# - Try three identical scans at North with just that book expected.
# - Move the late scan to South. How should North's report change?
# Verify matched and missing together account for every expected ID.
# Restore the seed data. Write a two-sentence handoff for the next shift
# distinguishing a scanner problem worth investigating from a missing book.
#
# Credit /40: snapshot and branch selection 8, ordered repeats and event
# count 8, set comparisons 12, labeled reports 4, checks and handoff 8.
# Submit the finished copy as submissions/lab_week_05/lab_week_05.py.
