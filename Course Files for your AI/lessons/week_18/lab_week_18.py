"""Pack 18 lab · Meridian display and export
Flexible 60–90 minutes, open-book
Use fictional records only. Work entirely with strings in memory.

Input is a list of ordinary dictionaries, each with exactly two keys.
title and branch must be nonblank strings of at most 60 and 20 characters
respectively. Measure the original strings. Preserve their whitespace.
Example for [{"title": "Maps & Art", "branch": "Bay"}] gives markup
<ul><li>Maps &amp; Art | Bay</li></ul> and a separate JSON document
that decodes to the original list. No files, browser or network needed.
"""
# HOW TO DO THIS LAB
#   1. Do Parts 1 to 5 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   2. Click Check my lab as often as you like. It runs hidden checks
#      on your functions, runs your own tests and lists each part as
#      done, fix or to do.
#   3. Submit when nothing is left to fix or to do.

import html
import json
import unittest


# =====================================================================
# PART 1 · VALIDATION (15 min)


def validate(record):
    # TODO YOUR CODE: Raise ValueError for wrong keys or invalid values.
    # Return None for a valid record. Leave the dictionary unchanged.
    raise NotImplementedError


# =====================================================================
# PART 2 · ONE LIST ITEM (10 min)


def item(record):
    # TODO YOUR CODE: Assume a validated record. Return one fixed li element.
    # Use html.escape with its default quote behavior once on each value.
    # Include a single space on each side of the separating bar.
    raise NotImplementedError


# =====================================================================
# PART 3 · THE EXPORT (15 min)


def export(records):
    # TODO YOUR CODE: Validate every record before rendering. Return a pair
    # of strings (one ul containing adjacent items, standalone JSON).
    # Preserve order and duplicates. Use ensure_ascii=False. No newlines
    # between elements. An empty list still needs both output documents.
    # Do not mutate input or insert JSON in markup.
    raise NotImplementedError


# =====================================================================
# PART 4 · YOUR TESTS (20–50 min)


class ExportTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_pending with at least five test
    # methods. Check exact markup and decoded JSON separately. Cover
    # empty input, duplicates, both quote marks, accents, literal
    # "&amp;", angle brackets, whitespace, bad types, missing/extra
    # keys, both length limits and an invalid second entry. Verify no
    # mutation.
    # Click Run tests to run them.
    def test_pending(self):
        self.fail("Write export tests")


# =====================================================================
# PART 5 · EVIDENCE AND EXPLANATION (5–10 min)


# TODO ANSWER: click Run tests and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# Which output would be damaged if titles were escaped before
# storage, and why? 2 to 4 sentences.
ESCAPING_EXPLANATION = """

"""


if __name__ == "__main__":
    unittest.main()

# /40 · validation 10, HTML 8, JSON 6, order and preservation 6,
# tests 8, explanation and evidence 2.
