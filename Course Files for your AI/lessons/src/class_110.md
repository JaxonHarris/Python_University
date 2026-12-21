---
format: deep
prereq: Lesson 109 (identifying a repeated command), Lesson 106 (handling exceptions) and basic SQL `CREATE TABLE`, `INSERT`, `UPDATE` and `SELECT`.
recall-answer: The worker answers **unavailable**, the outcome stored for R3, and changes no stock. It checks the **receipt** before stock because a delayed copy is a replay of the original command: checking stock first would reserve a copy that the visitor was already told was unavailable.
recall-check: ["unavailable", "receipt|stored|original|replay"]
---
**What you'll be able to do after this lesson**

- Explain what a transaction is, and what `COMMIT` and `ROLLBACK` each do.
- Open explicit transactions in Python 3.12's `sqlite3` with `isolation_level=None` and `BEGIN`.
- Predict the database state after an error interrupts the second of two writes.
- Spot a write that sits outside the transaction boundary and can't be rolled back.
- Use `rowcount` to tell whether a conditional `UPDATE` changed a row.

**Recall · 2 minutes** In Lesson 109, R3 asked for Elm and stored the outcome `unavailable`. Elm is restocked, and then a delayed copy of R3 arrives. What should the worker answer, and why does it consult the receipt before it looks at stock?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: two changes, one promise

A reservation makes two changes: it takes one copy out of stock, and it records a receipt for the operation key. A worker reduces stock and then fails before recording the receipt.

What will the next worker think when it sees the same key? It finds no receipt, so by Lesson 109's rules the key looks new. It reduces stock a second time. One visitor has now cost the shelf two copies.

Today you'll make two SQLite writes succeed or fail together, and verify the state after an interruption.

## 1 · Draw a transaction boundary

A **transaction** groups changes into a unit. In this exercise, `COMMIT` makes all of its changes visible as a completed operation. `ROLLBACK` undoes the changes made since the transaction began. Put the receipt and the stock change in the same database and the same transaction, so that either both exist or neither does. Keep unrelated work outside.

Use one connection to a private in-memory database. `sqlite3.connect(":memory:")` creates a database that lives only inside that connection. No database file is created, and closing the connection discards the database.

In Python 3.12's default legacy transaction mode, `isolation_level=None` disables implicit transaction opening. Each statement outside a transaction is committed on its own as soon as it runs. We explicitly issue `BEGIN`, `COMMIT` and `ROLLBACK` as SQL, so every boundary is visible in the code. The connection's `in_transaction` attribute is `True` between `BEGIN` and the matching `COMMIT` or `ROLLBACK`.

**Predict.**

```quiz
With `isolation_level=None`, when does a transaction start?
- Automatically before every `UPDATE` or `INSERT`
- When the connection opens
* Only when our code executes `BEGIN`
```

```quiz
What does `ROLLBACK` undo?
* The changes made on this connection since the transaction's `BEGIN`
- Every change since the connection opened
- Only the statement that raised the error
```

## 2 · Interrupt the second write

Predict the quantity after a duplicate primary key interrupts the transaction. Notice which statement created the original row.

```python
import sqlite3

db = sqlite3.connect(":memory:", isolation_level=None)
db.execute("CREATE TABLE bins(code TEXT PRIMARY KEY, qty INTEGER)")
db.execute("INSERT INTO bins VALUES ('A', 2)")
db.execute("BEGIN")
try:
    db.execute("UPDATE bins SET qty = qty - 1 WHERE code = 'A'")
    db.execute("INSERT INTO bins VALUES ('A', 9)")
    db.execute("COMMIT")
except sqlite3.IntegrityError:
    db.execute("ROLLBACK")
print(db.execute("SELECT qty FROM bins WHERE code = 'A'").fetchone())
db.close()
```

The original row predates `BEGIN`: the first `INSERT` ran outside any transaction, so it was committed at once. The decrement inside the transaction sets the quantity to 1. The duplicate insert then violates the primary key constraint, and `execute` raises `sqlite3.IntegrityError`, so `COMMIT` never runs.

SQLite cancels only the failing statement. The transaction stays open, with the decrement still pending, which is why the handler must issue `ROLLBACK` itself. The rollback undoes the preceding decrement, leaving a single row with quantity two, and `fetchone()` returns the one-element tuple `(2,)`.

The exception was deliberately induced to stand in for "the worker failed between the two writes". An arbitrary integrity error does not prove a successful replay: a constraint can fail for many reasons, so a replay must still be confirmed by looking up the key and comparing the original payload.

**Predict.**

```quiz
What does the `print` line show?
- `(1,)`: the decrement was already applied
* `(2,)`: the rollback undid the decrement, and the original row was committed before `BEGIN`
- `None`: the rollback removed the row
```

```quiz
Just after the duplicate `INSERT` raises, before the handler runs, what is `db.in_transaction`?
- `False`: SQLite rolled everything back automatically
- `False`: the error committed the decrement
* `True`: the failed statement was cancelled, but the transaction is still open
```

## 3 · Trace a clean commit

Change the second insert to a different code on paper, such as `('B', 9)`, and follow the successful path. Draw the rows before `BEGIN` and after `COMMIT`: before, only A with quantity 2; after, A with quantity 1 and B with quantity 9.

Now move the decrement **before** `BEGIN` and restore the duplicate. The decrement now runs outside any transaction, so it is committed the moment it runs. The rollback can only undo work done since `BEGIN`, which is nothing here. The quantity stays at 1 even though the operation failed. Rolling back would leave incorrect stock: a copy is gone, and no receipt explains where it went.

**Predict.**

```quiz
The decrement runs before `BEGIN`, and the duplicate insert inside the transaction fails. After `ROLLBACK`, what is A's quantity?
* 1: the decrement was already committed outside the transaction
- 2: the rollback undoes every recent change
- 9: the duplicate row replaced the original
```

## 4 · Worked example: where the boundary sits

Each case below starts with bin A at quantity 2 and a stored receipt R1. The worker then tries to decrement A and record a receipt. In `inside`, the receipt insert reuses R1 and fails. In `before`, the decrement also runs before `BEGIN`. Predict all three lines, then press **Show example output**.

```runbox
# Worked example: where the transaction boundary sits
import sqlite3

cases = [("clean", "R2", False), ("inside", "R1", False), ("before", "R1", True)]
for name, key, early in cases:
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE bins(code TEXT PRIMARY KEY, qty INTEGER)")
    db.execute("CREATE TABLE receipt(k TEXT PRIMARY KEY, code TEXT)")
    db.execute("INSERT INTO bins VALUES ('A', 2)")
    db.execute("INSERT INTO receipt VALUES ('R1', 'A')")
    if early:
        db.execute("UPDATE bins SET qty = qty - 1 WHERE code = 'A'")
    db.execute("BEGIN")
    try:
        if not early:
            db.execute("UPDATE bins SET qty = qty - 1 WHERE code = 'A'")
        db.execute("INSERT INTO receipt VALUES (?, 'A')", (key,))
        db.execute("COMMIT")
        status = "committed"
    except sqlite3.IntegrityError:
        db.execute("ROLLBACK")
        status = "rolled back"
    qty = db.execute("SELECT qty FROM bins WHERE code = 'A'").fetchone()[0]
    count = db.execute("SELECT COUNT(*) FROM receipt").fetchone()[0]
    print(f"{name:6} {status:11} qty={qty} receipts={count} open={db.in_transaction}")
    db.close()
```

```output
clean  committed   qty=1 receipts=2 open=False
inside rolled back qty=2 receipts=1 open=False
before rolled back qty=1 receipts=1 open=False
```

`clean` commits both writes: one copy leaves stock and one new receipt explains it. `inside` rolls both back, so the state is exactly what it was before the attempt, and a retry can safely start over. `before` is the broken boundary: stock dropped, but no new receipt exists, so a retry would find no evidence and decrement again. In every case `open=False`, because each path ended its transaction with `COMMIT` or `ROLLBACK`.

Now change the first `INSERT INTO bins` to start A at quantity 0 and predict all three lines before you run it. The plain `qty - 1` has no business condition, so watch what happens to an empty bin.

**Predict.**

```quiz
Which case would lead a retry to decrement stock a second time?
- `inside`: the receipt insert failed
* `before`: stock changed but no receipt records it
- `clean`: it committed both writes
```

## 5 · Transactions on one card

| Code | What it does here |
|---|---|
| `sqlite3.connect(":memory:", isolation_level=None)` | private database; no implicit transactions |
| `db.execute("BEGIN")` | starts a transaction |
| `db.execute("COMMIT")` | makes every change since `BEGIN` visible as one completed unit |
| `db.execute("ROLLBACK")` | undoes every change since `BEGIN` |
| `db.in_transaction` | `True` while a transaction is open |
| `cursor.rowcount` | number of rows changed by an `UPDATE` |

The rule for the day: **put the stock change and the receipt inside one `BEGIN` ... `COMMIT`, and roll back on failure. Anything that ran before `BEGIN`, or outside the database, is not undone.**

**Independent practice** Write an `UPDATE` with a bound book code that decrements only when the quantity is positive, for example `... SET qty = qty - 1 WHERE code = ? AND qty > 0`. Use the returned cursor's `rowcount` to distinguish one updated row from zero. Test an empty bin. Assume known codes here. Then explain how an unknown code could otherwise resemble an empty one: both match no row, so both report a `rowcount` of 0.

```quiz
A conditional `UPDATE ... WHERE code = ? AND qty > 0` reports `rowcount` 0. What do you know?
- The update failed with an error
- The bin was decremented to zero
* No row matched
? The bin was empty, or the code doesn't exist.
```

## 6 · Exit ticket

In two or three sentences: **Name the two changes that belong in a reservation transaction. Name one external effect that a database rollback cannot undo.** Save your answer to `submissions/lesson_110_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Transaction control](https://docs.python.org/3.12/library/sqlite3.html#transaction-control) in the `sqlite3` documentation. Read the part on transaction control through the `isolation_level` attribute, and find what `isolation_level=None` changes. Pairs with Sections 1 and 2.

**Coming up:** HW-040, replaying a ticket request, is due **{date:homework-HW-040}, 11:59 p.m. CT**. On {date:class-L111}, continue with [Lesson 111: recover after a lost reply](class_111.html).

Python 3.12 · SQLite transaction control | https://docs.python.org/3.12/library/sqlite3.html#transaction-control
