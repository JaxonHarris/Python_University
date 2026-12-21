# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 20 lab · Meridian stock updates
Saturday May 8, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_20.py as the Pack 20 lab with test results in comments.
Use an in-memory simulation of PUT /stock/7. No network or real records.

Assume text is a small synthetic string accepted or rejected by the
standard JSON decoder, with unique object keys. stock is an ordinary
dictionary holding one current count under "available". log is a Python
logger supplied by the caller. Use no file handlers or global configuration.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_20/lab_week_20.py and
#      work only in that copy.
#   2. Do Parts 1 to 4 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_20/check_lab_week_20.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import json
import logging
import unittest


# =====================================================================
# PART 1 · READ THE COUNT (15 min)


def read_count(text):
    # YOUR CODE: Decode text. Allow JSONDecodeError to propagate.
    # Require exactly {"available": n} with integer n from 0 to 50.
    # Reject booleans and floats. Raise ValueError for any contract
    # violation. Return the validated integer.
    data = json.loads(text)
    if not isinstance(data, dict) or set(data) != {"available"}:
        raise ValueError("fields")
    value = data["available"]
    if type(value) is not int or not 0 <= value <= 50:
        raise ValueError("count")
    return value


# =====================================================================
# PART 2 · THE PUT HANDLER (20 min)


def put_stock(text, stock, log):
    # YOUR CODE: Return (status, None). Use 400 for JSONDecodeError,
    # 422 for other validation errors and 204 for success. Remember that
    # JSONDecodeError inherits from ValueError. Change stock only on
    # success. Log one event per call, INFO on success and WARNING on
    # either rejection. Use the exact message "stock N" where N is the
    # integer status. Never log text or counts. Do not change log settings.
    # Example with initial count 8 and '{"available":0}' gives (204, None),
    # sets the count to 0 and records "stock 204" at INFO.
    try:
        value = read_count(text)
    except json.JSONDecodeError:
        status = 400
    except ValueError:
        status = 422
    else:
        stock["available"] = value
        status = 204
    if status == 204:
        log.info("stock %d", status)
    else:
        log.warning("stock %d", status)
    return status, None


# =====================================================================
# PART 3 · YOUR TESTS (25–55 min)


class StockTests(unittest.TestCase):
    # YOUR CODE: replace test_pending with at least five test
    # methods. Set up fresh stock and a named logger per test. Use
    # assertLogs to check exact message, severity and number of records.
    # Test 0, 50, repeated updates, malformed JSON, wrong shape, extra
    # keys, negatives, 51, true, a float and a quoted number. Verify an
    # invalid update preserves a preceding success.
    # Run them with:  python3 lab_week_20.py -v
    def setUp(self):
        self.stock = {"available": 8}
        self.log = logging.getLogger(self.id())

    def check_call(self, text, status, count):
        with self.assertLogs(self.log, level="INFO") as seen:
            result = put_stock(text, self.stock, self.log)
        self.assertEqual(result, (status, None))
        self.assertEqual(self.stock, {"available": count})
        self.assertEqual(len(seen.records), 1)
        event = seen.records[0]
        expected = "INFO" if status == 204 else "WARNING"
        self.assertEqual(event.levelname, expected)
        self.assertEqual(event.getMessage(), f"stock {status}")

    def test_bounds(self):
        for count in [0, 50, 50]:
            self.check_call(json.dumps({"available": count}), 204, count)

    def test_malformed(self):
        self.check_call("{", 400, 8)

    def test_shape(self):
        for data in [[], {}, None, {"available": 5, "other": 1}]:
            self.check_call(json.dumps(data), 422, 8)

    def test_bad_values(self):
        for value in [-1, 51, True, False, 1.0, "4"]:
            with self.subTest(value=value):
                self.check_call(json.dumps({"available": value}), 422, 8)

    def test_preserve(self):
        self.check_call('{"available":12}', 204, 12)
        self.check_call('{"available":99}', 422, 12)
        self.check_call("", 400, 12)


# =====================================================================
# PART 4 · EVIDENCE AND EXPLANATION (5–10 min)


# ANSWER: run python3 lab_week_20.py -v and record what you saw.
TESTS_RUN = 5   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# Why does the order of the except clauses in put_stock matter?
# 1 to 3 sentences.
EXCEPTION_ORDER = """
json.JSONDecodeError is a subclass of ValueError, so a ValueError
handler placed first would also catch malformed JSON and answer 422
instead of 400. The more specific JSONDecodeError handler has to come
first.
"""

# Why can assertLogs alone not test a custom formatter?
# 1 to 3 sentences.
FORMATTER_LIMIT = """
assertLogs installs its own temporary handler that collects the log
records, so it checks the message, level and count but never runs the
formatter attached to the real handler. To test the formatter, attach it
to a handler that writes to an in-memory stream and compare the exact
text.
"""


if __name__ == "__main__":
    unittest.main()

# /40 · parsing and contract 10, status and state 10, event discipline 8,
# assertions and boundary cases 10, evidence and explanation 2.
