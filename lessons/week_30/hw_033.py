"""HW-033 · Response envelope checks · 30 minutes, open-book
Due Wed Apr 28, 2027 by 11:59 p.m. CT.
Submit submissions/hw_033/hw_033.py with tests and trace notes in comments.

Use only synthetic lists of dictionaries with a type key. Our simplified
HTTP contract requires one http.response.start first, then one or more
http.response.body events. Assume every start has integer status and every
body has bytes in body. Optional more_body is Boolean and defaults to
False. It must be True on each nonfinal body and False on the final one.
No other event types, trailers or extensions in this classroom contract.
"""
import unittest

SAMPLE = [
    {"type": "http.response.start", "status": 200},
    {"type": "http.response.body", "body": b"o", "more_body": True},
    {"type": "http.response.body", "body": b"k"},
]


def unpack(events):
    # TODO (12 min) Return (status, joined_body_bytes), for example
    # (200, b"ok") for SAMPLE. Raise ValueError for invalid ordering,
    # missing events, unexpected types or inconsistent completion flags.
    # Preserve inputs. Empty bytes are a valid final chunk.
    raise NotImplementedError


class EnvelopeTests(unittest.TestCase):
    # TODO (12 min) Test a split response, one empty chunk, no start,
    # duplicate start, no body, early finish and unfinished final chunk.
    def test_pending(self):
        self.fail("Replace with independent cases")


# TODO (6 min) Compare this response to WSGI status and body delivery.
# Explain why sending a start event alone does not finish this response.

if __name__ == "__main__":
    unittest.main()
