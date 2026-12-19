# Week 3 lab | Meridian Utilities alert scanner
# Saturday, Jan 2, 2027 | 60–90 minutes, flexible, open-book | Before the Week 3 quiz
#
# A dispatcher reviews a synthetic event log up to the first critical
# alert. Show the recorded role for routine events, skip warnings and
# stop at the first critical event so the dispatcher can investigate.
# This exercise reads only the fictional data below.
#
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_03/lab_week_03.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO.
#      Answers go in the ANSWER spaces, which are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_03/check_lab_week_03.py
#      It runs your copy and lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

privileges = {"ana": "operator", "ben": "viewer", "cy": "supervisor"}
log = [
    "ok ana",
    "warn ben",
    "ok kai",
    "ok ben",
    "crit cy",
    "ok ana",
]

scanned = 0
skipped = 0


# =====================================================================
# PART 1 · TRACE (10–15 min)
# Trace the sample by hand before coding. Each entry holds a level and
# a username separated by one space.
# TODO ANSWER: for each entry, in order, replace ... with "prints",
# "skipped" or "not reached".

TRACE = [
    ...,  # ok ana
    ...,  # warn ben
    ...,  # ok kai
    ...,  # ok ben
    ...,  # crit cy
    ...,  # ok ana
]


# =====================================================================
# PART 2 · SCAN (20–25 min)
# Use a for loop and .split() to read the entries in order. Count each
# entry reached, including warnings and the critical alert. Rules:
#   warn  add 1 to skipped and use continue. Print nothing for this row.
#   crit  print STOP: followed by the username, then use break.
#   ok    use privileges.get() to find the role, with "no access" for an
#         unknown user. Print the username and role separated by one
#         space. An unknown user still gets a line and is not skipped.
# Example lines for a different log:
#   jo viewer
#   pat no access
#   STOP: lee
# TODO YOUR CODE: write the loop below this line.


# =====================================================================
# PART 3 · TOTALS (10–15 min)
# After the loop, print these two lines even if the log was empty or the
# scan stopped early. Replace N with the actual counts.
#   Scanned: N
#   Skipped: N
# TODO YOUR CODE: write the two print lines below this line.


# =====================================================================
# PART 4 · TEST OTHER LOGS (20–35 min)
# Compare your output with your trace. Then temporarily replace log
# with each list below, one at a time, and run again:
#   ["crit ana", "ok ben"]
#   ["warn ana", "ok kai", "ok cy"]
#   []
# Restore the original log afterwards and confirm the last entry stays
# unprocessed.
# TODO ANSWER: write your predictions BEFORE each run and what the run
# printed AFTER it, as (scanned, skipped) pairs, for example (2, 1).

PREDICTED = {
    "crit ana, ok ben": ...,
    "warn ana, ok kai, ok cy": ...,
    "empty log": ...,
}
OBSERVED = {
    "crit ana, ok ben": ...,
    "warn ana, ok kai, ok cy": ...,
    "empty log": ...,
}

# Explain why a warning and a critical entry affect later rows
# differently (2 to 4 sentences).
WARN_VS_CRIT = """

"""


# Credit /40: control flow 15, lookups 10, totals 10, trace and
# explanation 5.
# Submit your finished copy as submissions/lab_week_03/lab_week_03.py.
