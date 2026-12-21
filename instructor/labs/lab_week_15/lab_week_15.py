# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 15 lab · Meridian display labels
Saturday Apr 3, 2027 · Flexible 60–90 minutes, open-book
Submit submissions/lab_week_15/lab_week_15.py including your trace,
test results and a short explanation in comments. Use fictional data.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_15/lab_week_15.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO.
#      Your trace, test results and explanation go in the ANSWER spaces,
#      which are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_15/check_lab_week_15.py
#      It runs your copy and your tests and lists each part as done,
#      fix or to do.
#   4. Submit when nothing is left to fix or to do.

from functools import wraps
import unittest


def label(code, *, branch="Lake"):
    """Render one shelf label."""
    if code == "":
        raise ValueError("empty")
    return f"{branch}/{code}"


# =====================================================================
# PARTS 1 AND 2 · TWO DECORATOR FACTORIES (35 min)


def tag(mark):
    # YOUR CODE, Part 1 (20 min): build a decorator factory. For a
    # text result s, return mark + "[" + s + "]". Pass every argument
    # through, call the wrapped function once, preserve metadata and
    # propagate errors.
    # Example with mark "A" and result "Map" gives "A[Map]".
    def decorate(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            return mark + "[" + fn(*args, **kwargs) + "]"
        return wrapper
    return decorate


def record(events):
    # YOUR CODE, Part 2 (15 min): build a second factory. Append
    # ("try", function name) before calling and ("ok", result) only on
    # success. Return the exact result object. Preserve metadata and
    # forward all arguments. Do not catch failures. Each configured
    # recorder uses its supplied list.
    def decorate(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            events.append(("try", fn.__name__))
            result = fn(*args, **kwargs)
            events.append(("ok", result))
            return result
        return wrapper
    return decorate


# =====================================================================
# PART 3 · TWO ORDERS (10 min)
# Create two versions of label without changing the original. Use mark
# "Desk". In outside, record surrounds tag. In inside, tag surrounds
# record. Use the two lists below.
out_log = []
in_log = []
# YOUR CODE: define outside and inside below this line.
outside = record(out_log)(tag("Desk")(label))
inside = tag("Desk")(record(in_log)(label))


# Call each version once with "K" (a success) and once with "" (a
# failure, so catch the ValueError).
# ANSWER: predict each list BEFORE running, then copy what it held
# AFTER the two calls, for example [("try", "label"), ...].
PREDICTED_OUT_LOG = [("try", "label"), ("ok", "Desk[Lake/K]"), ("try", "label")]
PREDICTED_IN_LOG = [("try", "label"), ("ok", "Lake/K"), ("try", "label")]
OBSERVED_OUT_LOG = [("try", "label"), ("ok", "Desk[Lake/K]"), ("try", "label")]
OBSERVED_IN_LOG = [("try", "label"), ("ok", "Lake/K"), ("try", "label")]

# How does changing the order affect what the logs record? 1 to 3 sentences.
ORDER_EFFECT = """
When record is outside, it sees the value after tag has framed it, so it
logs Desk[Lake/K]; when record is inside, it sees label's raw Lake/K. In
both orders a failure adds only the try entry, because the exception
passes straight through both wrappers.
"""


# =====================================================================
# PART 4 · TESTS (15–45 min)


class DisplayTests(unittest.TestCase):
    # YOUR CODE: replace test_pending with at least five tests that
    # use fresh lists. Cover both orders, default and keyword override,
    # repeated calls, exceptions, metadata, exactly one original call and
    # identity for a non-string result under record alone.
    # Run them with:  python3 lab_week_15.py -v
    def setUp(self):
        self.a, self.b = [], []
        self.outer = record(self.a)(tag("Desk")(label))
        self.inner = tag("Desk")(record(self.b)(label))

    def test_order(self):
        for call in (self.outer, self.inner):
            self.assertEqual(call("K"), "Desk[Lake/K]")
            with self.assertRaisesRegex(ValueError, "empty"):
                call("")
        attempt = ("try", "label")
        self.assertEqual(self.a, [attempt, ("ok", "Desk[Lake/K]"), attempt])
        self.assertEqual(self.b, [attempt, ("ok", "Lake/K"), attempt])

    def test_repeat(self):
        for code in ("X", "Y"):
            self.assertEqual(self.inner(code=code, branch="Bay"), "Desk[Bay/" + code + "]")
        self.assertEqual(len(self.b), 4)
        self.assertEqual(self.a, [])

    def test_metadata(self):
        for call in (self.outer, self.inner):
            self.assertEqual(call.__name__, "label")
            self.assertEqual(call.__doc__, label.__doc__)
            self.assertIs(call.__wrapped__.__wrapped__, label)

    def test_once(self):
        calls = []

        @record(self.a)
        @tag("A")
        def spy(x):
            calls.append(x)
            return x
        self.assertEqual(spy("Map"), "A[Map]")
        self.assertEqual(calls, ["Map"])

    def test_identity(self):
        token = []
        self.assertIs(record(self.a)(lambda: token)(), token)
        self.assertIs(self.a[-1][1], token)


TESTS_RUN = 5     # ANSWER: the number in "Ran N tests"


if __name__ == "__main__":
    unittest.main()

# /40 · tag 8, record 10, forwarding and metadata 6, both orders 6,
# test coverage 8, trace explanation and evidence 2.
