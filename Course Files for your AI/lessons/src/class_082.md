---
format: deep
prereq: Lesson 081 (caching and stale results), plus earlier work with `json`, parameterized SQLite statements, sets and exception handling.
recall-answer: C evicts **B**. The second request for A was a **hit**, and a hit counts as a use, so A became the newest entry and B became the **least recently used**. That is why the final B had to be built again.
recall-check: ["\\bb\\b", "least recent|lru|hit|recent|used|refresh"]
---
**What you'll be able to do after this lesson**

- Explain why an untrusted pickle must be refused **before** loading, not checked afterwards.
- Validate a decoded JSON record against a small schema: exact fields, allowed values and an integer range.
- Reject a Boolean where an integer is required, even though `bool` is a subclass of `int`.
- Insert an accepted value with a `?` placeholder, and say what a placeholder does **not** protect.
- Design a rejection path that limits size first and records only a reason category.

**Recall · 2 minutes** In Lesson 081, a two-entry LRU cache received A, B, A, C, B. Which key did C evict, and why that one?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a report from a branch

Meridian Library accepts a small report from each branch. A record contains a branch name and a copy count, such as `{"branch": "Bay", "copies": 3}`, and an accepted record goes into a SQLite table.

Two different jobs happen on the way in. **Decoding** turns text into Python values; it knows nothing about Meridian's rules. **Validation** enforces the business rule: which fields, which branches, which counts. Today you'll decide where to reject an input, and where to bind an accepted value to a database statement.

## 1 · Choose the representation first

The format you accept decides how much damage a hostile message can do before you see it.

- **Pickle** can reconstruct arbitrary Python objects, and it may **invoke code during loading**. A malicious pickle can run its payload inside `pickle.loads` itself, so checking the resulting dictionary afterwards comes too late. Refuse untrusted pickle data before deserialization.
- **JSON** decodes into ordinary data only: dicts, lists, strings, numbers, `True`, `False` and `None`. Decoding can still consume substantial time and memory on a huge input, so **limit the message size before parsing**, and apply a **schema** after parsing.

Meridian's schema for this lesson assumes a bounded synthetic message with unique field names:

- Exactly two fields, `branch` and `copies`. A missing field or an extra field fails.
- `branch` must be one of the approved names.
- `copies` must be an `int` from 0 to 9.

One trap: JSON `true` decodes to Python `True`, and `bool` is a subclass of `int`, so `isinstance(True, int)` is `True`. For an integer-only rule, check the exact type: `type(value) is int`.

**Predict.**

```quiz
A program loads an unknown pickle file and then checks that the result is a dict with the right fields. Why is that too late?
- Pickle files are always too large to check
- The check would reject valid dictionaries
* Loading can already run code chosen by the file's author, before any check runs
```

```quiz
`value = json.loads("true")`. What does `isinstance(value, int)` return?
* `True`, because `bool` is a subclass of `int`
- `False`, because `True` is a Boolean
- `TypeError`
```

## 2 · Validate before writing

Predict which records reach the database. The apostrophe belongs to the branch name, `O'Hill`. A placeholder keeps a value separate from the statement text.

```python
import json
import sqlite3
def valid(row):
    return (type(row) is dict and set(row) == {"branch", "copies"}
            and row["branch"] in ("Bay", "O'Hill")
            and type(row["copies"]) is int
            and 0 <= row["copies"] <= 9)
records = json.loads("""[{"branch":"Bay","copies":true},
                         {"branch":"O'Hill","copies":0}]""")
db = sqlite3.connect(":memory:")
try:
    db.execute("CREATE TABLE report (branch TEXT, copies INTEGER)")
    for row in records:
        if valid(row):
            db.execute("INSERT INTO report VALUES (?, ?)",
                       (row["branch"], row["copies"]))
    print(db.execute("SELECT * FROM report").fetchall())
finally:
    db.close()
```

Only `[("O'Hill", 0)]` is printed. The Bay record has the right fields and an approved branch, but its count is the Boolean `True`, and `type(True) is int` is `False`. A truthiness check such as `if row["copies"]:` would get both records wrong: it would reject the valid zero and accept `True`.

The apostrophe needs no escaping, because the `?` placeholder sends `O'Hill` to SQLite as a value, never as part of the SQL text. The example reads inside the same transaction, and the temporary `:memory:` database disappears on `close`.

**Predict.**

```quiz
Why does the O'Hill record with `copies` equal to 0 pass `valid`?
- 0 is falsy, so the range check is skipped
* `type(0) is int` is `True` and `0 <= 0 <= 9`, so every condition holds
- The apostrophe is removed by `json.loads`
```

```quiz
Suppose `valid` used `isinstance(row["copies"], int)` instead of `type(...) is int`. What would the query print?
- `[("O'Hill", 0)]`, unchanged
- A `TypeError` during the insert
* `[('Bay', 1), ("O'Hill", 0)]`
? `True` passes and SQLite stores it as 1.
```

## 3 · Identify each protection

A **fixed SQL statement with bound parameters** prevents a submitted value from changing the statement's structure: whatever the branch name contains, it stays a value. Binding is one protection, and it is not the others:

- It cannot enforce the **allowed branch list**, the **numeric range** or the caller's **permission** to write. Those belong to application policy and validation.
- A placeholder stands for a **value** only. It cannot choose a column name or a sort direction. If the caller may choose a sort field, **map approved choices to fixed statements**, for example `{"branch": "... ORDER BY branch"}`, and reject anything not in the map.

Now trace two more records on paper: one with a missing count, `{"branch": "Bay"}`, and one with an extra field. In both, `set(row) == {"branch", "copies"}` is `False`, and `and` **short-circuits**: Python never evaluates `row["copies"]`, so the missing key can't raise `KeyError`. Then decide whether a production import should reject a whole batch on one bad record, or accept the good ones and return a per-record rejection count.

