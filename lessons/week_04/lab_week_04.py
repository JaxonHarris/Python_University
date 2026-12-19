# Python University | Week 4 lab | Meridian Utilities sector report
# Saturday, Jan 16, 2027 | 60–90 minutes, flexible, open-book | After Lesson 012
#
# The shift supervisor needs to know which devices are offline and how many
# devices each sector has. Build one report from a real text file. All devices,
# sectors and statuses in this exercise are synthetic.
#
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_04/lab_week_04.py and work
#      only in that copy. Put roster.txt (Part 1) in the same folder.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO.
#      Answers go in the ANSWER spaces, which are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_04/check_lab_week_04.py
#      It runs your copy on its own sample roster and lists each part as
#      done, fix or to do.
#   4. Submit when nothing is left to fix or to do.


# =====================================================================
# PART 1 · PREPARE THE INPUT (10 min)
# In the folder that holds your copy, create a plain text file named
# roster.txt in your editor. Copy the five lines below without the
# leading "# " or any extra headings.
#
# meter 42, sector 7, online
# pump 11, sector 2, offline
# gate 3, sector 5, online
# pump 8, sector 2, offline
# valve 15, sector 9, online
#
# Run your copy from that folder using local Python (python3
# lab_week_04.py). The browser example cannot access your files. Keep
# roster.txt as input only.
#
# Report requirements
# - Write roster_report.txt. Start with one line per device in input order.
# - Keep the original fields. Prefix only offline rows with "OFFLINE: ".
# - Next, write the total number of offline devices.
# - Finally, give each distinct sector one line in order of first appearance.
#   Count ALL devices in that sector, including online ones.
# - End every line with one newline. Include no headings or blank lines.
#   Derive all devices, sector names and counts from the input file.
#
# Sample checkpoints for the roster above
#   First line      meter 42, sector 7, online
#   Second line     OFFLINE: pump 11, sector 2, offline
#   Sixth line      total offline: 2
#   Sector example  sector 2: 2
# Expect ten lines in all. The four sector counts should add up to five.


# =====================================================================
# PART 2 · WRITE THE FUNCTIONS (30–45 min)
# Replace each temporary return below. Keep all file operations outside
# the functions. Use only tools from Lessons 001–012. No imports needed.


def process_line(line):
    # TODO YOUR CODE: accept one raw line. Remove surrounding whitespace
    # and separate device, sector and status at each comma followed by a
    # space. Return one formatted device line, including its final "\n".
    return ""


def count_offline(lines):
    # TODO YOUR CODE: accept a list of raw lines. Return an integer
    # counting devices whose status field is exactly "offline".
    return 0


def build_report(lines):
    # TODO YOUR CODE: return the entire report as one string.
    # Use process_line for each device and count_offline for the total.
    # Track sector counts in a dictionary. A list can help you remember
    # the order in which sectors first appeared. Include each sector once.
    # Think about which pieces need str() before you join the text.
    return ""


# =====================================================================
# PART 3 · CONNECT THE FILES (10–20 min)
# Read roster.txt with a with block. Collect the raw lines in a list.
# Give that list to build_report and save its return value.
# Use a separate with block and .write() to write the result to
# roster_report.txt in "w" mode. This replaces the previous report.
# TODO YOUR CODE: write the file code below this line.


# =====================================================================
# PART 4 · CHECK YOUR REPORT (10–15 min)
# Open the saved report and compare it with the checkpoints in Part 1.
# Run again. The file should still contain ten lines.
# TODO ANSWER: record what you found.

REPORT_LINES = ...        # number of lines in roster_report.txt after the second run

# Change pump 8 to online in roster.txt. BEFORE running, predict which
# report lines will change. Then run and check.
PREDICTED_CHANGES = """

"""
TOTAL_AFTER_CHANGE = ...  # the number on the total offline line after the change

# Restore the original five lines in roster.txt and run once more so the
# saved report matches the original roster.


# Credit /60, 10 per skill: read the file, transform each line, compose
# the report, write the file, count every sector, keep first-seen order.
# Submit your completed lab_week_04.py with roster.txt and roster_report.txt
# together as your Week 4 lab. Keep the original starter unchanged.
