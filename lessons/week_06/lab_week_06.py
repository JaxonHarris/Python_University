# Pack 6 | Closing report | Sat Jan 30, 2027 before the quiz
# Flexible 60–90 minutes, open-book. Use a new folder and a working copy.
# Only synthetic branch totals may appear in the manager's report.
#
# TODO 1 (10 min) Create batches.txt as plain UTF-8 text in that folder.
# Copy the rows between the markers, removing the opening "# " on each
# row. Leave the blank line blank. Predict which rows will be rejected.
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
allowed = {"Oak", "Lake", "Pine"}


def summarize(lines, sites):
    # TODO 2 (20–30 min) Return a pair (totals, rejected).
    # Ignore whitespace-only lines. Every other line must have exactly
    # two fields separated by one |. Strip each field separately.
    # Site names must match an approved name exactly. Quantities must
    # contain one to three decimal digits. Leading zeros are allowed.
    # Count each invalid row once. Keep valid zero values. Combine all
    # valid quantities for each site in first valid appearance order.
    return {}, 0


def report_text(totals, rejected):
    # TODO 3 (10–15 min) Return one string. For each reporting site
    # write one line in the form Site|N. Use a comprehension to count
    # sites with at least 10 loans, then add two summary lines:
    # Busy|N
    # Rejected|N
    # End every line with one newline. Do not include raw input,
    # rejected site names or details about individual errors.
    return ""


# TODO 4 (10–15 min) Read batches.txt using with open and UTF-8.
# Pass the file's lines to summarize, then use report_text. Replace
# closing.txt on every run with a separate with block. Never change
# batches.txt in the program. Do not print individual input records.
#
# TODO 5 (10–20 min) Inspect the output. The seed data has three valid
# reporting sites, so expect five output lines. Run twice and compare.
# Try blank-only input, an unknown site with invalid quantity, and a
# valid site at exactly 10. Check that rejected text never reaches the
# report. Write predictions, observations and one reason for omitting
# raw rows in comments. Restore the seed data and regenerate the report.
#
# Credit /40: validation 10, aggregation and order 8, report 8,
# file handling 6, checks and privacy explanation 8.
# Submit your copy, batches.txt and closing.txt together as Pack 6 lab.
