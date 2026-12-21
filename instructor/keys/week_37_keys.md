# Pack 37 · Instructor only

## HW-040 · 20 points

Award 5 for assignment, 5 for stable replays, 4 for conflict handling, 4 for state tests and 2 for explaining that branch-only identity merges independent actions.

```python
import unittest


def ticket(ledger, key, branch):
    if key in ledger:
        saved, number = ledger[key]
        if saved != branch:
            raise ValueError
        return number
    number = len(ledger) + 1
    ledger[key] = branch, number
    return number


class Cases(unittest.TestCase):
    def test_replay(self):
        ledger = {}
        self.assertEqual(ticket(ledger, "A", "Bay"), 1)
        self.assertEqual(ticket(ledger, "B", "Bay"), 2)
        self.assertEqual(ticket(ledger, "A", "Bay"), 1)
        self.assertEqual(ledger, {"A":("Bay",1), "B":("Bay",2)})

    def test_conflict(self):
        ledger = {"K":("Bay",1)}
        with self.assertRaises(ValueError):
            ticket(ledger, "K", "Hill")
        self.assertEqual(ledger, {"K":("Bay",1)})


unittest.main()
```

## Lab · 40 points

Award 10 for bound operations and atomic writes, 8 for stable replies and conflicts, 8 for rollback and recovery, 8 for tests and 6 for results and limits. A committed receipt allows reply recovery on the healthy connection. Closing it destroys the ledger. Separate notifications would need independent tracking and duplicate handling.

```python
import sqlite3
import unittest


def reserve(db, key, book, interrupt=False):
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


class Cases(unittest.TestCase):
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


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. No. Each intended action needs its own key even if the details match.
2. Reuse the original key so the worker can recognize a repeated command.
3. Reject the conflict and preserve the original receipt. The key already identifies another payload.
4. Return the original refusal. A deliberate new attempt requires a new key.
5. A rollback can then remove both changes together. A lone decrement would allow another deduction on retry.
6. No. The earlier statement already committed outside that transaction.
7. No. Other constraints can fail. Verify the key and original payload.
8. The committed receipt and corresponding stock change. The reply is a separate step.
9. Two success replies could hide two deductions. Inspect the actual effect.
10. No. The database is discarded and cannot establish earlier outcomes after reopening.

## Recovery

Use Q1–4 and ticket tests for identity, Q5–7 and interruption tests for transactions, and Q8–10 with the recovery note for evidence. Repeat with a refusal before restocking. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
