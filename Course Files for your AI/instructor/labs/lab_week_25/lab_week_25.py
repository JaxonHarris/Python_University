# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 25 lab · Meridian branch modules
Saturday Jun 12, 2027 before the quiz · Flexible 60–90 minutes, open-book
Submit lab_week_25.py with tests, observed results and design notes.
Use synthetic data only. Work entirely in memory. No package imports
from files you create, module registration or external services.

Each branch has a name and a list of book codes. New deliveries append
to the same list. A summary reports the number of distinct codes at
the time it is built. Reads use the cached result until invalidation.
Assume a nonempty branch string, a list of strings and an initially
empty events list for each branch. No concurrent access.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_25/lab_week_25.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_25/check_lab_week_25.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

from types import ModuleType
import unittest


# =====================================================================
# PART 1 · THE BRANCH MODULE (25 min)


def make_branch(name, codes, events):
    # YOUR CODE: Return a fresh ModuleType with __name__ set to name.
    # Store public attribute branch equal to name. Set __all__ to
    # ["branch", "summary"]. Customize dir(module) to return just those
    # names without building anything. Use a module attribute hook to
    # compute summary only when requested. Store it as a normal attribute.
    # Each build appends name to events exactly once. Do not change codes.
    # Unknown attribute reads must raise AttributeError.
    # Example: for "Bay" and ["A", "B", "A"], summary is "Bay/2".
    module = ModuleType(name)
    module.branch = name
    module.__all__ = ["branch", "summary"]

    def load(key):
        if key != "summary":
            raise AttributeError(key)
        events.append(name)
        module.summary = f"{name}/{len(set(codes))}"
        return module.summary

    module.__getattr__ = load
    module.__dir__ = lambda: list(module.__all__)
    return module


# =====================================================================
# PART 2 · INVALIDATION (10 min)


def invalidate(module):
    # YOUR CODE: Remove only the cached summary if present. Return None.
    # Calling this twice or before any read must not cause a build.
    vars(module).pop("summary", None)


# =====================================================================
# PART 3 · YOUR TESTS (25 min)


class BranchTests(unittest.TestCase):
    # YOUR CODE: replace test_pending with at least five test
    # methods. Verify exports, discovery, an empty branch, duplicates,
    # an unknown name, repeated reads, new deliveries, invalidation
    # before and after reading, and two independent modules. Check
    # events as well as outputs. Prove that the original codes were
    # preserved.
    # Run them with:  python3 lab_week_25.py -v
    def setUp(self):
        self.events = []
        self.codes = ["A", "B", "A"]
        self.site = make_branch("Bay", self.codes, self.events)

    def test_discovery(self):
        self.assertIsInstance(self.site, ModuleType)
        self.assertEqual(self.site.__name__, "Bay")
        self.assertEqual(self.site.branch, "Bay")
        self.assertEqual(self.site.__all__, ["branch", "summary"])
        self.assertEqual(dir(self.site), ["branch", "summary"])
        self.assertNotIn("summary", vars(self.site))
        self.assertEqual(self.events, [])

    def test_cold(self):
        self.assertIsNone(invalidate(self.site))
        invalidate(self.site)
        self.assertEqual(self.events, [])
        self.assertNotIn("summary", vars(self.site))

    def test_missing(self):
        with self.assertRaises(AttributeError):
            self.site.typo
        self.assertEqual(self.events, [])

    def test_refresh(self):
        self.assertEqual(self.site.summary, "Bay/2")
        self.assertEqual(self.codes, ["A", "B", "A"])
        self.assertEqual(vars(self.site)["summary"], "Bay/2")
        self.codes.append("C")
        self.assertEqual(self.site.summary, "Bay/2")
        self.assertEqual(self.events, ["Bay"])
        self.assertIsNone(invalidate(self.site))
        invalidate(self.site)
        self.assertEqual(self.events, ["Bay"])
        self.assertEqual(self.site.summary, "Bay/3")
        self.assertEqual(self.events, ["Bay", "Bay"])
        self.assertEqual(self.site.branch, "Bay")

    def test_two_branches(self):
        other_events = []
        other = make_branch("Elm", [], other_events)
        self.assertIsNot(self.site, other)
        self.assertEqual(other.summary, "Elm/0")
        self.assertEqual(self.events, [])
        self.assertEqual(self.site.summary, "Bay/2")
        invalidate(self.site)
        self.assertEqual(other.summary, "Elm/0")
        self.assertEqual(other_events, ["Elm"])


# =====================================================================
# PART 4 · DESIGN NOTES (15 min)


# ANSWER: run python3 lab_week_25.py -v and record what you saw.
TESTS_RUN = 5   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# Why can checking hasattr(module, "summary") change state?
# 1 to 3 sentences.
HASATTR_STATE = """
hasattr really reads the attribute, so on a cold module it calls the
__getattr__ hook. The hook builds the summary, appends an event and
stores the result, so a harmless-looking check changes both the module
and the events list.
"""

# Trace the binding of codes inside your hook, and say who should
# request invalidation after an accepted delivery. 2 to 4 sentences.
CODES_BINDING = """
The hook is a closure over the codes parameter, so it holds a reference
to the caller's list, not a copy. Each build reads that list as it is at
that moment, which is why a later delivery only shows after
invalidation. The code that accepts a delivery makes the change, so it
should call invalidate right after appending.
"""

# Contrast wildcard imports with explicit access, and explain why
# __all__ cannot hide secrets. 2 to 4 sentences.
WILDCARD_AND_ALL = """
from module import * copies the names listed in __all__ into the
importer at import time, which would build the summary immediately,
while explicit access such as module.summary reads one attribute when it
is needed. __all__ only controls wildcard imports and our dir; every
attribute is still reachable with getattr or vars, so it cannot hide
secrets.
"""


if __name__ == "__main__":
    unittest.main()
