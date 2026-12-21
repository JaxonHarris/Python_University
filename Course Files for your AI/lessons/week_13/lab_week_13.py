"""Label printer audit · Sat Mar 20, 2027 before quiz
Open-book, flexible 60–90 minutes. Submit lab_week_13.py as Pack 13 lab.
Use only these fictional, UTF-8 encodable strings. No files or devices.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_13/lab_week_13.py and
#      work only in that copy.
#   2. Do Parts 1 to 5 in order. Every place you type is marked TODO.
#      Answers go in the ANSWER spaces, which are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_13/check_lab_week_13.py
#      It runs your copy and your tests and lists each part as done,
#      fix or to do.
#   4. Submit when nothing is left to fix or to do.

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
    # failures. " ABCD\n" must fit. Run them with:
    #     python3 lab_week_13.py -v
    pass


# TODO YOUR CODE: add a guarded unittest.main() below this line.


# TODO ANSWER: fill in your evidence.

# Trace " ABCD\n" through Printer, Clean, Limit and Base (2 to 5 sentences).
TRACE = """

"""

# In a temporary copy, swap the bases to Printer(Limit, Clean). Predict,
# then verify, what process(SAMPLE) returns. Write the four-tuple.
SWAPPED_RESULT = ...

# Why must the printer count encoded bytes, not characters? 1 to 3 sentences.
BYTES_REASON = """

"""

TESTS_RUN = ...   # the number in "Ran N tests"


# Credit /40: cooperative calls and MRO 8, cleaning and size 8,
# exceptions and accounting 10, tests 10, trace and explanation 4.
