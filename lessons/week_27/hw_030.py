"""HW-030 · Batch checkpoint generator · 30 minutes, open-book
Due Tue Apr 13, 2027 by 11:59 p.m. CT.
Submit submissions/hw_030/hw_030.py with tests and trace notes in comments.
Use fictional delivery sizes only. Assume nonnegative integers or None.
"""
import unittest


def batch(events):
    # TODO (12 min) Yield (deliveries, copies), initially (0, 0).
    # Each integer sent is one delivery, including zero. Add it to copies.
    # On None, return the number of deliveries without another ordinary
    # yield. Append "closed" once in finally whenever an already started
    # batch exits, even if closed early. Let unhandled exceptions escape.
    raise NotImplementedError


def session(events):
    # This supplied wrapper forwards operations to your generator.
    deliveries = yield from batch(events)
    yield ("done", deliveries)


class SessionTests(unittest.TestCase):
    # TODO (12 min) Check priming, zero, two deliveries, normal finish,
    # exhaustion, early close and an injected LookupError. Check events.
    # Example with a fresh events list: next(g) gives (0, 0),
    # g.send(4) gives (1, 4), g.send(None) gives ("done", 1).
    def test_pending(self):
        self.fail("Replace with independent expectations")


# TODO (6 min) Explain how the returned count reaches session. Compare
# closing a suspended session to finishing it by sending None.

if __name__ == "__main__":
    unittest.main()
