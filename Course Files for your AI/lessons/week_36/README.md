# Pack 36 · Bound retries and test recovery

Meridian Library is considering a second attempt when a read-only branch lookup times out. Use only scripted outcomes and integer clock readings in Python or work on paper. Bring the visitor-facing indicator and queue accounting. No sleeping, live traffic or services are needed.

## Classes

Each lesson takes about 30 minutes. Predict results on paper, use the lesson timer and finish with your exit ticket. Allow 5–10 minutes per reading outside class. Python references checked Dec 17, 2026.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal, then change and run yourself.

| Lesson | Paper copy | Official reading |
|---|---|---|
| [L106 · Choose when to retry](class_106.html) | [Print](lesson_106_printable.html) | [Handling exceptions](https://docs.python.org/3.12/tutorial/errors.html#handling-exceptions) |
| [L107 · Share a deadline across attempts](class_107.html) | [Print](lesson_107_printable.html) | [monotonic_ns](https://docs.python.org/3.12/library/time.html#time.monotonic_ns) |
| [L108 · Probe after a pause](class_108.html) | [Print](lesson_108_printable.html) | [Enum members](https://docs.python.org/3.12/library/enum.html#enum.Enum) |

## Rules for this simulation

One visitor lookup can lead to several internal attempts. Track both counts. Assume a single worker and ordered inputs. Assessment rewards explicit stop rules, accurate time accounting, tests of each state transition and a clear statement of the model’s limits.

## Work to submit

| Task | Conditions |
|---|---|
| [HW-039 · A second read](hw_039.py) | 30 minutes, open-book |
| [Lab · Meridian recovery probe](lab_week_36.py) | 60–90 minutes, open-book |
| [Quiz · 10 questions, timed and auto-checked](quiz_week_36.html) | Timed, closed-book, one try. Take it after the lab. |

Before the lab, explain what a pause costs visitors and what it saves the reader. Review with the [12-card deck](flashcards_week_36.tsv). See [course policies](../../POLICIES.md).
