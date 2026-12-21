# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 19 lab · Shelf helper review
Saturday May 1, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_19.py as the Pack 19 lab with review notes, coverage
table and test evidence in comments. Use only small fixed samples.
Never execute or import the source strings below.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_19/lab_week_19.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_19/check_lab_week_19.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import ast
import unittest


SAMPLE = (
    'def reserve():\n'
    '    return 1\n'
    'def _draft():\n'
    '    return 0\n'
)


# =====================================================================
# PART 1 · THE STATIC CHECK (20 min)


def findings(source):
    # YOUR CODE: Parse source with ast.parse. Return a list of
    # (lineno, name) pairs in source order for public top-level ordinary
    # functions with a missing or blank docstring. Public means the name
    # does not start with "_". Exclude methods and nested functions.
    # Propagate SyntaxError. SAMPLE should give [(1, "reserve")].
    """Return positions and names of undocumented public functions."""
    result = []
    for node in ast.parse(source).body:
        if not isinstance(node, ast.FunctionDef):
            continue
        if node.name.startswith("_"):
            continue
        if not (ast.get_docstring(node) or "").strip():
            result.append((node.lineno, node.name))
    return result


# =====================================================================
# PART 2 · THE SHELF CONTRACT (15 min)


def shelf_size(count):
    # YOUR CODE: Implement this contract. Assume an integer count.
    # Raise ValueError below zero. Start at "small". At 5 or above set
    # size to "medium". At 10 or above set size to "large". Use three
    # separate if statements and one final return. Document the function.
    """Return the size for a count, raising ValueError below zero."""
    if count < 0:
        raise ValueError("negative")
    size = "small"
    if count >= 5:
        size = "medium"
    if count >= 10:
        size = "large"
    return size


# =====================================================================
# PART 3 · YOUR TESTS (25–55 min)


class ReviewTests(unittest.TestCase):
    # YOUR CODE: replace test_pending with at least five test
    # methods. Check multiple findings, private helpers, valid and blank
    # docstrings, class methods, nested functions, empty source and
    # malformed syntax. Check shelf_size below zero, at zero and
    # immediately below, on and above each size threshold.
    # Run them with:  python3 lab_week_19.py -v
    def test_missing(self):
        text = (
            'def first(): pass\n'
            'def _private(): pass\n'
            'def ok(): "Return a label."\n'
            'def blank(): "   "\n'
            'def last(): pass\n'
        )
        self.assertEqual(findings(text), [(1, "first"), (4, "blank"),
                                          (5, "last")])

    def test_scope(self):
        text = (
            'class Card:\n'
            '    def show(self): pass\n'
            'def outer():\n'
            '    """Return a card."""\n'
            '    def inner(): pass\n'
        )
        self.assertEqual(findings(text), [])
        self.assertEqual(findings(""), [])

    def test_syntax(self):
        with self.assertRaises(SyntaxError):
            findings("def broken(")

    def test_negative(self):
        with self.assertRaises(ValueError):
            shelf_size(-1)

    def test_edges(self):
        for count, expected in [
            (0, "small"), (4, "small"), (5, "medium"), (6, "medium"),
            (9, "medium"), (10, "large"), (11, "large")
        ]:
            with self.subTest(count=count):
                self.assertEqual(shelf_size(count), expected)


# =====================================================================
# PART 4 · REVIEW NOTES (15 min)


# ANSWER: run python3 lab_week_19.py -v and record what you saw.
TESTS_RUN = 5   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# Decision table for shelf_size. For each count, mark the three
# decisions (below zero, at least 5, at least 10) as True, False or
# "skipped" when the line is never reached, then the result:
# "small", "medium", "large" or "ValueError". The first row is
# done for you.
DECISION_TABLE = {
    -1: (True, "skipped", "skipped", "ValueError"),
    0: (False, False, False, "small"),
    4: (False, False, False, "small"),
    5: (False, True, False, "medium"),
    9: (False, True, False, "medium"),
    10: (False, True, True, "large"),
    11: (False, True, True, "large"),
}

# In a scratch copy, change >= 10 to > 10 and run your tests. Which
# count's assertion failed? Restore the original afterwards.
CHANGED_FAILS_AT = 10

# Which of your tests failed with the changed comparison, and what did
# it report? 1 to 2 sentences.
CHANGED_REPORT = """
The test for the size thresholds failed in the subtest for count 10,
reporting 'medium' != 'large'. Every other count still passed, so only a
case on the boundary noticed the change.
"""

# One limitation of the static docstring check. 1 to 2 sentences.
STATIC_LIMIT = """
The static check only sees whether a docstring exists, so a public
function whose docstring is present but wrong or misleading still
passes.
"""

# One limitation of decision coverage. 1 to 2 sentences.
COVERAGE_LIMIT = """
Making every decision both true and false can still miss a threshold
error, because counts such as 0 and 12 exercise each outcome without
testing the boundary values 5 and 10.
"""

# One limitation of checking a single changed comparison.
# 1 to 2 sentences.
CHANGED_LIMIT = """
Catching one altered comparison only shows that the tests are sensitive
to that particular change. Other mistakes, such as a wrong label or a
different threshold, could still slip through.
"""


if __name__ == "__main__":
    unittest.main()

# /40 · static rule and scope 10, shelf behavior and documentation 8,
# test quality 10, decision table 6, changed comparison and reasoning 6.
