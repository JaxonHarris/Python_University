"""Additional checks for the reviewed instructor implementation only."""

import json
import sqlite3
from unittest.mock import patch

import circulation
from test_circulation import DeskTests as _Fixture


class ContractTests(_Fixture):
    def counts(self):
        return dict(self.db.execute("SELECT book, available FROM books"))

    def verify(self, raw, status, body, role="clerk"):
        before = self.counts(), self.history()
        self.events.seek(0)
        self.events.truncate()
        result = circulation.handle(self.db, role, raw, self.log)
        self.assertEqual(result, (status, body))
        self.assertIs(type(result[0]), int)
        self.assertFalse(self.db.in_transaction)
        if status != 200:
            self.assertEqual((self.counts(), self.history()), before)
        lines = self.events.getvalue().splitlines()
        self.assertEqual(len(lines), 1)
        level = "ERROR" if status == 500 else "WARNING" if status >= 400 else "INFO"
        self.assertEqual(json.loads(lines[0]),
                         {"status": status, "event": "circulation", "level": level})

    def test_roles(self):
        self.verify("{", 403, {"error": "forbidden"}, "guest")
        self.verify("null", 422, {"error": "invalid"}, "reader")
        self.verify('{"book":"BK-99","action":"return"}', 403,
                    {"error": "forbidden"}, "reader")
        self.verify('{"book":"BK-99","action":"check"}', 404,
                    {"error": "missing"}, "reader")

    def test_malformed(self):
        for raw in [None, b"{}", "{", "{}{}", "NaN", "-Infinity", "Infinity",
                    '{"book":"BK-02","book":"BK-01","action":"check"}',
                    '{"book":"BK-01","action":"check","actio\\u006e":"lend"}',
                    '{"x":{"a":0,"a":1}}']:
            with self.subTest(raw=raw):
                self.verify(raw, 400, {"error": "malformed"})

    def test_length(self):
        raw = '{"book":"BK-02","action":"check"}'
        self.verify(raw.ljust(160), 200, {"book": "BK-02", "available": 1})
        self.verify(raw.ljust(161), 400, {"error": "malformed"})

    def test_schema(self):
        for data in [None, [], {}, {"action": "check"}, {"book": "BK-02"},
                     {"book":"BK-02","action":"lend","role":"clerk"}]:
            self.verify(json.dumps(data), 422, {"error":"invalid"})
        for field, values in [
            ("book", ["BK-０１","BK-01\n","BK-1"," BK-01","bk-01",True,[],None,1]),
            ("action", ["LEND"," check","renew",False,{},[],3,None])
        ]:
            for value in values:
                data = {"book":"BK-01", "action":"check", field:value}
                with self.subTest(data=data):
                    self.verify(json.dumps(data), 422, {"error":"invalid"})

    def test_state(self):
        for action, n in [("lend",0), ("check",0), ("return",1), ("return",2)]:
            self.verify(json.dumps({"book":"BK-01","action":action}),
                        200, {"book":"BK-01","available":n})
            self.assertEqual(self.counts(), {"BK-01":n,"BK-02":1})
        self.verify('{"book":"BK-01","action":"return"}',409,{"error":"conflict"})
        self.assertEqual(self.history(), [("BK-01","lend"),("BK-01","return"),
                                          ("BK-01","return")])

    def test_zero(self):
        raw = '{"book":"BK-02","action":"lend"}'
        self.verify(raw, 200, {"book":"BK-02","available":0})
        self.verify(raw, 409, {"error":"conflict"})
        self.assertEqual(self.counts(), {"BK-01":1,"BK-02":0})

    def test_rollback(self):
        self.db.execute("DROP TABLE history")
        before = self.counts()
        self.assertEqual(self.request("clerk","BK-01","lend"),
                         (500, {"error":"storage"}))
        self.assertEqual(self.counts(), before)
        self.assertFalse(self.db.in_transaction)
        self.assertEqual(json.loads(self.events.getvalue()),
                         {"event":"circulation","status":500,"level":"ERROR"})

    def test_constraint(self):
        self.db.execute("CREATE UNIQUE INDEX one_action ON history(book)")
        self.request("clerk","BK-01","lend")
        self.verify('{"book":"BK-01","action":"return"}',500,{"error":"storage"})

    def test_programming_error(self):
        with patch.object(circulation, "apply_action", side_effect=RuntimeError("bug")):
            with self.assertRaises(RuntimeError):
                self.request("clerk", "BK-02", "check")

    def test_close(self):
        self.db.close()
        with self.assertRaises(sqlite3.ProgrammingError):
            self.db.execute("SELECT 1")


del _Fixture
