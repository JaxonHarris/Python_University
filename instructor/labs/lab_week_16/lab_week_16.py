# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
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
    # YOUR CODE: implement __new__. Require keyword revision.
    # Reject non-integers including bool with TypeError and numbers
    # below 1 with ValueError. Reserve field version (ValueError if
    # declared in the body). Supply version from revision in the original
    # namespace before delegating. Pass other class keywords onward.
    def __new__(mcls, name, bases, namespace, *, revision, **options):
        if type(revision) is not int:
            raise TypeError("revision")
        if revision < 1:
            raise ValueError("revision")
        if "version" in namespace:
            raise ValueError("reserved")
        namespace["version"] = revision
        return super().__new__(mcls, name, bases, namespace, **options)


# =====================================================================
# PARTS 2 AND 3 · TWO COOPERATIVE HOOKS (25 min)


class Zone:
    # YOUR CODE, Part 2 (10 min): a cooperative subclass hook
    # requires zone (a string). Reject blank with ValueError, store the
    # stripped value as cls.zone and forward remaining options. Do not
    # register classes here.
    def __init_subclass__(cls, *, zone, **options):
        clean = zone.strip()
        if not clean:
            raise ValueError("zone")
        super().__init_subclass__(**options)
        cls.zone = clean


class Directory:
    entries = {}

    # YOUR CODE, Part 3 (15 min): a cooperative hook requires key (a
    # nonempty trusted string). Delegate before registering so downstream
    # failure leaves no entry. Reject duplicates with ValueError, keep the
    # first entry. Store (cls, cls.zone, cls.version) under key in
    # Directory.entries. This exercise always combines Directory, then
    # Zone, under Form.
    def __init_subclass__(cls, *, key, **options):
        super().__init_subclass__(**options)
        if key in Directory.entries:
            raise ValueError("duplicate")
        Directory.entries[key] = (cls, cls.zone, cls.version)


# =====================================================================
# PARTS 4 AND 5 · TESTS AND TRACE (20–50 min)


class RegistryTests(unittest.TestCase):
    # YOUR CODE: replace test_pending with at least five tests.
    # Clear entries before each test. In one test define Bay with bases
    # Directory and Zone in that order, metaclass Form, revision 2, zone
    # " East " and key "B". Check entries["B"] holds Bay itself, "East"
    # and 2 before any instance. Also check repeated instantiation,
    # duplicate, reserved field, zero, bool, blank zone and an unexpected
    # option (TypeError). Check registry contents after each failure.
    # Place failing definitions inside the assertRaises blocks. Keep
    # tests independent of definition order.
    # Run them with:  python3 lab_week_16.py -v
    def setUp(self):
        Directory.entries.clear()

    def test_success(self):
        class Bay(Directory, Zone, metaclass=Form, revision=2, zone=" East ", key="B"):
            pass
        expected = {"B": (Bay, "East", 2)}
        self.assertEqual(Directory.entries, expected)
        Bay()
        Bay()
        self.assertEqual(Directory.entries, expected)

    def test_duplicate(self):
        class First(Directory, Zone, metaclass=Form, revision=1, zone="A", key="X"):
            pass
        with self.assertRaises(ValueError):
            class Next(Directory, Zone, metaclass=Form, revision=2, zone="B", key="X"):
                pass
        self.assertEqual(Directory.entries, {"X": (First, "A", 1)})

    def test_reserved(self):
        with self.assertRaises(ValueError):
            class Bad(Directory, Zone, metaclass=Form, revision=1, zone="A", key="X"):
                version = 5
        self.assertEqual(Directory.entries, {})

    def test_revision(self):
        for value, error in [(0, ValueError), (-1, ValueError), (True, TypeError), (2.0, TypeError)]:
            with self.subTest(value=value):
                with self.assertRaises(error):
                    class Bad(Directory, Zone, metaclass=Form, revision=value, zone="A", key="X"):
                        pass
                self.assertEqual(Directory.entries, {})

    def test_blank(self):
        with self.assertRaises(ValueError):
            class Bad(Directory, Zone, metaclass=Form, revision=1, zone=" ", key="X"):
                pass
        self.assertEqual(Directory.entries, {})

    def test_extra(self):
        with self.assertRaises(TypeError):
            class Bad(Directory, Zone, metaclass=Form, revision=1, zone="A", key="X", extra=True):
                pass
        self.assertEqual(Directory.entries, {})


# ANSWER: fill in your evidence.

# entries["B"] for the Bay class, written with the class NAME in quotes,
# for example ("Name", "zone", 0).
BAY_ENTRY = ("Bay", "East", 2)

# Trace the definition of Bay: class body, metaclass, both hooks and the
# registry write, in the order they happen (3 to 6 sentences).
TRACE = """
Python first runs the body of Bay, which only holds pass. Form.__new__
then checks revision 2, confirms the body has no version and adds
version = 2 to the namespace before calling type.__new__. While the class
is being created, Directory.__init_subclass__ runs first and immediately
delegates to Zone.__init_subclass__, which strips the zone to "East",
delegates to object and then sets Bay.zone. Back in Directory, the key B
is new, so it stores (Bay, "East", 2) before Form returns the class.
"""

TESTS_RUN = 6     # the number in "Ran N tests"


if __name__ == "__main__":
    unittest.main()

# /40 · metaclass checks and injection 10, cooperative hooks 10,
# registry integrity 8, tests and negative cases 10, trace and evidence 2.
