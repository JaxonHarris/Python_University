# Pack 37 · Replay a reservation safely

Meridian Library is moving from read-only lookups to synthetic reservation commands. Bring SQLite, exceptions, transaction boundaries and the retry rules. Use one Python 3.12 worker and an in-memory database or trace the tables on paper. No real reservations, names or persistent files.

## Classes

Each session runs 8:30–9:00 p.m. CT for 30 minutes. Predict results on paper, use the lesson timer and save your exit ticket. Allow 5–10 minutes per reading outside class. Python references checked Dec 17, 2026.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal or save as a `.py` file.

| 2027 | Lesson | Paper copy | Official reading |
|---|---|---|---|
| Fri May 21 | [L109 · Identify a repeated command](class_109.html) | [Print](lesson_109_printable.html) | [Dictionary membership](https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict) |
| Mon May 24 | [L110 · Commit related writes together](class_110.html) | [Print](lesson_110_printable.html) | [SQLite transaction control](https://docs.python.org/3.12/library/sqlite3.html#transaction-control) |
| Tue May 25 | [L111 · Recover after a lost reply](class_111.html) | [Print](lesson_111_printable.html) | [SQLite parameter binding](https://docs.python.org/3.12/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries) |

## Model limits

A single worker processes commands in order. Keep one connection open throughout a replay. Assume every operation key is unique to one intended action and reused on retry. Assessment covers stable results, conflict rejection, rollback tests and clear reasoning about what survives a failure.

## Work to submit

| When | Task | Conditions |
|---|---|---|
| Wed May 26 by 11:59 p.m. CT | [HW-040 · Replay a ticket request](hw_040.py) | 30 minutes, open-book |
| Sat Sep 11 | [Lab · Meridian reservation ledger](lab_week_37.py) | Flexible 60–90 minutes, open-book |
| Sat Sep 11 after the lab | [Quiz · 10 questions, timed and auto-checked](quiz_week_37.html) ([paper copy](quiz_week_37.md)) | 30 minutes, timed, closed-book |

Sundays are clear. Before Saturday, draw the boundary between committing a change and delivering its reply. Use the [12-card deck](flashcards_week_37.tsv) or [study desk](../../dashboard/index.html#review). See [course policies](../../POLICIES.md).
