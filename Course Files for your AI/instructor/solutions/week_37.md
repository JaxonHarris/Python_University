# HW-040
## Look for the key first
Labels: common
Two situations, two parts: a known key is a replay, and an unknown key is new. In the replay part, the branch is checked before anything is returned. The ledger is only changed in the last lines, so a conflict can never leave half a change behind.
```python
def ticket(ledger, key, branch):
    if key in ledger:
        saved_branch, number = ledger[key]
        if saved_branch != branch:
            raise ValueError(f"{key} was used for {saved_branch}")
        return number
    number = len(ledger) + 1
    ledger[key] = (branch, number)
    return number
```
## Fill the gap, then answer everyone alike
If the key is new, its entry is added first. After that, every request is a lookup, and there is only one place that returns a number. A new request passes the branch check too, but there it can never fail. Python works out `len(ledger) + 1` before it stores the entry, so the first number is 1.
```python
def ticket(ledger, key, branch):
    if key not in ledger:
        ledger[key] = (branch, len(ledger) + 1)
    saved_branch, number = ledger[key]
    if saved_branch != branch:
        raise ValueError("the same key came with another branch")
    return number
```
## Try the lookup and catch the miss
This version simply reads the entry. A `KeyError` means that the request is new. Python programmers use this style when the key is there most of the time. Only the lookup stands inside `try`, so the `ValueError` of a conflict is not touched by the `except`.
```python
def ticket(ledger, key, branch):
    try:
        saved_branch, number = ledger[key]
    except KeyError:
        number = len(ledger) + 1
        ledger[key] = (branch, number)
        return number
    if saved_branch != branch:
        raise ValueError(f"{key} belongs to {saved_branch}, not to {branch}")
    return number
```
## Look up or store in one step
Labels: preview L118
`setdefault` gives you the entry that is already there. If there is none, it stores the second value and gives you that one. So one line covers the new request and the replay, and only the conflict is left to check.
```python
def ticket(ledger, key, branch):
    saved_branch, number = ledger.setdefault(key, (branch, len(ledger) + 1))
    if saved_branch != branch:
        raise ValueError("the same key came with another branch")
    return number
```

# LAB-37
## Do all the work between BEGIN and COMMIT
Labels: common
Everything between `BEGIN` and `COMMIT` counts as one change. The `UPDATE` takes a copy only if there is one, and `rowcount` tells you whether that happened. On any error, `ROLLBACK` brings the old stock back, and a bare `raise` passes the same error on to the caller.
```python
def reserve(db, key, book, interrupt=False):
    db.execute("BEGIN")
    try:
        row = db.execute("SELECT book, result FROM receipt WHERE k = ?", (key,)).fetchone()
        if row is not None:
            saved_book, result = row
            if saved_book != book:
                raise ValueError(f"{key} was used for {saved_book}")
        else:
            changed = db.execute(
                "UPDATE stock SET qty = qty - 1 WHERE book = ? AND qty > 0", (book,)).rowcount
            if changed and interrupt:
                raise RuntimeError("interrupted before the receipt")
            result = "reserved" if changed else "unavailable"
            db.execute("INSERT INTO receipt VALUES (?, ?, ?)", (key, book, result))
        db.execute("COMMIT")
        return result
    except Exception:
        if db.in_transaction:
            db.execute("ROLLBACK")
        raise
```
## Separate the decision from the transaction
`decide` holds the rules of the desk, and `reserve` only opens, commits or rolls back. You can read each function without thinking about the other. The same frame of `BEGIN`, `COMMIT` and `ROLLBACK` could protect other work too.
```python
def decide(db, key, book, interrupt):
    row = db.execute("SELECT book, result FROM receipt WHERE k = ?", (key,)).fetchone()
    if row is not None:
        saved_book, result = row
        if saved_book != book:
            raise ValueError("the same key came with another book")
        return result
    changed = db.execute(
        "UPDATE stock SET qty = qty - 1 WHERE book = ? AND qty > 0", (book,)).rowcount
    if changed == 0:
        result = "unavailable"
    elif interrupt:
        raise RuntimeError("interrupted before the receipt")
    else:
        result = "reserved"
    db.execute("INSERT INTO receipt VALUES (?, ?, ?)", (key, book, result))
    return result


def reserve(db, key, book, interrupt=False):
    db.execute("BEGIN")
    try:
        result = decide(db, key, book, interrupt)
    except Exception:
        db.execute("ROLLBACK")
        raise
    db.execute("COMMIT")
    return result
```
## Read the stock, then write the new number
This version asks for the quantity first and then stores the smaller number. That is easy to follow, but it is safe only because nobody else can write between the two steps: the database has one connection here. The first version needs no such promise. In `finally`, an open transaction means that something went wrong.
```python
def reserve(db, key, book, interrupt=False):
    db.execute("BEGIN")
    try:
        receipt = db.execute("SELECT book, result FROM receipt WHERE k = ?", (key,)).fetchone()
        if receipt is None:
            stock = db.execute("SELECT qty FROM stock WHERE book = ?", (book,)).fetchone()
            result = "unavailable"
            if stock[0] > 0:
                db.execute("UPDATE stock SET qty = ? WHERE book = ?", (stock[0] - 1, book))
                if interrupt:
                    raise RuntimeError("interrupted before the receipt")
                result = "reserved"
            db.execute("INSERT INTO receipt VALUES (?, ?, ?)", (key, book, result))
        elif receipt[0] == book:
            result = receipt[1]
        else:
            raise ValueError("the same key came with another book")
        db.execute("COMMIT")
    finally:
        if db.in_transaction:
            db.execute("ROLLBACK")
    return result
```
