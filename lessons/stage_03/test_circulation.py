"""Starter checks. Add at least eight methods from the project brief."""

from io import StringIO
import json
import unittest

from circulation import close_logger, desk_logger, handle, open_desk


class DeskTests(unittest.TestCase):
    def setUp(self):
        self.db = open_desk()
        self.addCleanup(self.db.close)
        self.events = StringIO()
        self.addCleanup(self.events.close)
        self.log = desk_logger(self.events)
        self.addCleanup(close_logger, self.log)

    def request(self, role, book, action):
        raw = json.dumps({"book": book, "action": action})
        return handle(self.db, role, raw, self.log)

    def history(self):
        return self.db.execute(
            "SELECT book, action FROM history ORDER BY seq").fetchall()

    def test_reader(self):
        result = self.request("reader", "BK-01", "check")
        self.assertEqual(result, (200, {"book": "BK-01", "available": 1}))
        self.assertEqual(self.history(), [])

    def test_last_copy(self):
        self.assertEqual(self.request("clerk", "BK-01", "lend"),
                         (200, {"book": "BK-01", "available": 0}))
        self.assertEqual(self.request("clerk", "BK-01", "lend"),
                         (409, {"error": "conflict"}))
        self.assertEqual(self.history(), [("BK-01", "lend")])

    def test_event(self):
        self.request("reader", "BK-01", "lend")
        self.assertEqual(json.loads(self.events.getvalue()),
                         {"event": "circulation", "status": 403, "level": "WARNING"})

    # TODO Add independent tests for the remaining behavior and failure paths.


if __name__ == "__main__":
    unittest.main()
