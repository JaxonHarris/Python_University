"""Label printer audit · open-book, 60–90 min
Use only these fictional, UTF-8 encodable strings. No files or devices.
"""
# HOW TO DO THIS LAB
#   1. Do Parts 1 to 5 in order. Every place you type is marked TODO.
#      Answers go in the ANSWER spaces, which are ordinary Python values.
#   2. Click Check my lab as often as you like. It runs your program
#      and your tests and lists each part as done, fix or to do.
#   3. Submit when nothing is left to fix or to do.

import unittest

SAMPLE = [" ABCD\n", "  ", "éAB", "e\u0301AB", "Ω7", "12345"]


# =====================================================================
# PART 1 · TWO EXCEPTIONS (5–10 min)
# TODO YOUR CODE: define BlankLabel and TooWide as distinct ValueError
# subclasses. Use fixed messages without raw inputs.


# =====================================================================
# PART 2 · COOPERATIVE STEPS (20 min)


class Base:
    def prepare(self, text: str) -> str:
        return text


class Clean(Base):
    def prepare(self, text: str) -> str:
        # TODO YOUR CODE (10 min): strip surrounding whitespace. Raise
        # BlankLabel for an empty result. Otherwise pass the cleaned value
        # onward using super and return the result. Do not normalize or
        # truncate.
        pass


class Limit(Base):
    def prepare(self, text: str) -> str:
        # TODO YOUR CODE (10 min): reject over four UTF-8 bytes with
        # TooWide. Delegate an allowed value once using super and return
        # the result.
        pass


# =====================================================================
# PART 3 · THE PRINTER (5–10 min)
# TODO YOUR CODE: define Printer with both behaviors so trimming
# precedes the size check.

# TODO ANSWER: inspect Printer.__mro__ and list the class names in order,
# for example ["Printer", ...].
MRO = []


# =====================================================================
# PART 4 · PROCESS A BATCH (15–20 min)


def process(labels):
    # TODO YOUR CODE: use a Printer. Handle BlankLabel and TooWide
    # separately per input. Collect accepted strings in order in else.
    # Count every attempt in finally. Return the four-tuple
    # (accepted_list, blank_count, wide_count, attempts).
    # Preserve the input. Do not catch unexpected errors.
    pass


# =====================================================================
# PART 5 · TESTS AND EVIDENCE (15–30 min)


class PrinterTests(unittest.TestCase):
    # TODO YOUR CODE: write at least five test methods. Check the exact
    # sample result, empty input, each exception, an exact four-byte
    # boundary and unchanged source. Check the two accented strings
    # separately. Confirm attempts equals accepted length + both
    # failures. " ABCD\n" must fit. Click Run tests to run them.
    pass


# TODO YOUR CODE: add a guarded unittest.main() below this line.


# TODO ANSWER: fill in your evidence.

# Trace " ABCD\n" through Printer, Clean, Limit and Base (2 to 5 sentences).
TRACE = """

"""

# Swap the bases to Printer(Limit, Clean) for a moment. Predict, then
# verify, what process(SAMPLE) returns. Write the four-tuple, then put
# the bases back.
SWAPPED_RESULT = ...

# Why must the printer count encoded bytes, not characters? 1 to 3 sentences.
BYTES_REASON = """

"""

TESTS_RUN = ...   # the number in "Ran N tests"


# Credit /40: cooperative calls and MRO 8, cleaning and size 8,
# exceptions and accounting 10, tests 10, trace and explanation 4.
