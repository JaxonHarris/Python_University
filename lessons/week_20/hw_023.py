"""HW-023 · Read-only catalog · 30 minutes, open-book
Due Wed Mar 17, 2027 by 11:59 p.m. CT.
Submit submissions/hw_023/hw_023.py with test results in comments.
Simulate requests using ordinary strings and synthetic dictionaries.
No sockets, web server, files or external services.
"""
import json
import unittest


def lookup(method, path, books):
    # TODO (15 min) Return (integer status, headers dictionary, body).
    # books maps exact paths to title strings. Check path first.
    # Missing path gives 404, empty headers and None.
    # A known path with any method except uppercase GET gives 405,
    # {"Allow": "GET"} and None. For GET return 200, a Content-Type
    # header of application/json and JSON text containing only the title
    # field. Never modify books.
    # Example for GET /books/4 with {"/books/4": "Atlas"} should decode
    # to {"title": "Atlas"}.
    raise NotImplementedError


class LookupTests(unittest.TestCase):
    # TODO (15 min) Check all three statuses, exact headers, decoded
    # success body, absent error bodies, unknown path with wrong method,
    # repeated reads and unchanged state. Explain why 405 needs Allow.
    def test_pending(self):
        self.fail("Write lookup tests")


if __name__ == "__main__":
    unittest.main()

# /20 · routing and statuses 6, headers and bodies 6, tests 6,
# explanation and evidence 2.
