# Workshop 9 · Transactions and event records

After [Pack 20](../week_20/README.md) and [Workshop 8](client.md) · Python 3.9+ · Four 20-minute blocks and a 30-minute challenge. Use only the in-memory database and synthetic examples. Predict the rows and events before running each independent block.

Meridian transfers a copy between library branches. A successful operation must preserve the total. A failure after the first change must restore both balances. Each operation needs one outcome that a maintainer can find without exposing the original request.

## A · Read and change rows

SQLite runs inside the Python process. A connection manages the database session. A cursor issues SQL and reads results. A table defines columns and constraints. Here a primary key identifies each branch and the check rules out negative counts.

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as db:
    cur = db.cursor()
    cur.execute("CREATE TABLE stock (name TEXT PRIMARY KEY, n INTEGER NOT NULL CHECK(n >= 0))")
    with db:
        cur.executemany("INSERT INTO stock VALUES (?, ?)", [("Bay", 3), ("Hill", 1)])
        cur.execute("UPDATE stock SET n = n + ? WHERE name = ?", (2, "Hill"))
    cur.execute("SELECT name, n FROM stock ORDER BY name")
    print(cur.fetchone())
    print(cur.fetchall())
    with db:
        cur.execute("DELETE FROM stock WHERE name = ?", ("Bay",))
    print(cur.execute("SELECT n FROM stock WHERE name = ?", ("Bay",)).fetchone())
    cur.close()
```

Bind data through placeholders. The values tuple is separate from SQL syntax. A single bound argument needs a trailing comma in its tuple. Placeholders represent values. Choose identifiers such as column names from a fixed design. A fetchone call consumes one row or returns None. Fetchall takes the remaining rows. Use ORDER BY when order matters.

**Try it.** Insert a branch named O'Hill with a parameter. Predict whether the apostrophe changes SQL syntax. Compare a missing row with a row containing zero. Why would checking only the truthiness of a retrieved integer be misleading?

## B · Roll back a partial operation

The next example uses explicit transaction statements on a connection with isolation_level=None under the standard legacy transaction mode. The database lives only until the connection closes. In these examples the connection's context manager handles an open transaction at exit. The closing wrapper separately handles the connection lifetime.

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:", isolation_level=None)) as db:
    db.execute("CREATE TABLE books (id TEXT PRIMARY KEY, n INTEGER CHECK(n >= 0))")
    db.executemany("INSERT INTO books VALUES (?, ?)", [("A", 2), ("B", 0)])
    try:
        with db:
            db.execute("BEGIN")
            db.execute("UPDATE books SET n = n - 1 WHERE id = ?", ("A",))
            changed = db.execute("UPDATE books SET n = n + 1 WHERE id = ?", ("C",))
            if changed.rowcount != 1:
                raise LookupError("destination")
    except LookupError:
        print("rolled back")
    print(db.execute("SELECT id, n FROM books ORDER BY id").fetchall())
```

The second update matches no row. SQL treats that as a valid operation. The application raises before leaving the transaction, so the debit is undone. Catching and swallowing the exception inside the with block could commit the partial change. On Python versions with an explicit autocommit option, do not switch to autocommit=True and expect this context manager to roll back for you.

**Try it.** Replace the destination with B, predict both rows and check their sum. Make the debit too large. Catch sqlite3.IntegrityError outside the transaction and verify the original rows. Explain why two separate successful commits would be harder to undo.

## C · Route a structured event

A logger creates a LogRecord. A handler sends it to a destination. A formatter turns fields into a representation. Here a child passes accepted records to the parent handler. The parent stops further propagation. Run in a fresh scratch process.

```python
import json
import logging

class EventFormat(logging.Formatter):
    def format(self, record):
        event = {"level": record.levelname, "event": record.getMessage(),
                 "job": record.job, "source": record.name}
        return json.dumps(event, sort_keys=True)

class Memory(logging.Handler):
    def __init__(self):
        super().__init__()
        self.lines = []

    def emit(self, record):
        self.lines.append(self.format(record))

parent = logging.getLogger("meridian")
parent.propagate = False
child = logging.getLogger("meridian.stock")
child.setLevel(logging.INFO)
handler = Memory()
handler.setFormatter(EventFormat())
parent.addHandler(handler)
try:
    child.info("move %s", "complete", extra={"job": "J7"})
    print(handler.lines[0])
    print(json.loads(handler.lines[0])["job"])
finally:
    parent.removeHandler(handler)
    handler.close()
```

The child sets its own threshold. Parent logger thresholds are not checked again during propagation. Handler thresholds still apply. The formatter requires a job on every record reaching this handler. In a shared application provide defaults or restrict the handler to compatible events. A correlation identifier connects related events. Avoid raw request bodies. In a restricted diagnostic channel logger.exception inside an exception handler can capture exception information. A custom JSON formatter must explicitly include the desired diagnostic fields and apply disclosure rules.

**Try it.** Set the handler level to WARNING and change the first print to show the length of the list. Remove the second print. Compare INFO and WARNING calls. Trace a duplicate if the same handler is also attached to the child.

## D · Read a structlog pipeline on paper

The third-party structlog library can bind context once and transform event dictionaries through processors. This optional example assumes a fresh interpreter with structlog available. No installation is required for the paper trace.

```text
import json
import structlog

structlog.configure(
    processors=[structlog.processors.add_log_level,
                structlog.processors.JSONRenderer(sort_keys=True)],
    logger_factory=structlog.testing.ReturnLoggerFactory(),
    wrapper_class=structlog.BoundLogger,
)
log = structlog.get_logger().bind(job="J7")
line = log.info("move", outcome="complete")
print(json.loads(line)["job"])
```

The bound logger supplies job. The call contributes event and outcome. The first processor adds the level. JSONRenderer serializes the dictionary and the test logger returns the rendered value. Put structured processors before the renderer. Compare the fields with block C. Decide which information belongs in routine records and which needs restricted diagnostics.

## Transfer · One-copy move

Submit S3-W9 as a scratch module, tests and a transaction diagram.

1. Use an in-memory stock table as in A with A holding 2 and B holding 0. Implement `move(db, source, target, log, job)` on an idle connection using the transaction setup in B. Inputs are branch strings, a configured logger and a synthetic job string.
2. For distinct known branches and positive source stock transfer exactly one copy. Bind all data, verify affected rows and return True. Return False for a missing branch, identical names or empty source. Preserve both counts on rejection. Let unexpected database failures propagate.
3. Emit one INFO event "moved" after commit or one WARNING "rejected" after rejection, with job as context. Use a custom handler and formatter to collect JSON objects with exactly job, level and event. Exclude branch names.
4. Check success, unchanged total, empty source, missing target after debit, missing source, identical names, apostrophe handling, closed resources and exact events. Explain why a success event issued before commit could mislead.

**Rubric · 20 points.** Five each for bound SQL, atomic behavior, structured events and independent tests with cleanup. Reassess on a fresh database with different starting counts under [course policy](../../POLICIES.md).

References checked Dec 17, 2026. See [sqlite3](https://docs.python.org/3/library/sqlite3.html), [logging](https://docs.python.org/3/library/logging.html) and [structlog API](https://www.structlog.org/en/stable/api.html).
