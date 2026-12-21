---
format: deep
prereq: Lesson 109 (identifying a repeated command), Lesson 110 (committing related writes together) and SQL `SELECT` with `fetchone()`.
recall-answer: It prints **`(2,)`**. The original row was committed before `BEGIN`, and the **rollback** undid the decrement made inside the transaction after the duplicate insert raised `IntegrityError`.
recall-check: ["2", "roll ?back|undo|undid|undone"]
---
**What you'll be able to do after this lesson**

- Tell a failure before `COMMIT` from a reply lost after `COMMIT`.
- Use a stored receipt as evidence to choose a recovery path.
- Bind a value to a `?` placeholder with a one-element tuple, and explain why the comma matters.
- State the assumptions under which a missing receipt means a key is new.
- Write a replay test that checks stored state, not just return values.

**Recall · 2 minutes** In Lesson 110, the decrement ran after `BEGIN`, and the duplicate `INSERT` then raised `IntegrityError`. What did the final `print` show for bin A, and why?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: did the commit happen?

A desk reports a timeout after sending R7, a request to reserve Elm. From the desk's side, two very different failures look identical. The worker may have stopped **before** `COMMIT`, so nothing happened. Or it may have committed and then lost the reply **afterward**, so the reservation exists and only the answer went missing.

Recall which changes survive a rollback: none of the work done since `BEGIN`. Today you'll use a receipt to choose a recovery path, and test the difference between those two failures.

## 1 · Look for evidence

Consider a single worker with a healthy connection and no unfinished transaction. The worker can't remember what happened to the lost attempt, but the ledger can:

- If an interruption rolled back all changes, there is no receipt, and stock is unchanged. The command can be processed again.
- If the transaction committed and only the reply was lost, the receipt supplies the original outcome. Compare the stored payload with the incoming one before returning it: the same item means a replay, and a different item means a conflict.

Lesson 110's transaction is what makes this evidence trustworthy. Because the stock change and the receipt commit together, "no receipt" also means "no stock change".

If the ledger itself is unavailable, absence of evidence cannot establish that the key is new. A failed query is not an empty result. Pause and reconcile instead of processing the command again.

An in-memory exercise can demonstrate a lost reply while the connection stays open. It cannot demonstrate durability through a process crash: when the process ends, the connection closes and the in-memory database is gone.

**Predict.**

```quiz
R7 arrives again, and the healthy ledger holds a receipt `("Elm", "reserved")` for R7. The retry also asks for Elm. What should the worker do?
- Decrement stock again, because the desk never got a reply
- Reject it as a conflict
* Return `reserved` from the receipt, with no new stock change
```

```quiz
The query for R7's receipt raises an error because the ledger is unreachable. What should the worker conclude?
* Nothing yet: it can't tell whether R7 is new, so it should pause and reconcile
- R7 is new, because no receipt was found
- R7 is a replay, because the desk is retrying
```

## 2 · Recover a committed result

Here the earlier transaction has finished. We model the reply loss by ignoring the original result and reading the receipt again. Predict both lookups.

```python
import sqlite3

db = sqlite3.connect(":memory:", isolation_level=None)
db.execute("CREATE TABLE receipt(k TEXT PRIMARY KEY, item TEXT, result TEXT)")
db.execute("INSERT INTO receipt VALUES (?, ?, ?)", ("R7", "Elm", "reserved"))
query = "SELECT item, result FROM receipt WHERE k = ?"
for key in ["R7", "R8"]:
    row = db.execute(query, (key,)).fetchone()
    print(row)
db.close()
```

The first lookup yields the stored pair, printed as the tuple `('Elm', 'reserved')`. The second returns `None`, because no row matches R8 and `fetchone()` returns `None` when there are no more rows.

The comma in `(key,)` makes a one-element tuple for the placeholder. Without it, `(key)` is just the string `"R7"`, and `sqlite3` treats a string as a sequence of characters: two values for one `?`, so it raises `ProgrammingError` about the number of bindings. Binding keeps the SQL structure separate from the supplied value: the key is never pasted into the SQL text, so a strange key can't change what the query means.

A missing row here indicates a new key only under the healthy-ledger assumptions from Section 1.

**Predict.**

```quiz
What does the second loop pass print?
- An empty tuple `()`
* `None`
- A `KeyError`
? No receipt row has the key R8.
```

```quiz
What happens if `(key,)` is written as `(key)` for the key `"R7"`?
- It works the same, because the parentheses make a tuple
- The query matches keys starting with R
* `ProgrammingError`: the string supplies two bindings for one placeholder
```

## 3 · Locate the interruption

Sketch a timeline with five steps: `BEGIN`, decrement, receipt insert, `COMMIT` and send. Place a failure marker between the decrement and the insert. Then move it between `COMMIT` and send. For each placement, list the stock, the receipt count and the first step on retry. Assume an explicit rollback for the earlier failure.

