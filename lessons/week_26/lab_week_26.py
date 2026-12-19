"""Pack 26 lab · Meridian formatter factory
Saturday Jun 12, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_26.py with tests, results and design notes in comments.

Only use local synthetic classes. No dynamic imports, file operations
or outside plugins. Keys are strings. Matching is case sensitive.
Each call to new_family must create an independent registry and return
a pair (Formatter, make). The caller supplies the concrete classes.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_26/lab_week_26.py and
#      work only in that copy.
#   2. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_26/check_lab_week_26.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest


# =====================================================================
# PART 1 · THE FORMATTER FAMILY (35 min)


def new_family():
    # TODO YOUR CODE: Create a private dictionary here. Define a local
    # class Formatter whose subclass hook requires a keyword-only key.
    # Register the new class at definition time. Pass unrelated keywords
    # to super. Reject "" and duplicate keys with ValueError. Keep the
    # first registration unchanged. A missing key should raise TypeError.
    #
    # TODO YOUR CODE: Define make(key) in this function. Return a fresh
    # instance of the registered class, constructed with no arguments.
    # Raise KeyError for unknown keys. Return Formatter and make together.
    raise NotImplementedError


# Example of the required interface, for use after implementation:
# Formatter, make = new_family()
# class Plain(Formatter, key="plain"):
#     def render(self, code):
#         return code
# make("plain").render("B7") should give "B7".


# =====================================================================
# PART 2 · YOUR TESTS (25 min)


class RegistryTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_pending with at least five test
    # methods. Create two concrete formatters with different output.
    # Verify creation timing with a constructor counter or equivalent.
    # Check two fresh instances, invalid and duplicate definitions, the
    # original after a duplicate, unknown keys and two isolated
    # families.
    # Run them with:  python3 lab_week_26.py -v
    def test_pending(self):
        self.fail("Replace with independent tests")


# =====================================================================
# PART 3 · INTERFACE NOTES (15 min)


# TODO ANSWER: run python3 lab_week_26.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# TODO YOUR CODE: sketch a structural protocol Renderer for
# render(code: str) -> str and make it runtime checkable. Then write
# a class Broken that passes isinstance(Broken(), Renderer) but fails
# when called as Broken().render("B7").
from typing import Protocol, runtime_checkable


class Renderer(Protocol):
    pass


class Broken:
    pass


# Why does a subclass hook fit the registration policy, and when would
# a class decorator be preferable? 2 to 4 sentences.
HOOK_OR_DECORATOR = """

"""

# Who approves new implementations? 1 to 2 sentences.
APPROVER = """

"""


if __name__ == "__main__":
    unittest.main()
