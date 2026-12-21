# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 31 lab · Branch availability service
Saturday Jul 31, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_31.py with tests, results and a decision note in comments.

Use in-memory fixtures only. A trusted directory supplies a branch code.
read(code) returns a dict or raises TimeoutError. The required free field
must be an exact nonnegative integer. Other fields can change at any time.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_31/lab_week_31.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_31/check_lab_week_31.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import unittest
from unittest.mock import Mock

SAMPLE = {"free": 2, "note": "staff planning"}


# =====================================================================
# PART 1 · THE RULE (10 min)


def classify(row):
    # YOUR CODE: Pure rule. Return "space" for a positive count,
    # "full" for zero, "unknown" for missing or invalid counts.
    n = row.get("free")
    if type(n) is not int or n < 0:
        return "unknown"
    return "space" if n else "full"


# =====================================================================
# PART 2 · THE DISPLAY (15 min)


def display(code, read):
    # YOUR CODE: Read once. Return a fresh dict with exactly branch
    # and state. For Bay and SAMPLE expect {"branch":"Bay", "state":"space"}.
    # On TimeoutError use "unknown". Propagate other reader exceptions.
    # Preserve inputs and keep raw data out of logs and replies.
    try:
        row = read(code)
    except TimeoutError:
        state = "unknown"
    else:
        state = classify(row)
    return {"branch": code, "state": state}


# =====================================================================
# PART 3 · YOUR TESTS (25–40 min)


class DisplayTests(unittest.TestCase):
    # YOUR CODE: replace test_display with at least three test
    # methods. Assert complete replies for positive, zero, missing,
    # negative and Boolean counts. Add an unexpected field, check input
    # preservation, simulate timeout and a different reader exception.
    # Check calls and arguments. Verify consecutive replies are
    # independent.
    # Run them with:  python3 lab_week_31.py -v
    def test_fields(self):
        for n, expected in [(2,"space"), (0,"full"), (-1,"unknown"),
                            (True,"unknown"), ("1","unknown"), (None,"unknown")]:
            row = {"note":"staff", "added":"extra"}
            if n is not None:
                row["free"] = n
            before = row.copy()
            source = Mock(return_value=row)
            reply = display("Bay", source)
            source.assert_called_once_with("Bay")
            self.assertEqual(reply, {"branch":"Bay", "state":expected})
            self.assertEqual(row, before)

    def test_failures(self):
        source = Mock(side_effect=TimeoutError())
        self.assertEqual(display("Hill", source), {"branch":"Hill", "state":"unknown"})
        source.assert_called_once_with("Hill")
        with self.assertRaises(KeyError):
            display("Bay", Mock(side_effect=KeyError()))

    def test_independent(self):
        source = Mock(return_value={"free":1})
        a = display("Bay", source)
        b = display("Bay", source)
        a.clear()
        self.assertEqual(b, {"branch":"Bay", "state":"space"})


# =====================================================================
# PART 4 · RESULTS AND DECISION NOTE (10–25 min)


# ANSWER: run python3 lab_week_31.py -v and record what you saw.
TESTS_RUN = 3   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# The state display gives for each case: "space", "full" or "unknown".
STATES = {
    "free 2": "space",
    "free 0": "full",
    "free -1": "unknown",
    "free True": "unknown",
    "no free field": "unknown",
    "timeout": "unknown",
}

# In 80 words or fewer, tell the director why the sign may say
# unknown, its cost, and a minimal diagnostic signal.
DIRECTOR_NOTE = """
The sign says unknown when the branch system does not answer in time or
sends a count we cannot trust, such as a missing or negative number.
That is deliberate: we would rather not advertise space that may not
exist. The cost is that some visitors may skip a branch that has room. A
minimal diagnostic is a daily count of unknown replies and timeouts per
branch, with no records kept.
"""


if __name__ == "__main__":
    unittest.main()
