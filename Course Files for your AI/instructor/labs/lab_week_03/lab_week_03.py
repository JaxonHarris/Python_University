# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
# Week 3 lab | Meridian Utilities alert scanner
# Saturday, Jan 9, 2027 | 60–90 minutes, flexible, open-book | Before the Week 3 quiz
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
# ANSWER: for each entry, in order, replace ... with "prints",
# "skipped" or "not reached".

TRACE = [
    "prints",       # ok ana
    "skipped",      # warn ben
    "prints",       # ok kai
    "prints",       # ok ben
    "prints",       # crit cy
    "not reached",  # ok ana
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
# YOUR CODE: write the loop below this line.
for entry in log:
    level, user = entry.split()
    scanned += 1
    if level == "warn":
        skipped += 1
        continue
    if level == "crit":
        print("STOP:", user)
        break
    print(user, privileges.get(user, "no access"))


# =====================================================================
# PART 3 · TOTALS (10–15 min)
# After the loop, print these two lines even if the log was empty or the
# scan stopped early. Replace N with the actual counts.
#   Scanned: N
#   Skipped: N
# YOUR CODE: write the two print lines below this line.
print("Scanned:", scanned)
print("Skipped:", skipped)


# =====================================================================
# PART 4 · TEST OTHER LOGS (20–35 min)
# Compare your output with your trace. Then temporarily replace log
# with each list below, one at a time, and run again:
#   ["crit ana", "ok ben"]
#   ["warn ana", "ok kai", "ok cy"]
#   []
# Restore the original log afterwards and confirm the last entry stays
# unprocessed.
# ANSWER: write your predictions BEFORE each run and what the run
# printed AFTER it, as (scanned, skipped) pairs, for example (2, 1).

PREDICTED = {
    "crit ana, ok ben": (1, 0),
    "warn ana, ok kai, ok cy": (3, 1),
    "empty log": (0, 0),
}
OBSERVED = {
    "crit ana, ok ben": (1, 0),
    "warn ana, ok kai, ok cy": (3, 1),
    "empty log": (0, 0),
}

# Explain why a warning and a critical entry affect later rows
# differently (2 to 4 sentences).
WARN_VS_CRIT = """
A warning uses continue, which ends only the current pass, so the loop
still reaches every later entry. A critical entry uses break, which
leaves the loop at once, so later entries are never counted or printed.
That is why the sample's final ok ana is never reached, while kai and
cy still print after the warning in the second test log.
"""


# Credit /40: control flow 15, lookups 10, totals 10, trace and
# explanation 5.
# Submit your finished copy as submissions/lab_week_03/lab_week_03.py.
