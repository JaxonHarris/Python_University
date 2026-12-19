# HW-004 | Meridian Utilities shift desk | 30 minutes, open-book
# Due Wednesday, Dec 30, 2026 at 11:59 p.m. CT
#
# A dispatcher needs one response per shift request, in arrival order.
# All names and shifts are fictional. Work in a copy of this file.

employee_roster = {
    "Alice": "Morning",
    "Bob": "Night",
    "Charlie": "Evening",
    "Diana": "Morning",
}
shift_requests = ["Alice", "UnknownUser", "Bob", "Frank", "Diana"]

index = 0
assigned = 0
skipped = 0

# TODO 1 (5 min) Predict which requests will be skipped. Write your
# prediction here as a comment before running your program.

# TODO 2 (15 min) Use a while loop to visit each request once. Use len()
# so the loop also works with a shorter or longer list. Advance the index
# on every pass, even if the name is missing.
#
# Look up each name using .get() with "unlisted" as the fallback.
# Count assigned and skipped requests separately. Print one line per
# request using these formats (examples use a different roster):
# ASSIGNED: Lee -> Evening
# SKIPPED: Mo


# TODO 3 (5 min) After the loop, print two summary lines, replacing N
# with the appropriate count. Count requests even when names repeat.
# Assigned: N
# Skipped: N


# TODO 4 (5 min) Check that the two counts add up to the request count.
# Try an empty list, then ["Frank", "Bob", "Bob"]. Does the loop finish?
# Does a missing name prevent later requests from being processed?
# Restore the original data. Add a comment explaining your observations.
#
# Submit your finished copy as submissions/hw_004/hw_004.py.
