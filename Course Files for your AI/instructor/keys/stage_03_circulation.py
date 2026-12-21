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
        return json.dumps({"event": record.getMessage(), "status": record.status,
                           "level": record.levelname}, sort_keys=True)


class InvalidRecord(ValueError):
    """The document is JSON but violates the request schema."""


def unique_object(pairs):
    data = {}
    for key, value in pairs:
        if key in data:
            raise ValueError("duplicate")
        data[key] = value
    return data


def reject_constant(token):
    raise ValueError("constant")


def decode_request(raw):
    if not isinstance(raw, str) or len(raw) > 160:
        raise ValueError("envelope")
    data = json.loads(raw, object_pairs_hook=unique_object,
                      parse_constant=reject_constant)
    if not isinstance(data, dict) or set(data) != {"book", "action"}:
        raise InvalidRecord()
    book, action = data["book"], data["action"]
    if not isinstance(book, str) or not re.fullmatch(r"BK-[0-9]{2}", book):
        raise InvalidRecord()
    if not isinstance(action, str) or action not in ("check", "lend", "return"):
        raise InvalidRecord()
    return book, action


def apply_action(db, book, action):
    with db:
        db.execute("BEGIN")
        row = db.execute("SELECT available, capacity FROM books WHERE book=?",
                         (book,)).fetchone()
        if row is None:
            return 404, {"error": "missing"}
        available, capacity = row
        if action != "check":
            available += -1 if action == "lend" else 1
            if not 0 <= available <= capacity:
                return 409, {"error": "conflict"}
            db.execute("UPDATE books SET available=? WHERE book=?", (available, book))
            db.execute("INSERT INTO history(book, action) VALUES (?,?)", (book, action))
    return 200, {"book": book, "available": available}


def dispatch(db, role, raw):
    if role not in ("reader", "clerk"):
        return 403, {"error": "forbidden"}
    try:
        book, action = decode_request(raw)
    except InvalidRecord:
        return 422, {"error": "invalid"}
    except ValueError:
        return 400, {"error": "malformed"}
    if role == "reader" and action != "check":
        return 403, {"error": "forbidden"}
    try:
        return apply_action(db, book, action)
    except sqlite3.Error:
        return 500, {"error": "storage"}


def handle(db, role, raw, log):
    status, body = dispatch(db, role, raw)
    level = logging.INFO if status == 200 else logging.WARNING
    if status == 500:
        level = logging.ERROR
    log.log(level, "circulation", extra={"status": status})
    return status, body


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
