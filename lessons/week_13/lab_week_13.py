"""Label printer audit · Sat Mar 13, 2027 before quiz
Open-book, flexible 60–90 minutes. Submit lab_week_13.py as Pack 13 lab.
Use only these fictional, UTF-8 encodable strings. No files or devices.
"""
import unittest

SAMPLE = [" ABCD\n", "  ", "éAB", "e\u0301AB", "Ω7", "12345"]


# TODO (5–10 min) Define BlankLabel and TooWide as distinct ValueError
# subclasses. Use fixed messages without raw inputs.


class Base:
    def prepare(self, text: str) -> str:
        return text


class Clean(Base):
    def prepare(self, text: str) -> str:
        # TODO (10 min) Strip surrounding whitespace. Raise BlankLabel
        # for an empty result. Otherwise pass the cleaned value onward
        # using super and return the result. Do not normalize or truncate.
        pass


class Limit(Base):
    def prepare(self, text: str) -> str:
        # TODO (10 min) Reject over four UTF-8 bytes with TooWide.
        # Delegate an allowed value once using super and return the result.
        pass


# TODO (5–10 min) Define Printer with both behaviors so trimming precedes
# the size check. Inspect and record its MRO in a comment.


def process(labels):
    # TODO (15–20 min) Use a Printer. Handle BlankLabel and TooWide
    # separately per input. Collect accepted strings in order in else.
    # Count every attempt in finally. Return the four-tuple
    # (accepted_list, blank_count, wide_count, attempts).
    # Preserve the input. Do not catch unexpected errors.
    pass


# TODO (15–30 min) Add a guarded unittest suite. Check the exact sample
# result, empty input, each exception, an exact four-byte boundary and
# unchanged source. Check the two accented strings separately. Confirm
# attempts equals accepted length + both failures. " ABCD\n" must fit.
# In comments trace one row through each class. Predict and verify a
# different result if you swap the bases in a temporary copy. Explain
# why the device must count encoded bytes. Record test count and outcome.
# Credit /40: cooperative calls and MRO 8, cleaning and size 8,
# exceptions and accounting 10, tests 10, trace and explanation 4.
