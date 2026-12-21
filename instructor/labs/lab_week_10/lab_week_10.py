# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Meridian archive · Sat Feb 27, 2027 before quiz · open-book, 60–90 min
Submit lab_week_10.py as Pack 10 lab with observations in comments.
Use a fresh practice folder. Read only synthetic files you create there.
Do not include raw entries or file paths in summaries or error messages.

Make archive.txt with the three lines below. Include the blank middle line.
M4

K9
Also make empty.txt with zero characters. Leave absent.txt missing.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_10/lab_week_10.py and work
#      only in that copy. Create archive.txt and empty.txt (described
#      above) in the same folder. Your observations go in the ANSWER
#      spaces near the end.
#   2. Do Parts 1 to 5 in order. Every place you type is marked TODO.
#      Answers go in the ANSWER spaces, which are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_10/check_lab_week_10.py
#      It runs your copy on its own sample files and lists each part as
#      done, fix or to do.
#   4. Submit when nothing is left to fix or to do.


class Archive:
    def __init__(self):
        self.entries = []

    def add(self, text):
        self.entries.append(text)


# =====================================================================
# PARTS 1 TO 3 · THE DESK ARCHIVE (40 min)


class DeskArchive(Archive):
    def __init__(self, name):
        # YOUR CODE, Part 1 (10 min): reuse base setup and save the
        # fictional branch name.
        super().__init__()
        self.name = name

    def add(self, text):
        # YOUR CODE, Part 1 (10 min): strip whitespace and skip blank
        # lines. Delegate storage to the base method. Keep repeats and order.
        clean = text.strip()
        if clean:
            super().add(clean)

    def __len__(self):
        # YOUR CODE, Part 2 (5 min): count stored entries.
        return len(self.entries)

    def __str__(self):
        # YOUR CODE, Part 2 (5 min): for Bay return "Bay | 2 entries"
        # for the sample, "Bay | 1 entry" for one, or "Bay | empty" for zero.
        n = len(self)
        if n == 0:
            detail = "empty"
        elif n == 1:
            detail = "1 entry"
        else:
            detail = str(n) + " entries"
        return self.name + " | " + detail

    def entry(self, index):
        # YOUR CODE, Part 3 (10 min): assume an integer. Accept
        # zero-based indexes only from 0 through length minus one. Raise
        # ValueError("invalid index") for every other integer, including
        # negative ones. Return the selected text on success without
        # changing the archive.
        if not 0 <= index < len(self):
            raise ValueError("invalid index")
        return self.entries[index]


# =====================================================================
# PART 4 · LOAD A FILE (10–20 min)


def load_archive(path, name):
    # YOUR CODE: create a fresh DeskArchive. Read UTF-8 lines using
    # with and add each line. Return the archive even when empty.
    # Return None only for FileNotFoundError. Let other errors propagate.
    result = DeskArchive(name)
    try:
        with open(path, encoding="utf-8") as source:
            for line in source:
                result.add(line)
    except FileNotFoundError:
        return None
    return result


# =====================================================================
# PART 5 · DESK REPORT AND EVIDENCE (10–30 min)
# Load archive.txt, empty.txt and absent.txt, in that order, for Bay.
# Print "Unavailable" for a missing file and the archive summary
# otherwise. For each present archive try indexes -1, 0, 1 and
# len(archive). Catch ValueError per attempt. Print only whether each
# lookup succeeded, for example found or rejected, never the entry.
# YOUR CODE: write the report below this line.
for path in ["archive.txt", "empty.txt", "absent.txt"]:
    archive = load_archive(path, "Bay")
    if archive is None:
        print("Unavailable")
        continue
    print(archive)
    for index in [-1, 0, 1, len(archive)]:
        try:
            archive.entry(index)
        except ValueError:
            print("rejected")
        else:
            print("found")


# Test a one-entry archive (a file holding only Q3) and a repeat (a file
# holding Q3 twice) as well. For each archive, write your prediction
# BEFORE running and what you observed AFTER, as (entries, lookups that
# succeeded) pairs, for example (1, 1).
# ANSWER: replace each ... with a pair.
PREDICTED = {
    "archive.txt": (2, 2),
    "empty.txt": (0, 0),
    "one entry": (1, 1),
    "repeat": (2, 2),
}
OBSERVED = {
    "archive.txt": (2, 2),
    "empty.txt": (0, 0),
    "one entry": (1, 1),
    "repeat": (2, 2),
}

# Verify privately (never print them) the first and last stored entries
# of archive.txt, then record them here as a pair of strings.
FIRST_AND_LAST = ("M4", "K9")

# Why could a truth check such as "if archive:" incorrectly hide an
# empty delivery? Answer in 1 to 3 sentences.
TRUTH_CHECK_PROBLEM = """
Because DeskArchive defines __len__, an archive with zero entries counts
as false, so "if archive:" would treat an empty delivery the same as a
missing file. Checking "if archive is None:" keeps the two cases apart.
"""


# Credit /40: setup and storage 8, length and text 6, bounds 8,
# loading and missing file handling 8, test evidence 6, safe report
# and explanation 4.
