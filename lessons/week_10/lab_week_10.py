"""Meridian archive · Sat Feb 27, 2027 before quiz · open-book, 60–90 min
Submit lab_week_10.py as Pack 10 lab with observations in comments.
Use a fresh practice folder. Read only synthetic files you create there.
Do not include raw entries or file paths in summaries or error messages.

Make archive.txt with the three lines below. Include the blank middle line.
M4

K9
Also make empty.txt with zero characters. Leave absent.txt missing.
"""


class Archive:
    def __init__(self):
        self.entries = []

    def add(self, text):
        self.entries.append(text)


class DeskArchive(Archive):
    def __init__(self, name):
        # TODO (10 min) Reuse base setup and save the fictional branch name.
        pass

    def add(self, text):
        # TODO (10 min) Strip whitespace and skip blank lines.
        # Delegate storage to the base method. Keep repeats and order.
        pass

    def __len__(self):
        # TODO (5 min) Count stored entries.
        pass

    def __str__(self):
        # TODO (5 min) For Bay return "Bay | 2 entries" for the sample,
        # "Bay | 1 entry" for one, or "Bay | empty" for zero.
        pass

    def entry(self, index):
        # TODO (10 min) Assume an integer. Accept zero-based indexes only
        # from 0 through length minus one. Raise ValueError("invalid index")
        # for every other integer, including negative ones. Return the
        # selected text on success without changing the archive.
        pass


def load_archive(path, name):
    # TODO (10–20 min) Create a fresh DeskArchive. Read UTF-8 lines
    # using with and add each line. Return the archive even when empty.
    # Return None only for FileNotFoundError. Let other errors propagate.
    pass


# TODO (10–30 min) Load all three inputs for Bay. Print "Unavailable"
# for a missing file and the archive summary otherwise. For each present
# archive try indexes -1, 0, 1 and len(archive). Catch ValueError per
# attempt. Print only whether each lookup succeeded. Verify the actual
# first and last values privately. Test a one-entry archive and a repeat.
# Record expected and observed counts and lookup outcomes. Explain why
# a truth check on the archive could incorrectly hide an empty delivery.
# Credit /40: setup and storage 8, length and text 6, bounds 8,
# loading and missing file handling 8, test evidence 6, safe report
# and explanation 4.
