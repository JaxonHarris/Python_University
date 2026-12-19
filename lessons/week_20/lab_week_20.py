"""Pack 20 lab · Meridian stock updates
Saturday May 1, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_20.py as the Pack 20 lab with test results in comments.
Use an in-memory simulation of PUT /stock/7. No network or real records.

Assume text is a small synthetic string accepted or rejected by the
standard JSON decoder, with unique object keys. stock is an ordinary
dictionary holding one current count under "available". log is a Python
logger supplied by the caller. Use no file handlers or global configuration.
"""
import json
import logging
import unittest


def read_count(text):
    # TODO (15 min) Decode text. Allow JSONDecodeError to propagate.
    # Require exactly {"available": n} with integer n from 0 to 50.
    # Reject booleans and floats. Raise ValueError for any contract
    # violation. Return the validated integer.
    raise NotImplementedError


def put_stock(text, stock, log):
    # TODO (20 min) Return (status, None). Use 400 for JSONDecodeError,
    # 422 for other validation errors and 204 for success. Remember that
    # JSONDecodeError inherits from ValueError. Change stock only on
    # success. Log one event per call, INFO on success and WARNING on
    # either rejection. Use the exact message "stock N" where N is the
    # integer status. Never log text or counts. Do not change log settings.
    # Example with initial count 8 and '{"available":0}' gives (204, None),
    # sets the count to 0 and records "stock 204" at INFO.
    raise NotImplementedError


class StockTests(unittest.TestCase):
    # TODO (25–55 min) Set up fresh stock and a named logger per test.
    # Use assertLogs to check exact message, severity and number of records.
    # Test 0, 50, repeated updates, malformed JSON, wrong shape, extra
    # keys, negatives, 51, true, a float and a quoted number. Verify an
    # invalid update preserves a preceding success. Explain why exception
    # order matters and why assertLogs alone cannot test a custom formatter.
    def test_pending(self):
        self.fail("Write stock tests")


if __name__ == "__main__":
    unittest.main()

# /40 · parsing and contract 10, status and state 10, event discipline 8,
# assertions and boundary cases 10, evidence and explanation 2.