| Failure point | Stock | Receipts | First step on retry |
|---|---|---|---|
| between decrement and insert | unchanged | 0 | look up the key, find nothing, process again |
| between `COMMIT` and send | one lower | 1 | look up the key, return the stored outcome |

In both cases the desk saw the same timeout. Only the ledger tells them apart.

**Predict.**

```quiz
The worker fails between `COMMIT` and send. Which changes survive?
* Both the stock decrement and the receipt
- Neither: the reply was never sent
- Only the receipt
```

## 4 · Worked example: where did the failure happen?

`attempt` runs the reservation in one transaction and can fail at either point on the timeline. After each attempt, the code reads the ledger the way a retry would. Predict both lines, then press **Show example output**.

```runbox
# Worked example: where did the failure happen?
import sqlite3

def setup():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE stock(item TEXT PRIMARY KEY, qty INTEGER)")
    db.execute("CREATE TABLE receipt(k TEXT PRIMARY KEY, item TEXT, result TEXT)")
    db.execute("INSERT INTO stock VALUES ('Elm', 2)")
    return db

def attempt(db, fail_at):
    db.execute("BEGIN")
    try:
        db.execute("UPDATE stock SET qty = qty - 1 WHERE item = ?", ("Elm",))
        if fail_at == "before insert":
            raise RuntimeError("worker stopped")
        db.execute("INSERT INTO receipt VALUES (?, ?, ?)", ("R7", "Elm", "reserved"))
        db.execute("COMMIT")
    except RuntimeError:
        db.execute("ROLLBACK")
        return None
    if fail_at == "before send":
        return None  # committed, but the reply was lost
    return "reserved"

for fail_at in ["before insert", "before send"]:
    db = setup()
    reply = attempt(db, fail_at)
    qty = db.execute("SELECT qty FROM stock WHERE item = ?", ("Elm",)).fetchone()[0]
    row = db.execute("SELECT item, result FROM receipt WHERE k = ?", ("R7",)).fetchone()
    retry = "process again" if row is None else "return " + row[1]
    print(f"{fail_at}: reply={reply} qty={qty} receipt={row} retry={retry}")
    db.close()
```

```output
before insert: reply=None qty=2 receipt=None retry=process again
before send: reply=None qty=1 receipt=('Elm', 'reserved') retry=return reserved
```

Both attempts give the desk the same thing: `reply=None`. The ledger is different. The early failure rolled back, so stock is still 2, no receipt exists, and processing again is safe. The late failure committed, so stock is 1 and the receipt holds the original outcome, which the retry returns without a second decrement.

Now add `"none"` to the list of failure points, so one attempt succeeds, and predict its line before you run it.

## 5 · Recovery on one card

| Evidence on a healthy ledger | What happened | Retry does |
|---|---|---|
| no receipt for the key | rolled back, or never started | process the command |
| receipt with the same item | committed; reply lost | return the stored outcome |
| receipt with a different item | key names another action | reject as a conflict |
| ledger unavailable | unknown | pause and reconcile |

The rule for the day: **a timeout tells you nothing about the commit. Look up the receipt with a bound key, and trust a missing row only when the ledger is healthy.**

**Independent practice** Use an in-memory receipt table. Write a helper that retrieves the stored outcome for the same item and raises `ValueError` for a mismatched item. Call it twice, then count rows. Add a second item with the same key to the test input. Explain why checking the return value alone cannot detect a repeated stock decrement: a worker that wrongly decremented twice would still reply `reserved` both times, so the test must also check stock and the receipt count.

```quiz
A test calls the reservation twice with the same key and checks that both replies are `reserved`. What can this test miss?
- A conflict: the replies would differ
* A second stock decrement: both replies look the same either way
- Nothing: matching replies prove idempotence
```

## 6 · Exit ticket

In two or three sentences: **Explain what can be promised about stock and receipts in one transaction. Why would sending a notification after commit require separate recovery reasoning?** Save your answer to `submissions/lesson_111_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [How to use placeholders to bind values in SQL queries](https://docs.python.org/3.12/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries) in the `sqlite3` documentation. Find why the page warns against building SQL with string formatting, and how a sequence of values matches `?` placeholders. Pairs with Section 2.

**Coming up:** HW-040, replaying a ticket request, is due **{date:homework-HW-040}, 11:59 p.m. CT**. The Pack 37 lab, a Meridian reservation ledger, and the Pack 37 quiz are on **{date:lab-Week-37}**. Pack 38 starts on {date:class-L112} with [Lesson 112: detect a change in outcomes](../week_38/class_112.html).

Python 3.12 · SQLite parameter binding | https://docs.python.org/3.12/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries
