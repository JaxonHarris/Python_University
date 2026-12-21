# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Pack 37 lab · Meridian reservation ledger
Saturday Sep 11, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_37.py with tests, results and a decision note in comments.

Use the supplied single in-memory SQLite connection per test. No disk,
threads, external services or real people. Keys and books are strings.
Assume known books only. Store both successful and unavailable outcomes.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_37/lab_week_37.py and
#      work only in that copy.
#   2. Do Parts 1 to 3 in order. Every place you type is marked TODO:
#      TODO YOUR CODE for functions and tests, TODO ANSWER for the
#      answer spaces near the end. Answers are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_37/check_lab_week_37.py
#      It runs hidden checks on your functions, runs your own tests and
#      lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

import sqlite3
import unittest


def setup_db():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE stock(book TEXT PRIMARY KEY, qty INTEGER)")
    db.execute("CREATE TABLE receipt(k TEXT PRIMARY KEY, book TEXT, result TEXT)")
    db.executemany("INSERT INTO stock VALUES (?, ?)", [("Elm", 2), ("Iris", 0)])
    return db


# =====================================================================
# PART 1 · THE RESERVATION (25–40 min)


def reserve(db, key, book, interrupt=False):
    # YOUR CODE: Use explicit BEGIN and COMMIT. Bind SQL values.
    # If a receipt exists, return its stored result for the same book,
    # or raise ValueError for a conflict. Otherwise decrement positive
    # stock once for "reserved", or use "unavailable" for zero stock.
    # When interrupt is True on a new successful reservation, raise
    # RuntimeError after decrement and before inserting the receipt.
    # Roll back on exceptions and re-raise. Leave no transaction open.
    # Example K1 for Elm twice yields "reserved" twice with one copy left.
    db.execute("BEGIN")
    try:
        row = db.execute("SELECT book, result FROM receipt WHERE k=?", (key,)).fetchone()
        if row is not None:
            original, result = row
            if original != book:
                raise ValueError
        else:
            changed = db.execute("UPDATE stock SET qty=qty-1 WHERE book=? AND qty>0",
                                 (book,)).rowcount
            if changed and interrupt:
                raise RuntimeError
            result = "reserved" if changed else "unavailable"
            db.execute("INSERT INTO receipt VALUES (?,?,?)", (key, book, result))
        db.execute("COMMIT")
        return result
    except Exception:
        if db.in_transaction:
            db.execute("ROLLBACK")
        raise


# =====================================================================
# PART 2 · YOUR TESTS (25–35 min)


class LedgerTests(unittest.TestCase):
    # YOUR CODE: replace test_ledger with at least three test
    # methods. Use setup_db and register db.close with addCleanup.
    # Ignore one success reply and replay it. Check stock and row
    # counts. Exercise distinct keys, conflict, unavailable replay after
    # restock, rollback at the interruption and recovery with the same
    # key.
    # Run them with:  python3 lab_week_37.py -v
    def setUp(self):
        self.db = sqlite3.connect(":memory:", isolation_level=None)
        self.addCleanup(self.db.close)
        self.db.execute("CREATE TABLE stock(book TEXT PRIMARY KEY, qty INTEGER)")
        self.db.execute("CREATE TABLE receipt(k TEXT PRIMARY KEY, book TEXT, result TEXT)")
        self.db.executemany("INSERT INTO stock VALUES (?, ?)", [("Elm", 2), ("Iris", 0)])

    def check(self, elm, iris, receipts):
        self.assertFalse(self.db.in_transaction)
        self.assertEqual(dict(self.db.execute("SELECT * FROM stock")), {"Elm":elm,"Iris":iris})
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM receipt").fetchone(), (receipts,))

    def test_replay(self):
        reserve(self.db, "A", "Elm")
        self.assertEqual(reserve(self.db, "A", "Elm"), "reserved")
        self.check(1,0,1)
        with self.assertRaises(ValueError):
            reserve(self.db, "A", "Iris")
        self.check(1,0,1)
        self.assertEqual(reserve(self.db, "B", "Elm"), "reserved")
        self.check(0,0,2)

    def test_refusal(self):
        self.assertEqual(reserve(self.db, "A", "Iris"), "unavailable")
        self.db.execute("UPDATE stock SET qty=1 WHERE book='Iris'")
        self.assertEqual(reserve(self.db, "A", "Iris"), "unavailable")
        self.check(2,1,1)

    def test_interrupted(self):
        with self.assertRaises(RuntimeError):
            reserve(self.db, "A", "Elm", True)
        self.check(2,0,0)
        self.assertEqual(reserve(self.db, "A", "Elm"), "reserved")
        self.check(1,0,1)


# =====================================================================
# PART 3 · RESULTS AND RECOVERY NOTE (10–15 min)


# ANSWER: run python3 lab_week_37.py -v and record what you saw.
TESTS_RUN = 3   # the number in "Ran N tests"

# ANSWER: fill in each space below.

# On one fresh db = setup_db(), call reserve(db, "K1", "Elm") twice,
# then reserve(db, "K2", "Iris"), then reserve(db, "K1", "Iris").
# Record each result, or "ValueError" if it raised.
SEQUENCE_RESULTS = {
    "K1 Elm": "reserved",
    "K1 Elm again": "reserved",
    "K2 Iris": "unavailable",
    "K1 Iris": "ValueError",
}

# Stock after those four calls, as a dictionary.
FINAL_STOCK = {"Elm": 1, "Iris": 0}

# Number of receipt rows after those four calls.
RECEIPT_ROWS = 2

# In 100 words or fewer, explain what the worker can recover after reply
# loss, connection loss or a separate notification failure. Keep these
# outcomes distinct.
RECOVERY_NOTE = """
Reply loss: the receipt was committed, so the worker can safely retry
with the same key and receive the stored result without taking another
copy. Connection loss: this ledger lives in an in-memory database, so
closing the connection destroys it and nothing can be recovered; a real
system needs durable storage. Notification failure: a separate message
is not part of the transaction, so it needs its own tracking and
duplicate handling, while the reservation itself stays valid.
"""


if __name__ == "__main__":
    unittest.main()
