"""HW-016 · Shelf numbers · 30 minutes, open-book
Due Fri Feb 12, 2027 at 11:59 p.m. CT. Use fictional codes only.
Submit submissions/hw_016/hw_016.py with test observations in comments.
"""
import unittest


# TODO (3 min) Define ShelfError as a subclass of ValueError.


def parse_shelf(text: str) -> int:
    # TODO (7 min) After stripping, require exactly two ASCII digits.
    # Raise ValueError for format problems. Convert to int and accept
    # 01 through 24. Raise ShelfError only for an out-of-range number.
    # isdigit() alone also accepts some characters outside ASCII.
    pass


def tally(codes: list[str]) -> dict[str, int]:
    # TODO (10 min) Return counts keyed by "range", "format", "accepted"
    # and "attempts", including zeros. Handle each code separately.
    # Use two ordered handlers, else for success and finally for attempts.
    # Never include raw codes in the returned dictionary.
    pass


# TODO (10 min) Add a guarded unittest suite. Check parsed values at
# both endpoints, one range exception and the exact tally for
# [" 01 ", "00", "24", "25", "7", "１２"]. Include an empty batch.
# Explain the effect of swapping the handlers. Verify attempts equals
# accepted + format + range and record the number of tests run.
# Credit /20: syntax checks 4, conversion and range 4, handling and
# accounting 6, tests 4, explanation 2.
