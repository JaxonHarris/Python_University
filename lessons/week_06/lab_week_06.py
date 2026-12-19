# Pack 6 | Closing report | Sat Jan 30, 2027 before the quiz
# Flexible 60–90 minutes, open-book. Use a new folder and a working copy.
# Only synthetic branch totals may appear in the manager's report.
#
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_06/lab_week_06.py and work
#      only in that copy. Put batches.txt (Part 1) in the same folder.
#   2. Do Parts 1 to 5 in order. Every place you type is marked TODO.
#      Answers go in the ANSWER spaces, which are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_06/check_lab_week_06.py
#      It runs your copy on its own sample data and lists each part as
#      done, fix or to do.
#   4. Submit when nothing is left to fix or to do.


# =====================================================================
# PART 1 · PREPARE THE DATA (10 min)
# Create batches.txt as plain UTF-8 text next to your copy. Copy the rows
# between the markers, removing the opening "# " on each row. Leave the
# blank line blank.
# --- start ---
# Oak|4
# Lake | 0
# Oak|6
#
# Pine|003
# Oak|2|1
# Other|5
# Lake|-1
# Pine|8
# --- end ---
# Read the rules in Parts 2 and 3 first.
# TODO ANSWER: copy the rows you predict will be REJECTED, exactly as
# written above, into this list, for example ["Oak|4"].

PREDICTED_REJECTED = []

allowed = {"Oak", "Lake", "Pine"}


# =====================================================================
# PARTS 2 AND 3 · SUMMARIZE AND REPORT (30–45 min)


def summarize(lines, sites):
    # TODO YOUR CODE, Part 2 (20–30 min): return a pair (totals, rejected).
    # Ignore whitespace-only lines. Every other line must have exactly
    # two fields separated by one |. Strip each field separately.
    # Site names must match an approved name exactly. Quantities must
    # contain one to three decimal digits. Leading zeros are allowed.
    # Count each invalid row once. Keep valid zero values. Combine all
    # valid quantities for each site in first valid appearance order.
    return {}, 0


def report_text(totals, rejected):
    # TODO YOUR CODE, Part 3 (10–15 min): return one string. For each
    # reporting site write one line in the form Site|N. Use a
    # comprehension to count sites with at least 10 loans, then add two
    # summary lines:
    # Busy|N
    # Rejected|N
    # End every line with one newline. Do not include raw input,
    # rejected site names or details about individual errors.
    return ""


# =====================================================================
# PART 4 · CONNECT THE FILES (10–15 min)
# Read batches.txt using with open and UTF-8. Pass the file's lines to
# summarize, then use report_text. Replace closing.txt on every run with
# a separate with block. Never change batches.txt in the program. Do not
# print individual input records.
# TODO YOUR CODE: write the file code below this line.


# =====================================================================
# PART 5 · INSPECT AND TEST (10–20 min)
# The seed data has three valid reporting sites, so expect five output
# lines. Run twice and compare. Then try each change to batches.txt
# below, one at a time, restoring the seed data after each:
#   "blank only"   replace every row with blank lines
#   "add Elm|abc"  add the row Elm|abc (unknown site, invalid quantity)
#   "Lake | 10"    change Lake | 0 to Lake | 10
# TODO ANSWER: write your prediction BEFORE each run and what closing.txt
# showed AFTER it, as (busy, rejected) pairs, for example (1, 2).

PREDICTED = {
    "blank only": ...,
    "add Elm|abc": ...,
    "Lake | 10": ...,
}
OBSERVED = {
    "blank only": ...,
    "add Elm|abc": ...,
    "Lake | 10": ...,
}

# Give one reason the report leaves out raw rows (1 to 3 sentences).
PRIVACY_REASON = """

"""

# Restore the seed data and regenerate closing.txt before you submit.


# Credit /40: validation 10, aggregation and order 8, report 8,
# file handling 6, checks and privacy explanation 8.
# Submit your copy, batches.txt and closing.txt together as Pack 6 lab.
