# Pack 34 · Plan capacity for a busy branch

Meridian Library needs to absorb bursts without hiding delays. Use Python 3.12 lists, deques and loops or trace a small table by hand. All request traces are invented. Keep the simulation offline.

## Classes

Each session runs 8:30–9:00 p.m. CT for 30 minutes. Predict results on paper, use the lesson timer and save your exit ticket. Allow 5–10 minutes per reading outside class. Python references checked Dec 17, 2026.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal or save as a `.py` file.

| 2027 | Lesson | Paper copy | Official reading |
|---|---|---|---|
| Mon May 10 | [L100 · Compare demand with capacity](class_100.html) | [Print](lesson_100_printable.html) | [sum](https://docs.python.org/3.12/library/functions.html#sum) |
| Tue May 11 | [L101 · Trace a waiting line](class_101.html) | [Print](lesson_101_printable.html) | [deque objects](https://docs.python.org/3.12/library/collections.html#collections.deque) |
| Wed May 12 | [L102 · Choose an overflow policy](class_102.html) | [Print](lesson_102_printable.html) | [Counter objects](https://docs.python.org/3.12/library/collections.html#collections.Counter) |

## Simulation agreement

At each tick, serve older requests first, then admit arrivals in listed order until the waiting line is full. Reject the excess explicitly. A new arrival must wait at least one tick. Record completed, rejected and still waiting separately. Assessment rewards consistent ordering, correct accounting, edge tests and a recommendation that considers both loss and wait.

## Work to submit

| When | Task | Conditions |
|---|---|---|
| Thu May 13 by 11:59 p.m. CT | [HW-037 · Backlog trace](hw_037.py) | 30 minutes, open-book |
| Sat Aug 21 | [Lab · Meridian queue limits](lab_week_34.py) | Flexible 60–90 minutes, open-book |
| Sat Aug 21 after the lab | [Quiz · 10 questions, timed and auto-checked](quiz_week_34.html) ([paper copy](quiz_week_34.md)) | 30 minutes, timed, closed-book |

Sundays are clear. Before the lab, sketch a two-tick trace where the order of operations matters. Use the [12-card deck](flashcards_week_34.tsv) or [study desk](../../dashboard/index.html#review). See [course policies](../../POLICIES.md).
