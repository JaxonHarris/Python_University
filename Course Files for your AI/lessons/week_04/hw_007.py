# Python University | HW-007 | Meridian shift report
# 30 minutes, open-book
#
# Help the shift supervisor spot offline devices. Read roster.txt from disk
# and write roster_report.txt with one line per device and one overall total.
# Save sector counts for this pack's lab.
#
# TODO 1 — Set up your input (3 minutes)
# Click ＋ file above the editor and name the new file roster.txt. Type
# these three made-up rows into it, without the "# ".
#
# meter 6, sector 4, online
# pump 9, sector 1, offline
# gate 2, sector 4, online
#
# Your program can open roster.txt by its name. Assume each input row has
# three fields separated by a comma and a space. Read the data from the
# file on every run.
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
# After a run, open the new roster_report.txt tab above the editor.
# Expect four lines and no blank lines.
# The first and third devices should look just as they do in the input.
# The second line should read "OFFLINE: pump 9, sector 1, offline".
# The last line should read "total offline: 1".
#
# Change pump 9 to online in roster.txt and run again. The flag should
# disappear, the total should drop to zero and the file should still have
# four lines. Restore the sample input and regenerate the report.
#
# Then submit. Your roster and report are saved with your program.
