"""Pack 16 lab · Meridian card registry
Saturday Apr 10, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_16.py as the Pack 16 lab with test results and a trace
in comments. Use only synthetic data and standard-library unittest.
"""
import unittest


class Form(type):
    # TODO (15 min) Implement __new__. Require keyword revision.
    # Reject non-integers including bool with TypeError and numbers
    # below 1 with ValueError. Reserve field version (ValueError if
    # declared in the body). Supply version from revision in the original
    # namespace before delegating. Pass other class keywords onward.
    pass


class Zone:
    # TODO (10 min) A cooperative subclass hook requires zone (a string).
    # Reject blank with ValueError, store the stripped value as cls.zone
    # and forward remaining options. Do not register classes here.
    pass


class Directory:
    entries = {}

    # TODO (15 min) A cooperative hook requires key (a nonempty trusted
    # string). Delegate before registering so downstream failure leaves
    # no entry. Reject duplicates with ValueError, keep the first entry.
    # Store (cls, cls.zone, cls.version) under key in Directory.entries.
    # This exercise always combines Directory, then Zone, under Form.


# TODO (10 min) In a test define Bay with bases Directory and Zone in
# that order, metaclass Form, revision 2, zone " East " and key "B".
# Check entries["B"] holds Bay itself, "East" and 2 before any instance.
# Trace body, metaclass, both hooks and registry write in comments.


class RegistryTests(unittest.TestCase):
    # TODO (10–40 min) Clear entries before each test. Check success,
    # repeated instantiation, duplicate, reserved field, zero, bool,
    # blank zone and an unexpected option (TypeError). Check registry
    # contents after each failure. Place failing definitions inside the
    # assertRaises blocks. Keep tests independent of definition order.
    def test_pending(self):
        self.fail("Write the registry tests")


if __name__ == "__main__":
    unittest.main()

# /40 · metaclass checks and injection 10, cooperative hooks 10,
# registry integrity 8, tests and negative cases 10, trace and evidence 2.
