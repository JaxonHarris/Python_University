# Pack 37 · Replay a reservation safely

Meridian Library is moving from read-only lookups to synthetic reservation commands. Bring SQLite, exceptions, transaction boundaries and the retry rules. Use one Python worker and an in-memory database or trace the tables on paper. No real reservations, names or persistent files.

## Classes

Each lesson takes about 30 minutes. Predict results on paper, use the lesson timer and finish with your exit ticket. Allow 5–10 minutes per reading outside class. Python references checked Dec 17, 2026.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal, then change and run yourself.

| Lesson | Paper copy | Official reading |
|---|---|---|
| [L109 · Identify a repeated command](class_109.html) | [Print](lesson_109_printable.html) | [Dictionary membership](https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict) |
| [L110 · Commit related writes together](class_110.html) | [Print](lesson_110_printable.html) | [SQLite transaction control](https://docs.python.org/3.12/library/sqlite3.html#transaction-control) |
| [L111 · Recover after a lost reply](class_111.html) | [Print](lesson_111_printable.html) | [SQLite parameter binding](https://docs.python.org/3.12/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries) |

## Model limits

A single worker processes commands in order. Keep one connection open throughout a replay. Assume every operation key is unique to one intended action and reused on retry. Assessment covers stable results, conflict rejection, rollback tests and clear reasoning about what survives a failure.

## Work to submit

| Task | Conditions |
|---|---|
| [HW-040 · Replay a ticket request](hw_040.py) | 30 minutes, open-book |
| [Lab · Meridian reservation ledger](lab_week_37.py) | 60–90 minutes, open-book |
| [Quiz · 10 questions, timed and auto-checked](quiz_week_37.html) | Timed, closed-book, one try. Take it after the lab. |

Before the lab, draw the boundary between committing a change and delivering its reply. Review with the [12-card deck](flashcards_week_37.tsv). See [course policies](../../POLICIES.md).