**Predict.**

```quiz
A branch name contains an apostrophe. How should it enter the `INSERT`?
* Bind it as a parameter with a `?` placeholder
- Build the SQL with an f-string and double the apostrophe
- Remove the apostrophe before inserting
```

```quiz
In `valid({"branch": "Bay"})`, why is there no `KeyError` for `copies`?
- `type(row) is dict` catches the missing key
* `and` stops at the first false condition, the field-set check
- `set(row)` adds the missing key with value `None`
? `row["copies"]` is never read.
```

## 4 · Worked example: one checked path from text to table

This wrapper takes one short JSON string and returns either a valid row or a **reason category**. It rejects oversize text before decoding, handles `JSONDecodeError`, rejects a decoded list, and tests counts 0, 9, 10, `true` and `2.5`. Accepted rows are bound with placeholders, and the sort order comes from a fixed map. Predict all three lines, then press **Show example output**.

```runbox
# Worked example: one checked path from text to table
import json
import sqlite3

LIMIT = 64
BRANCHES = ("Bay", "O'Hill")
ORDER = {"branch": "SELECT * FROM report ORDER BY branch",
         "copies": "SELECT * FROM report ORDER BY copies DESC"}

def check(text):
    if len(text) > LIMIT:
        return "too long"
    try:
        row = json.loads(text)
    except json.JSONDecodeError:
        return "not json"
    if type(row) is not dict or set(row) != {"branch", "copies"}:
        return "wrong shape"
    if row["branch"] not in BRANCHES:
        return "unknown branch"
    if type(row["copies"]) is not int or not 0 <= row["copies"] <= 9:
        return "bad count"
    return row

messages = ['{"branch":"Bay","copies":0}', '{"branch":"Bay","copies":9}',
            '{"branch":"Bay","copies":10}', '{"branch":"Bay","copies":true}',
            '{"branch":"Bay","copies":2.5}', '{"branch":"O\'Hill","copies":4}',
            '[1, 2]', '{"branch":"Bay"', '{"branch":"Bay"}', "x" * 80]
db = sqlite3.connect(":memory:")
try:
    db.execute("CREATE TABLE report (branch TEXT, copies INTEGER)")
    reasons = {}
    for text in messages:
        result = check(text)
        if isinstance(result, dict):
            db.execute("INSERT INTO report VALUES (?, ?)",
                       (result["branch"], result["copies"]))
        else:
            reasons[result] = reasons.get(result, 0) + 1
    print(reasons)
    print(db.execute(ORDER["copies"]).fetchall())
    print(db.execute("SELECT copies FROM report WHERE branch = ?",
                     ("O'Hill",)).fetchall())
finally:
    db.close()
```

```output
{'bad count': 3, 'wrong shape': 2, 'not json': 1, 'too long': 1}
[('Bay', 9), ("O'Hill", 4), ('Bay', 0)]
[(4,)]
```

Three records are accepted: counts 0 and 9 for Bay, and 4 for O'Hill. The three bad counts are 10 (out of range), `true` (a `bool`) and `2.5` (a `float`). The list `[1, 2]` and the record missing `copies` both have the wrong shape; the unfinished object is not JSON; the 80-character string is refused before `json.loads` ever sees it. The log keeps only the reason categories, never the original text. The caller picked the `"copies"` sort by name, but the SQL came from the fixed map.

Now add `'{"branch":"Lake","copies":1}'` and `'{"branch":"Bay","copies":3,"note":"x"}'` to the list, and predict the new `reasons` line.

## 5 · Boundaries on one card

**Predict.**

```quiz
Which problem does a bound `?` parameter prevent on its own?
- A count of 10 where the limit is 9
- A branch that is not on the approved list
* A submitted value changing the structure of the SQL statement
```

| Step | Protects against | Does not cover |
|---|---|---|
| refuse untrusted pickle | code run while loading | anything after loading |
| size limit before `json.loads` | huge inputs eating time and memory | field rules |
| schema: exact fields, `type(...) is int`, range | wrong shape, `True`, `2.5`, 10 | who may write |
| `?` placeholders | a value changing the SQL structure | allowed values, ranges, permission |
| fixed statement map | caller-chosen column names | values inside the statement |

The rule for the day: **limit and decode, then validate against the schema, then bind. Each step blocks a different problem, and none of them replaces the others.**

**Independent practice** Design your own wrapper for a single short JSON string. Reject oversize input before decoding, handle `JSONDecodeError` and reject a decoded list. Test counts of zero, nine, ten, `true` and `2.5` in JSON. Record only a reason category when the message fails, and keep the original input out of routine logs. Then write two sentences on whether a production import should reject a whole batch or return a per-record rejection count.

## 6 · Exit ticket

In two or three sentences: **Name one problem prevented by a bound SQL value and another that requires schema validation. Explain why untrusted pickle data should be refused before deserialization.** Save your answer to `submissions/lesson_082_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [How to use placeholders to bind values in SQL queries](https://docs.python.org/3.12/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries) in the `sqlite3` documentation. Read why string formatting is unsafe, and the difference between `?` and named placeholders. Then skim the red warning at the top of the [`pickle`](https://docs.python.org/3.12/library/pickle.html) page. Pairs with Sections 1 and 3.

**Coming up:** HW-030, the batch checkpoint generator from Pack 27, is due **{date:homework-HW-030}, 11:59 p.m. CT**. HW-031, branch count validation, is due **{date:homework-HW-031}, 11:59 p.m. CT**; its `parse_count` builds directly on today's wrapper. On {date:class-L083}, continue with [Lesson 083: choose a verification mechanism](class_083.html).

Python 3.12 · Bind values with placeholders | https://docs.python.org/3.12/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries
