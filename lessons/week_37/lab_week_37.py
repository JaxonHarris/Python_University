"""Pack 37 lab · Meridian reservation ledger
Saturday Sep 4, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_37.py with tests, results and a decision note in comments.

Use the supplied single in-memory SQLite connection per test. No disk,
threads, external services or real people. Keys and books are strings.
Assume known books only. Store both successful and unavailable outcomes.
"""
import sqlite3
import unittest


def setup_db():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE stock(book TEXT PRIMARY KEY, qty INTEGER)")
    db.execute("CREATE TABLE receipt(k TEXT PRIMARY KEY, book TEXT, result TEXT)")
    db.executemany("INSERT INTO stock VALUES (?, ?)", [("Elm", 2), ("Iris", 0)])
    return db


def reserve(db, key, book, interrupt=False):
    # TODO (25–40 min) Use explicit BEGIN and COMMIT. Bind SQL values.
    # If a receipt exists, return its stored result for the same book,
    # or raise ValueError for a conflict. Otherwise decrement positive
    # stock once for "reserved", or use "unavailable" for zero stock.
    # When interrupt is True on a new successful reservation, raise
    # RuntimeError after decrement and before inserting the receipt.
    # Roll back on exceptions and re-raise. Leave no transaction open.
    # Example K1 for Elm twice yields "reserved" twice with one copy left.
    raise NotImplementedError


class LedgerTests(unittest.TestCase):
    # TODO (25–35 min) Use setup_db and register db.close with addCleanup.
    # Ignore one success reply and replay it. Check stock and row counts.
    # Exercise distinct keys, conflict, unavailable replay after restock,
    # rollback at the interruption and recovery with the same key.
    def test_ledger(self):
        self.fail("Check state on both sides of the commit")


# TODO (10–15 min) Report results and explain in 100 words what the
# worker can recover after reply loss, connection loss or a separate
# notification failure. Keep these outcomes distinct.
if __name__ == "__main__":
    unittest.main()
