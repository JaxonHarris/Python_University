# Python University | Week 4 lab | Meridian Utilities sector report
# Saturday, Jan 16, 2027 | 60–90 minutes, flexible, open-book | After Lesson 012
#
# The shift supervisor needs to know which devices are offline and how many
# devices each sector has. Build one report from a real text file. All devices,
# sectors and statuses in this exercise are synthetic.
#
# TODO 1 — Prepare the input (10 minutes)
# Work in a fresh practice folder with a copy of this starter. In the same
# folder, create a plain text file named roster.txt in your editor. Copy the
# five lines below without the leading "# " or any extra headings.
#
# meter 42, sector 7, online
# pump 11, sector 2, offline
# gate 3, sector 5, online
# pump 8, sector 2, offline
# valve 15, sector 9, online
#
# Run your copy from that folder using local Python. The browser example
# cannot access your files. Keep roster.txt as input only.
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
#
# TODOs 2–4 — Write the functions (30–45 minutes)
# Replace each temporary return below. Keep all file operations outside
# the functions. Use only tools from Lessons 001–012. No imports needed.


def process_line(line):
    # TODO 2 — Accept one raw line. Remove surrounding whitespace and
    # separate device, sector and status at each comma followed by a space.
    # Return one formatted device line, including its final "\n".
    return ""


def count_offline(lines):
    # TODO 3 — Accept a list of raw lines. Return an integer counting
    # devices whose status field is exactly "offline".
    return 0


def build_report(lines):
    # TODO 4 — Return the entire report as one string.
    # Use process_line for each device and count_offline for the total.
    # Track sector counts in a dictionary. A list can help you remember
    # the order in which sectors first appeared. Include each sector once.
    # Think about which pieces need str() before you join the text.
    return ""


# TODO 5 — Connect the files and functions (10–20 minutes)
# Read roster.txt with a with block. Collect the raw lines in a list.
# Give that list to build_report and save its return value.
# Use a separate with block and .write() to write the result to
# roster_report.txt in "w" mode. This replaces the previous report.
# Write your code here.


# TODO 6 — Check your report and submit (10–15 minutes)
# Open the saved report and compare it with the checkpoints above.
# Run again. The file should still contain ten lines.
# Change pump 8 to online in roster.txt. Predict which lines will change,
# run again and check. The sector counts should stay the same.
# Restore the original five lines and regenerate the report.
#
# Submission
# Submit your completed lab_week_04.py with roster.txt and roster_report.txt
# together as your Week 4 lab. Keep the original starter unchanged.
