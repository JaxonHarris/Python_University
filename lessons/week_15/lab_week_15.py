"""Pack 15 lab · Meridian display labels
Saturday Mar 27, 2027 · Flexible 60–90 minutes, open-book
Submit submissions/lab_week_15/lab_week_15.py including your trace,
test results and a short explanation in comments. Use fictional data.
"""
from functools import wraps
import unittest


def label(code, *, branch="Lake"):
    """Render one shelf label."""
    if code == "":
        raise ValueError("empty")
    return f"{branch}/{code}"


def tag(mark):
    # TODO (20 min) Build a decorator factory. For a text result s,
    # return mark + "[" + s + "]". Pass every argument through, call
    # the wrapped function once, preserve metadata and propagate errors.
    # Example with mark "A" and result "Map" gives "A[Map]".
    raise NotImplementedError


def record(events):
    # TODO (15 min) Build a second factory. Append ("try", function name)
    # before calling and ("ok", result) only on success. Return the exact
    # result object. Preserve metadata and forward all arguments. Do not
    # catch failures. Each configured recorder uses its supplied list.
    raise NotImplementedError


# TODO (10 min) Create two versions of label without changing the original.
# Use mark "Desk". In outside, record surrounds tag. In inside, tag
# surrounds record. Use different lists. Predict what each list contains
# after one success and one failure. Compare with the observed traces.


class DisplayTests(unittest.TestCase):
    # TODO (15–45 min) Replace with tests using fresh lists. Cover both
    # orders, default and keyword override, repeated calls, exceptions,
    # metadata, exactly one original call and identity for a non-string
    # result under record alone. Explain how changing order affects logs.
    def test_pending(self):
        self.fail("Write display tests")


if __name__ == "__main__":
    unittest.main()

# /40 · tag 8, record 10, forwarding and metadata 6, both orders 6,
# test coverage 8, trace explanation and evidence 2.
