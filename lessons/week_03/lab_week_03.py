# Week 3 lab | Meridian Utilities alert scanner
# Saturday, Jan 9, 2027 | 60–90 minutes, flexible, open-book | Before the Week 3 quiz
#
# A dispatcher reviews a synthetic event log up to the first critical
# alert. Show the recorded role for routine events, skip warnings and
# stop at the first critical event so the dispatcher can investigate.
# This exercise reads only the fictional data below. Work in a copy.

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

# TODO 1 (10–15 min) Trace the sample by hand. Each entry contains a
# level and a username separated by one space. Add a comment for each
# entry predicting whether it prints, is skipped or is never reached.

# TODO 2 (20–25 min) Use a for loop and .split() to read entries in order.
# Count each entry reached, including warnings and the critical alert.
# Apply these rules inside the loop:
# - warn: increase skipped and use continue. Print nothing for this row.
# - crit: print STOP: followed by the username, then use break.
# - ok: use privileges.get() to find the role. Use "no access" for an
#   unknown user. Print the username and role separated by one space.
#   An unknown user still gets a line and does not count as skipped.
#
# Example formats for a different log:
# jo viewer
# pat no access
# STOP: lee


# TODO 3 (10–15 min) After the loop, print two lines even if the log
# was empty or the scan stopped early. Replace N with the actual counts.
# Scanned: N
# Skipped: N


# TODO 4 (20–35 min) Compare your output with your hand trace. Then
# temporarily replace log with each of these lists, one at a time:
#   ["crit ana", "ok ben"]
#   ["warn ana", "ok kai", "ok cy"]
#   []
# For each case, add a comment with your predicted and observed counts.
# Explain why a warning and a critical entry affect later rows differently.
# Restore the original log and confirm the last entry stays unprocessed.
#
# Submit your finished copy as submissions/lab_week_03/lab_week_03.py.
