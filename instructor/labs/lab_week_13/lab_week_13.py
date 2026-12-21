# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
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
# YOUR CODE: define BlankLabel and TooWide as distinct ValueError
# subclasses. Use fixed messages without raw inputs.
class BlankLabel(ValueError):
    pass


class TooWide(ValueError):
    pass


# =====================================================================
# PART 2 · COOPERATIVE STEPS (20 min)


class Base:
    def prepare(self, text: str) -> str:
        return text


class Clean(Base):
    def prepare(self, text: str) -> str:
        # YOUR CODE (10 min): strip surrounding whitespace. Raise
        # BlankLabel for an empty result. Otherwise pass the cleaned value
        # onward using super and return the result. Do not normalize or
        # truncate.
        value = text.strip()
        if not value:
            raise BlankLabel("blank")
        return super().prepare(value)


class Limit(Base):
    def prepare(self, text: str) -> str:
        # YOUR CODE (10 min): reject over four UTF-8 bytes with
        # TooWide. Delegate an allowed value once using super and return
        # the result.
        if len(text.encode("utf-8")) > 4:
            raise TooWide("over budget")
        return super().prepare(text)


# =====================================================================
# PART 3 · THE PRINTER (5–10 min)
# YOUR CODE: define Printer with both behaviors so trimming
# precedes the size check.
class Printer(Clean, Limit):
    pass


# ANSWER: inspect Printer.__mro__ and list the class names in order,
# for example ["Printer", ...].
MRO = ["Printer", "Clean", "Limit", "Base", "object"]


# =====================================================================
# PART 4 · PROCESS A BATCH (15–20 min)


def process(labels):
    # YOUR CODE: use a Printer. Handle BlankLabel and TooWide
    # separately per input. Collect accepted strings in order in else.
    # Count every attempt in finally. Return the four-tuple
    # (accepted_list, blank_count, wide_count, attempts).
    # Preserve the input. Do not catch unexpected errors.
    printer = Printer()
    accepted = []
    blank = wide = attempts = 0
    for label in labels:
        try:
            value = printer.prepare(label)
        except BlankLabel:
            blank += 1
        except TooWide:
            wide += 1
        else:
            accepted.append(value)
        finally:
            attempts += 1
    return accepted, blank, wide, attempts


# =====================================================================
# PART 5 · TESTS AND EVIDENCE (15–30 min)


class PrinterTests(unittest.TestCase):
    # YOUR CODE: write at least five test methods. Check the exact
    # sample result, empty input, each exception, an exact four-byte
    # boundary and unchanged source. Check the two accented strings
    # separately. Confirm attempts equals accepted length + both
    # failures. " ABCD\n" must fit. Run them with:
    #     python3 lab_week_13.py -v
    def test_sample(self):
        rows = list(SAMPLE)
        before = rows.copy()
        result = process(rows)
        self.assertEqual(result, (["ABCD", "éAB", "Ω7"], 1, 2, 6))
        self.assertEqual(rows, before)
        good, blank, wide, attempts = result
        self.assertEqual(len(good) + blank + wide, attempts)

    def test_empty(self):
        self.assertEqual(process([]), ([], 0, 0, 0))

    def test_blank(self):
        with self.assertRaises(BlankLabel):
            Printer().prepare("  ")

    def test_wide(self):
        with self.assertRaises(TooWide):
            Printer().prepare("e\u0301AB")

    def test_boundary(self):
        self.assertEqual(Printer().prepare("éAB"), "éAB")
        self.assertEqual(Printer().prepare(" ABCD\n"), "ABCD")


# YOUR CODE: add a guarded unittest.main() below this line.
if __name__ == "__main__":
    unittest.main()


# ANSWER: fill in your evidence.

# Trace " ABCD\n" through Printer, Clean, Limit and Base (2 to 5 sentences).
TRACE = """
Printer has no prepare of its own, so the call starts in Clean, which
strips " ABCD\n" to "ABCD" and calls super().prepare. The MRO sends that
call to Limit, which measures four UTF-8 bytes, accepts it and calls
super().prepare. Base returns "ABCD" unchanged, and the value travels
back through Limit and Clean to the caller.
"""

# In a temporary copy, swap the bases to Printer(Limit, Clean). Predict,
# then verify, what process(SAMPLE) returns. Write the four-tuple.
SWAPPED_RESULT = (["éAB", "Ω7"], 1, 3, 6)

# Why must the printer count encoded bytes, not characters? 1 to 3 sentences.
BYTES_REASON = """
The device stores encoded bytes, and accented text can take more bytes
than characters: éAB is four bytes, but e plus a combining accent plus AB
is five. Counting characters would let a label overflow the printer.
"""

TESTS_RUN = 5     # the number in "Ran N tests"


# Credit /40: cooperative calls and MRO 8, cleaning and size 8,
# exceptions and accounting 10, tests 10, trace and explanation 4.
