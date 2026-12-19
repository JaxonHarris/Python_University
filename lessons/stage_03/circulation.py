"""Stage 3 portfolio. A fictional, sequential circulation service."""

from contextlib import closing
from io import StringIO
import json
import logging
import re
import sqlite3


def open_desk():
    """Create an isolated desk. The caller owns the returned connection."""
    options = {"isolation_level": None}
    if hasattr(sqlite3, "LEGACY_TRANSACTION_CONTROL"):
        options["autocommit"] = sqlite3.LEGACY_TRANSACTION_CONTROL
    db = sqlite3.connect(":memory:", **options)
    try:
        db.execute("PRAGMA foreign_keys = ON")
        db.execute(
            "CREATE TABLE books (book TEXT PRIMARY KEY, capacity INTEGER NOT NULL, "
            "available INTEGER NOT NULL CHECK(available BETWEEN 0 AND capacity))"
        )
        db.execute(
            "CREATE TABLE history (seq INTEGER PRIMARY KEY, "
            "book TEXT NOT NULL REFERENCES books(book), "
            "action TEXT NOT NULL CHECK(action IN ('lend','return')))"
        )
        db.executemany("INSERT INTO books VALUES (?,?,?)",
                       [("BK-01", 2, 1), ("BK-02", 1, 1)])
    except Exception:
        db.close()
        raise
    return db


def desk_logger(stream):
    """Make one private logger per demonstration or test."""
    log = logging.Logger("meridian.circulation", level=logging.INFO)
    log.propagate = False
    handler = logging.StreamHandler(stream)
    handler.setFormatter(EventFormatter())
    log.addHandler(handler)
    return log


def close_logger(log):
    """Release the handlers owned by this fixture."""
    for handler in list(log.handlers):
        log.removeHandler(handler)
        handler.close()


class EventFormatter(logging.Formatter):
    def format(self, record):
        # TODO Return one JSON string with only the three allowed fields.
        raise NotImplementedError


def decode_request(raw):
    """TODO Return (book, action) or raise a specific validation error."""
    # Distinguish malformed input from a decoded but invalid record.
    raise NotImplementedError


def apply_action(db, book, action):
    """TODO Return (status, body) for a validated, authorized operation."""
    # Keep the update and history insert atomic. Leave db open.
    raise NotImplementedError


def handle(db, role, raw, log):
    """TODO Implement the ordered contract in project.md."""
    # Check role first. Separate parsing, authorization and storage.
    # Log exactly one final outcome without exposing any request details.
    raise NotImplementedError


def demo():
    """Print status and state evidence for six sequential calls."""
    actions = [
        ("reader", "BK-01", "check"),
        ("clerk", "BK-01", "lend"),
        ("clerk", "BK-01", "lend"),
        ("reader", "BK-02", "return"),
        ("clerk", "BK-01", "return"),
        ("clerk", "BK-02", "return"),
    ]
    with closing(open_desk()) as db, StringIO() as events:
        log = desk_logger(events)
        try:
            for role, book, action in actions:
                raw = json.dumps({"book": book, "action": action})
                status, _ = handle(db, role, raw, log)
                print("status", status)
            print("books", db.execute(
                "SELECT book, available FROM books ORDER BY book").fetchall())
            print("history", db.execute(
                "SELECT book, action FROM history ORDER BY seq").fetchall())
            print(events.getvalue(), end="")
        finally:
            close_logger(log)


if __name__ == "__main__":
    demo()
