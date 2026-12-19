"""Meridian branch delivery report · Sat Feb 27, 2027 before quiz
Open-book, flexible 60–90 minutes. Submit lab_week_11.py as Pack 11 lab
with your test table in comments. Keep input files in a practice folder.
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
import argparse
import csv
from pathlib import Path


def summarize(path, branch):
    # TODO (10–15 min) path is a Path. Open for UTF-8 CSV reading with
    # newline="" and a context manager. Assume well-formed CSV quoting.
    # Require exactly the header branch,count in this order. Raise
    # ValueError for a missing or wrong header. Header alone is valid.
    #
    # TODO (20–25 min) Validate BEFORE filtering. A row needs two fields,
    # a nonblank branch after stripping, and a count that int accepts
    # with value >= 0. Count each bad row once as rejected and continue.
    # Strip valid names and match case sensitively. branch is either
    # None (select all) or an already stripped nonblank name.
    # Count other valid rows as filtered. Count selected rows including
    # zero deliveries, adding their quantities even for repeated names.
    # Return (selected_rows, total_quantity, filtered_rows, rejected_rows).
    pass


def main(argv):
    # TODO (15–25 min) Parse a positional filename and optional --branch.
    # Strip a supplied branch and reject a blank choice with parser.error.
    # Convert the filename to a Path. Call summarize. Handle a missing
    # file and invalid header with distinct generic parser.error messages.
    # Assume readable UTF-8 input if present. On success print the four
    # numbers in return order on one line separated by spaces. No raw
    # rows or paths in your report. Leave the input unchanged.
    pass


# TODO (15–25 min) Add an import guard for main(None). Record results
# with no filter, Bay, East (one quoted name), Hill and an unknown name.
# Show that selected + filtered + rejected equals the data row count.
# Also try header only, empty file, wrong header and an absent path.
# Explain how filtering before validation can hide bad deliveries.
# Credit /40: path and header 6, validation 10, accounting 8, CLI
# and import safety 6, error messages 4, checks and explanation 6.
