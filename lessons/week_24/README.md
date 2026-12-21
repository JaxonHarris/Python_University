# Pack 24 · Debugging and profiling a branch report

Meridian Library must explain unreliable queue decisions and a slow summary. Bring Pack 22 interpreter selection, Stage 3 exception chains, dictionaries and unittest. Use Python 3.12 with the supplied synthetic data. Trace debugger commands on paper. Never inspect a real process, user record or crash dump.

## Classes

Each session runs 8:30–9:00 p.m. CT for 30 minutes. Predict results on paper, use the lesson timer and save your exit ticket. Allow 5–10 minutes per reading outside class. Python references checked Dec 17, 2026.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal or save as a `.py` file.

| 2027 | Lesson | Paper copy | Official reading |
|---|---|---|---|
| Mon Mar 29 | [L070 · Find the first wrong update](class_070.html) | [Print](lesson_070_printable.html) | [Debugger commands](https://docs.python.org/3.12/library/pdb.html#debugger-commands) |
| Tue Mar 30 | [L071 · Read the failure path](class_071.html) | [Print](lesson_071_printable.html) | [traceback.extract_tb](https://docs.python.org/3.12/library/traceback.html#traceback.extract_tb) |
| Wed Mar 31 | [L072 · Measure work and allocation](class_072.html) | [Print](lesson_072_printable.html) | [Introduction to the profilers](https://docs.python.org/3.12/library/profile.html#introduction-to-the-profilers) |

## A field guide for the lab

Keep a short diagnostic record with the input, expected result, first unexpected observation, proposed cause, change and retest. A failing case should distinguish the old behavior from the intended behavior. Preserve a case that already worked too.

For a paper debugger session in a fictional file, read `python -m pdb report.py east` as starting the debugger with east supplied to the script. A conditional stop pauses only when its expression succeeds. A logpoint instead records selected values while execution continues. Watching a mutable object by name can mislead you if a second name refers to the same object. Sketch which references share data and capture small immutable observations before and after the update.

For a synthetic memory experiment, read [tracemalloc · Compute differences](https://docs.python.org/3.12/library/tracemalloc.html#compute-differences). Compare snapshots taken at the same point in repeated batches. A line with many live blocks identifies an allocation site. The reference keeping those objects alive can be elsewhere. For timing, compare the descriptions of [process_time](https://docs.python.org/3.12/library/time.html#time.process_time) and the [profile report](https://docs.python.org/3.12/library/profile.html#instant-user-s-manual). These references were checked Dec 17, 2026.

## Work to submit

| When | Task | Conditions |
|---|---|---|
| Thu Apr 1 by 11:59 p.m. CT | [HW-027 · First threshold crossing](hw_027.py) | 30 minutes, open-book |
| Sat Jun 5 | [Lab · Meridian summary diagnosis](lab_week_24.py) | Flexible 60–90 minutes, open-book |
| Sat Jun 5 after the lab | [Quiz · 10 questions, timed and auto-checked](quiz_week_24.html) ([paper copy](quiz_week_24.md)) | 30 minutes, timed, closed-book |

Sundays are clear. Before the lab, rehearse the distinction between a caller’s total time and its own work. Use the [12-card deck](flashcards_week_24.tsv) or [study desk](../../dashboard/index.html#review). See [course policies](../../POLICIES.md).
