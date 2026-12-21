# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 26 lab · Meridian formatter factory
Saturday Jun 26, 2027 before quiz · Flexible 60–90 minutes, open-book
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
    # YOUR CODE: Create a private dictionary here. Define a local
    # class Formatter whose subclass hook requires a keyword-only key.
    # Register the new class at definition time. Pass unrelated keywords
    # to super. Reject "" and duplicate keys with ValueError. Keep the
    # first registration unchanged. A missing key should raise TypeError.
    #
    # YOUR CODE: Define make(key) in this function. Return a fresh
    # instance of the registered class, constructed with no arguments.
    # Raise KeyError for unknown keys. Return Formatter and make together.
    registry = {}

    class Formatter:
        def __init_subclass__(cls, *, key, **rest):
            super().__init_subclass__(**rest)
            if not key or key in registry:
                raise ValueError("invalid key")
            registry[key] = cls

    def make(key):
        return registry[key]()

    return Formatter, make


# Example of the required interface, for use after implementation:
# Formatter, make = new_family()
# class Plain(Formatter, key="plain"):
#     def render(self, code):
#         return code
# make("plain").render("B7") should give "B7".


# =====================================================================
# PART 2 · YOUR TESTS (25 min)


class RegistryTests(unittest.TestCase):
    # YOUR CODE: replace test_pending with at least five test
    # methods. Create two concrete formatters with different output.
    # Verify creation timing with a constructor counter or equivalent.
    # Check two fresh instances, invalid and duplicate definitions, the
    # original after a duplicate, unknown keys and two isolated
    # families.
    # Run them with:  python3 lab_week_26.py -v
    def setUp(self):
        self.base, self.make = new_family()

    def test_outputs(self):
        class Plain(self.base, key="plain"):
            def render(self, code):
                return code

        class Shout(self.base, key="PLAIN"):
            def render(self, code):
                return code.upper()

        self.assertEqual(self.make("plain").render("ab"), "ab")
        self.assertEqual(self.make("PLAIN").render("ab"), "AB")

    def test_timing(self):
        made = []

        class Badge(self.base, key="badge"):
            def __init__(self):
                made.append(self)

        self.assertEqual(made, [])
        first = self.make("badge")
        second = self.make("badge")
        self.assertIsNot(first, second)
        self.assertEqual(made, [first, second])

    def test_duplicate(self):
        class Original(self.base, key="desk"):
            pass

        with self.assertRaises(ValueError):
            class Other(self.base, key="desk"):
                pass
        self.assertIs(type(self.make("desk")), Original)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            class Empty(self.base, key=""):
                pass
        with self.assertRaises(TypeError):
            class Absent(self.base):
                pass
        with self.assertRaises(KeyError):
            self.make("")

    def test_isolation(self):
        other, build = new_family()

        class Bay(self.base, key="site"):
            pass

        with self.assertRaises(KeyError):
            build("site")

        class Hill(other, key="site"):
            pass

        self.assertIs(type(build("site")), Hill)
        self.assertIs(type(self.make("site")), Bay)

    def test_forward(self):
        class Region:
            def __init_subclass__(cls, *, region, **rest):
                super().__init_subclass__(**rest)
                cls.region = region

        class East(self.base, Region, key="east", region="E"):
            pass

        self.assertEqual(self.make("east").region, "E")


# =====================================================================
# PART 3 · INTERFACE NOTES (15 min)


# ANSWER: run python3 lab_week_26.py -v and record what you saw.
TESTS_RUN = 6   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# YOUR CODE: sketch a structural protocol Renderer for
# render(code: str) -> str and make it runtime checkable. Then write
# a class Broken that passes isinstance(Broken(), Renderer) but fails
# when called as Broken().render("B7").
from typing import Protocol, runtime_checkable


@runtime_checkable
class Renderer(Protocol):
    def render(self, code: str) -> str:
        ...


class Broken:
    def render(self):
        return "no code argument"


# Why does a subclass hook fit the registration policy, and when would
# a class decorator be preferable? 2 to 4 sentences.
HOOK_OR_DECORATOR = """
A subclass hook runs automatically for every subclass of the family's
Formatter, so registration cannot be forgotten and the key is required
at definition time. A class decorator would be preferable when classes
that do not share a base must be registered, or when registration should
be an explicit, optional step for each class.
"""

# Who approves new implementations? 1 to 2 sentences.
APPROVER = """
The maintainer who owns the formatter registry reviews and approves each
new implementation before it is merged. The hook only enforces unique,
nonblank keys.
"""


if __name__ == "__main__":
    unittest.main()
