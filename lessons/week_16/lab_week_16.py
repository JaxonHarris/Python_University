"""Pack 16 lab · Meridian card registry
Saturday Apr 10, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_16.py as the Pack 16 lab with test results and a trace
in comments. Use only synthetic data and standard-library unittest.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_16/lab_week_16.py and
#      work only in that copy.
#   2. Do Parts 1 to 5 in order. Every place you type is marked TODO.
#      Your test results and trace go in the ANSWER spaces, which are
#      ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_16/check_lab_week_16.py
#      It runs your copy and your tests and lists each part as done,
#      fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest


# =====================================================================
# PART 1 · THE METACLASS (15 min)


class Form(type):
    # TODO YOUR CODE: implement __new__. Require keyword revision.
    # Reject non-integers including bool with TypeError and numbers
    # below 1 with ValueError. Reserve field version (ValueError if
    # declared in the body). Supply version from revision in the original
    # namespace before delegating. Pass other class keywords onward.
    pass


# =====================================================================
# PARTS 2 AND 3 · TWO COOPERATIVE HOOKS (25 min)


class Zone:
    # TODO YOUR CODE, Part 2 (10 min): a cooperative subclass hook
    # requires zone (a string). Reject blank with ValueError, store the
    # stripped value as cls.zone and forward remaining options. Do not
    # register classes here.
    pass


class Directory:
    entries = {}

    # TODO YOUR CODE, Part 3 (15 min): a cooperative hook requires key (a
    # nonempty trusted string). Delegate before registering so downstream
    # failure leaves no entry. Reject duplicates with ValueError, keep the
    # first entry. Store (cls, cls.zone, cls.version) under key in
    # Directory.entries. This exercise always combines Directory, then
    # Zone, under Form.


# =====================================================================
# PARTS 4 AND 5 · TESTS AND TRACE (20–50 min)


class RegistryTests(unittest.TestCase):
    # TODO YOUR CODE: replace test_pending with at least five tests.
    # Clear entries before each test. In one test define Bay with bases
    # Directory and Zone in that order, metaclass Form, revision 2, zone
    # " East " and key "B". Check entries["B"] holds Bay itself, "East"
    # and 2 before any instance. Also check repeated instantiation,
    # duplicate, reserved field, zero, bool, blank zone and an unexpected
    # option (TypeError). Check registry contents after each failure.
    # Place failing definitions inside the assertRaises blocks. Keep
    # tests independent of definition order.
    # Run them with:  python3 lab_week_16.py -v
    def test_pending(self):
        self.fail("Write the registry tests")


# TODO ANSWER: fill in your evidence.

# entries["B"] for the Bay class, written with the class NAME in quotes,
# for example ("Name", "zone", 0).
BAY_ENTRY = ...

# Trace the definition of Bay: class body, metaclass, both hooks and the
# registry write, in the order they happen (3 to 6 sentences).
TRACE = """

"""

TESTS_RUN = ...   # the number in "Ran N tests"


if __name__ == "__main__":
    unittest.main()

# /40 · metaclass checks and injection 10, cooperative hooks 10,
# registry integrity 8, tests and negative cases 10, trace and evidence 2.
