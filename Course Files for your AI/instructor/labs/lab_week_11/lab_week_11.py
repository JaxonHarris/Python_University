# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Meridian branch delivery report · Sat Mar 6, 2027 before quiz
Open-book, flexible 60–90 minutes. Submit lab_week_11.py as Pack 11 lab
with your test table in the answer spaces. Keep input files in a practice folder.
Create deliveries.csv as UTF-8 text using only these synthetic records.

branch,count
"Bay, East",4
Hill,2
"Bay, East",0
Hill,bad
Hill,-1
,8
Short
"Bay, East",3

Try python3 lab_week_11.py deliveries.csv --branch "Bay, East"
The selected quantity should be 7. Work out the three row counts first.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_11/lab_week_11.py and work
#      only in that copy. Create deliveries.csv (above) in the same folder.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO.
#      Answers go in the ANSWER spaces, which are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_11/check_lab_week_11.py
#      It runs your copy on its own sample files and lists each part as
#      done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import argparse
import csv
from pathlib import Path


# =====================================================================
# PARTS 1 AND 2 · SUMMARIZE THE FILE (30–40 min)


def summarize(path, branch):
    # YOUR CODE, Part 1 (10–15 min): path is a Path. Open for UTF-8
    # CSV reading with newline="" and a context manager. Assume
    # well-formed CSV quoting. Require exactly the header branch,count in
    # this order. Raise ValueError for a missing or wrong header. Header
    # alone is valid.
    #
    # YOUR CODE, Part 2 (20–25 min): validate BEFORE filtering. A row
    # needs two fields, a nonblank branch after stripping, and a count
    # that int accepts with value >= 0. Count each bad row once as
    # rejected and continue. Strip valid names and match case
    # sensitively. branch is either None (select all) or an already
    # stripped nonblank name. Count other valid rows as filtered. Count
    # selected rows including zero deliveries, adding their quantities
    # even for repeated names.
    # Return (selected_rows, total_quantity, filtered_rows, rejected_rows).
    selected = total = filtered = rejected = 0
    with path.open(encoding="utf-8", newline="") as source:
        reader = csv.reader(source)
        if next(reader, None) != ["branch", "count"]:
            raise ValueError("invalid header")
        for row in reader:
            if len(row) != 2 or not row[0].strip():
                rejected += 1
                continue
            try:
                count = int(row[1])
            except ValueError:
                rejected += 1
                continue
            if count < 0:
                rejected += 1
            elif branch is not None and row[0].strip() != branch:
                filtered += 1
            else:
                selected += 1
                total += count
    return selected, total, filtered, rejected


# =====================================================================
# PART 3 · COMMAND LINE (15–25 min)


def main(argv):
    # YOUR CODE: parse a positional filename and optional --branch.
    # Strip a supplied branch and reject a blank choice with parser.error.
    # Convert the filename to a Path. Call summarize. Handle a missing
    # file and invalid header with distinct generic parser.error messages.
    # Assume readable UTF-8 input if present. On success print the four
    # numbers in return order on one line separated by spaces. No raw
    # rows or paths in your report. Leave the input unchanged.
    parser = argparse.ArgumentParser()
    parser.add_argument("filename")
    parser.add_argument("--branch")
    args = parser.parse_args(argv)
    branch = args.branch
    if branch is not None:
        branch = branch.strip()
        if not branch:
            parser.error("blank branch")
    try:
        selected, total, filtered, rejected = summarize(Path(args.filename), branch)
    except FileNotFoundError:
        parser.error("missing input")
    except ValueError:
        parser.error("invalid header")
    else:
        print(selected, total, filtered, rejected)


# YOUR CODE: add an import guard below that calls main(None).
if __name__ == "__main__":
    main(None)


# =====================================================================
# PART 4 · TEST TABLE (15–25 min)
# Run your program on deliveries.csv with no filter, then with each
# branch below. Show that selected + filtered + rejected equals the
# number of data rows every time.
# ANSWER: record the four numbers each run printed, as a tuple,
# for example (1, 2, 3, 4).

RESULTS = {
    "no filter": (4, 9, 0, 4),
    "Bay, East": (3, 7, 1, 4),
    "Hill": (1, 2, 3, 4),
    "Unknown": (0, 0, 4, 4),
}
DATA_ROWS = 8     # how many data rows (not counting the header) deliveries.csv has

# Also try a file with the header only, an empty file, a file whose
# header is count,branch and a path that does not exist.
# ANSWER: copy what your program printed for each one.
EDGE_OUTPUT = {
    "header only": "0 0 0 0",
    "empty file": "lab_week_11.py: error: invalid header",
    "wrong header": "lab_week_11.py: error: invalid header",
    "absent path": "lab_week_11.py: error: missing input",
}

# How can filtering before validation hide bad deliveries? 1 to 3 sentences.
FILTER_FIRST_PROBLEM = """
If rows are filtered by branch first, a bad Hill row is counted as
filtered when another branch is selected, so its problem never shows up
as rejected. Validating first keeps the rejected count at 4 whichever
branch is chosen.
"""


# Credit /40: path and header 6, validation 10, accounting 8, CLI
# and import safety 6, error messages 4, checks and explanation 6.
