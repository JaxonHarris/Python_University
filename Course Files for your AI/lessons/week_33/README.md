# Pack 33 · Measure the wait at the desk

Meridian Library wants to compare two readers that already agree on results. Bring list operations, sorting, callable injection and tests. Use Python or work on paper. All durations here are synthetic. Measure only local toy functions for optional experiments.

## Classes

Each lesson takes about 30 minutes. Predict results on paper, use the lesson timer and finish with your exit ticket. Allow 5–10 minutes per reading outside class. Python references checked Dec 17, 2026.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal, then change and run yourself.

| Lesson | Paper copy | Official reading |
|---|---|---|
| [L097 · Define the timed operation](class_097.html) | [Print](lesson_097_printable.html) | [perf_counter_ns](https://docs.python.org/3.12/library/time.html#time.perf_counter_ns) |
| [L098 · Read the slow end of a sample](class_098.html) | [Print](lesson_098_printable.html) | [ceil](https://docs.python.org/3.12/library/math.html#math.ceil) |
| [L099 · Compare the same workload](class_099.html) | [Print](lesson_099_printable.html) | [Arithmetic mean](https://docs.python.org/3.12/library/statistics.html#statistics.mean) |

## Measurement notebook

Record the unit, sample count, start and stop events, workload mix and failures alongside each summary. The p95 convention throughout this pack uses the nearest rank. Assessments reward correct arithmetic, precise boundaries, cases that expose misleading results and a recommendation tied to evidence.

## Work to submit

| Task | Conditions |
|---|---|
| [HW-036 · Time a reader call](hw_036.py) | 30 minutes, open-book |
| [Lab · Reader latency review](lab_week_33.py) | 60–90 minutes, open-book |
| [Quiz · 10 questions, timed and auto-checked](quiz_week_33.html) | Timed, closed-book, one try. Take it after the lab. |

Before the lab, find the 95th ordered observation in a sample of 100 and count how many lie beyond it. Review with the [12-card deck](flashcards_week_33.tsv). See [course policies](../../POLICIES.md).
