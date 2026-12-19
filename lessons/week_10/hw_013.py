"""HW-013 · Tagged bins · 30 minutes, open-book
Due Fri Jan 29, 2027 at 11:59 p.m. CT. Use synthetic tags only.
Submit as submissions/hw_013/hw_013.py with your observations in comments.
"""


class Bin:
    def __init__(self):
        self.tags = []

    def add(self, tag):
        self.tags.append(tag)


class TaggedBin(Bin):
    def __init__(self, label):
        # TODO (6 min) Reuse the base setup and save the label.
        pass

    def __len__(self):
        # TODO (4 min) Return the number of tags including repeats.
        pass

    def __str__(self):
        # TODO (5 min) Return label, space and count, e.g. "Blue 2".
        pass

    def add(self, tag):
        # TODO (7 min) Assume a string. Strip outer whitespace. Raise
        # ValueError for a blank result. Otherwise delegate to Bin.add
        # with the cleaned tag. Accept duplicates.
        pass


# TODO (8 min) Create Blue and Gold. Add " A1 ", " ", "A1" to Blue
# in order. Handle ValueError per attempt and count rejections. Print
# both bins and the count. Check Blue has two cleaned tags, Gold none.
# Explain why delegating to self.add here would be a bug.
# Credit /20: setup 4, size and text 4, validation and delegation 6,
# recovery and checks 4, reasoning 2.
