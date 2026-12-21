# Python University | HW-007 | Meridian shift report
# Due Tuesday, Jan 12, 2027 at 11:59 p.m. CT | 30 minutes, open-book
#
# Help the shift supervisor spot offline devices. Read roster.txt from disk
# and write roster_report.txt with one line per device and one overall total.
# Save sector counts for Saturday's lab.
#
# TODO 1 — Set up your input (3 minutes)
# Copy this starter into a fresh homework folder. In that folder, create
# roster.txt as plain text. Copy these three synthetic rows without the "# ".
#
# meter 6, sector 4, online
# pump 9, sector 1, offline
# gate 2, sector 4, online
#
# Run your copy with local Python from that folder. The browser example
# cannot read your files. Assume each input row has three fields separated
# by a comma and a space. Read the data from the file on every run.
#
# TODOs 2–4 — Replace the three temporary returns (15 minutes)
# Each function should return its result to the caller. Keep all file
# reading and writing outside the functions.


def process_line(line):
    # TODO 2 — Strip the raw line and split it into device, sector and status.
    # Keep all three fields in the original order. Add the prefix "OFFLINE: "
    # only when the status is "offline". Return one line ending in one "\n".
    return ""


def count_offline(lines):
    # TODO 3 — Look at the status field of each raw line in the list.
    # Return the number of offline devices as an integer.
    return 0


def build_report(lines):
    # TODO 4 — Use process_line for each raw line in input order.
    # Use count_offline to add a final line in the form "total offline: N",
    # where N is the calculated count. End that line with a newline too.
    # Join the pieces and return the entire report as one string.
    return ""


# TODO 5 — Connect the files and functions (7 minutes)
# Use a with open(...) block to read roster.txt into a list of raw lines.
# Call build_report once and save its return value.
# In a second with open(...) block, use "w" mode and .write() to replace
# roster_report.txt with the finished text. Leave roster.txt unchanged.
# Write your code below.


# TODO 6 — Check your work and submit (5 minutes)
# Open roster_report.txt. Expect four lines and no blank lines.
# The first and third devices should look just as they do in the input.
# The second line should read "OFFLINE: pump 9, sector 1, offline".
# The last line should read "total offline: 1".
#
# Change pump 9 to online in roster.txt and run again. The flag should
# disappear, the total should drop to zero and the file should still have
# four lines. Restore the sample input and regenerate the report.
#
# Submit your completed copy as submissions/hw_007/hw_007.py. Keep the
# sample roster and generated report in your homework folder for review.
