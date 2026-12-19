"""HW-031 · Branch count validation · 30 minutes, open-book
Due Mon Apr 19, 2027 by 11:59 p.m. CT.
Submit submissions/hw_031/hw_031.py with tests and reasoning in comments.
Use only the small synthetic strings described below. No files or database.

The input is a Python str. Assume unique JSON object keys. Meridian's
classroom rule is a maximum of 96 characters including whitespace.
Accept only an object with exactly two keys, branch and copies.
Branch must be "Bay" or "Lake". Copies must be an integer 0 through 9.
Reject Booleans, fractions and strings in the count field.
"""
import json
import unittest


def parse_count(text):
    # TODO (12 min) Reject oversized text before decoding. Return None
    # for malformed JSON or any rule failure. Return (branch, copies)
    # for valid input. Do not log the message or error details.
    # Example: '{"branch":"Lake","copies":0}' gives ("Lake", 0).
    raise NotImplementedError


class RecordTests(unittest.TestCase):
    # TODO (12 min) Cover valid endpoints, exact size, oversized input,
    # malformed JSON, other shapes, wrong keys, unsupported branch,
    # a Boolean, a float and a count outside the allowed range.
    def test_pending(self):
        self.fail("Replace with independent tests")


# TODO (6 min) Sketch a fixed INSERT with placeholders and separate
# values for accepted data. Explain why a size test, a schema check
# and parameter binding have different jobs.

if __name__ == "__main__":
    unittest.main()
