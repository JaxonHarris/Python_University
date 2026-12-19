"""Pack 26 lab · Meridian formatter factory
Saturday Jun 12, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_26.py with tests, results and design notes in comments.

Only use local synthetic classes. No dynamic imports, file operations
or outside plugins. Keys are strings. Matching is case sensitive.
Each call to new_family must create an independent registry and return
a pair (Formatter, make). The caller supplies the concrete classes.
"""
import unittest


def new_family():
    # TODO (25 min) Create a private dictionary here. Define a local
    # class Formatter whose subclass hook requires a keyword-only key.
    # Register the new class at definition time. Pass unrelated keywords
    # to super. Reject "" and duplicate keys with ValueError. Keep the
    # first registration unchanged. A missing key should raise TypeError.
    #
    # TODO (10 min) Define make(key) in this function. Return a fresh
    # instance of the registered class, constructed with no arguments.
    # Raise KeyError for unknown keys. Return Formatter and make together.
    raise NotImplementedError


# Example of the required interface, for use after implementation:
# Formatter, make = new_family()
# class Plain(Formatter, key="plain"):
#     def render(self, code):
#         return code
# make("plain").render("B7") should give "B7".


class RegistryTests(unittest.TestCase):
    # TODO (25 min) Create two concrete formatters with different output.
    # Verify creation timing with a constructor counter or equivalent.
    # Check two fresh instances, invalid and duplicate definitions, the
    # original after a duplicate, unknown keys and two isolated families.
    def test_pending(self):
        self.fail("Replace with independent tests")


# TODO (15 min) Sketch a structural protocol for render(code: str) -> str.
# Give a class that passes a runtime presence check but fails this call.
# Explain why a subclass hook fits the registration policy, when a class
# decorator would be preferable and who approves new implementations.

if __name__ == "__main__":
    unittest.main()
