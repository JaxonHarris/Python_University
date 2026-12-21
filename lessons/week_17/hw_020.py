"""HW-020 · Catalog code checks · 30 minutes, open-book
Due Thu Mar 4, 2027 by 11:59 p.m. CT.
Submit submissions/hw_020/hw_020.py with test results in comments.
Use fictional catalog identifiers and standard-library Python only.
"""
import re
import unittest


def parse_code(text):
    # TODO (12 min) Assume a string. Use re.fullmatch and named groups.
    # Require literal BK., exactly three ASCII digits and an optional
    # single uppercase ASCII letter. No trimming or case conversion.
    # Return (digits_as_text, letter_or_None), or None for an invalid code.
    # Example input "BK.003R" should give ("003", "R").
    raise NotImplementedError


def accepted(codes):
    # TODO (5 min) Return the parsed pairs for valid codes in input order.
    # Preserve duplicate entries. Call parse_code once per input.
    raise NotImplementedError


class CodeTests(unittest.TestCase):
    # TODO (13 min) Test with and without a suffix, a wrong separator,
    # a final newline, a fullwidth digit, bad case and wrong lengths.
    # Include a mixed batch and empty input. Explain the digit rule.
    def test_pending(self):
        self.fail("Write catalog tests")


if __name__ == "__main__":
    unittest.main()

# /20 · exact pattern 6, return contract 4, batch 4, boundary tests 4,
# explanation and evidence 2.
