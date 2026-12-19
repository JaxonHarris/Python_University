"""Pack 19 lab · Shelf helper review
Saturday Apr 24, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_19.py as the Pack 19 lab with review notes, coverage
table and test evidence in comments. Use only small fixed samples.
Never execute or import the source strings below.
"""
import ast
import unittest


SAMPLE = (
    'def reserve():\n'
    '    return 1\n'
    'def _draft():\n'
    '    return 0\n'
)


def findings(source):
    # TODO (20 min) Parse source with ast.parse. Return a list of
    # (lineno, name) pairs in source order for public top-level ordinary
    # functions with a missing or blank docstring. Public means the name
    # does not start with "_". Exclude methods and nested functions.
    # Propagate SyntaxError. SAMPLE should give [(1, "reserve")].
    raise NotImplementedError


def shelf_size(count):
    # TODO (15 min) Implement this contract. Assume an integer count.
    # Raise ValueError below zero. Start at "small". At 5 or above set
    # size to "medium". At 10 or above set size to "large". Use three
    # separate if statements and one final return. Document the function.
    raise NotImplementedError


class ReviewTests(unittest.TestCase):
    # TODO (25–55 min) Replace this placeholder with tests. Check multiple
    # findings, private helpers, valid and blank docstrings, class methods,
    # nested functions, empty source and malformed syntax. Check shelf_size
    # below zero, at zero and immediately below, on and above each size
    # threshold. Mark true, false or skipped for each decision per case.
    # In a scratch copy change >= 10 to > 10. Record which assertion fails,
    # then restore the implementation. Explain one limitation of each
    # technique (static check, decision coverage, changed comparison).
    def test_pending(self):
        self.fail("Write review tests")


if __name__ == "__main__":
    unittest.main()

# /40 · static rule and scope 10, shelf behavior and documentation 8,
# test quality 10, decision table 6, changed comparison and reasoning 6.
