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
    # TODO YOUR CODE: Return a fresh ModuleType with __name__ set to name.
    # Store public attribute branch equal to name. Set __all__ to
    # ["branch", "summary"]. Customize dir(module) to return just those
    # names without building anything. Use a module attribute hook to
    # compute summary only when requested. Store it as a normal attribute.
    # Each build appends name to events exactly once. Do not change codes.
    # Unknown attribute reads must raise AttributeError.
    # Example: for "Bay" and ["A", "B", "A"], summary is "Bay/2".
    raise NotImplementedError


# =====================================================================
# PART 2 · INVALIDATION (10 min)


def invalidate(module):
    # TODO YOUR CODE: Remove only the cached summary if present. Return None.
    # Calling this twice or before any read must not cause a build.
    raise NotImplementedError


# =====================================================================
# PART 3 · YOUR TESTS (25 min)


class BranchTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_pending with at least five test
    # methods. Verify exports, discovery, an empty branch, duplicates,
    # an unknown name, repeated reads, new deliveries, invalidation
    # before and after reading, and two independent modules. Check
    # events as well as outputs. Prove that the original codes were
    # preserved.
    # Run them with:  python3 lab_week_25.py -v
    def test_pending(self):
        self.fail("Replace with independent expectations")


# =====================================================================
# PART 4 · DESIGN NOTES (15 min)


# TODO ANSWER: run python3 lab_week_25.py -v and record what you saw.
TESTS_RUN = ...   # the number in "Ran N tests"

# TODO ANSWER: fill in each space below.

# Why can checking hasattr(module, "summary") change state?
# 1 to 3 sentences.
HASATTR_STATE = """

"""

# Trace the binding of codes inside your hook, and say who should
# request invalidation after an accepted delivery. 2 to 4 sentences.
CODES_BINDING = """

"""

# Contrast wildcard imports with explicit access, and explain why
# __all__ cannot hide secrets. 2 to 4 sentences.
WILDCARD_AND_ALL = """

"""


if __name__ == "__main__":
    unittest.main()
