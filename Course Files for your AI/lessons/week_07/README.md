# Pack 7 · Search and growth

Meridian Library needs a lookup for an arrival log and a second lookup for a
sorted catalog. Learn how input order affects correctness and how to compare
the work each search does. Bring your skills with lists, loops, tuple returns
and integer division.

[Open the interactive search desk](search.html). Predict the next probe,
step both searches and compare their traces. The same examples can be traced
on paper. Count one probe per inspected list position.

## Classes

Each lesson takes about 30 minutes. Use the timer and finish with your exit
ticket.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal, then change and run yourself.

| Lesson | Paper copy | Official reading |
|---|---|---|
| [L019 · Linear search](class_019.html) | [Print](lesson_019_printable.html) | [More on Lists · list.index](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists) |
| [L020 · Binary search](class_020.html) | [Print](lesson_020_printable.html) | [Searching Sorted Lists](https://docs.python.org/3/library/bisect.html#searching-sorted-lists) |
| [L021 · Probe counts and Big O](class_021.html) | [Print](lesson_021_printable.html) | [Performance Notes](https://docs.python.org/3/library/bisect.html#performance-notes) |

Allow 5–10 minutes per reading outside class. References checked Dec 16,
2026. The standard library uses insertion positions in its bisect examples.
Focus on the ordering assumption and the cost of searching versus inserting.
Our practice functions return an index or -1. No imports are needed.

## Assignments

| Task | Conditions |
|---|---|
| [HW-010 · First and last scans](hw_010.py) | 30 minutes, open-book |
| [Lab · Catalog lookup study](lab_week_07.py) | 60–90 minutes, open-book |
| [Quiz · 10 questions, timed and auto-checked](quiz_week_07.html) | Timed, closed-book, one try. Take it after the lab. |

Review with the [12-card deck](flashcards_week_07.tsv).
For retrieval practice, start with a singleton list and explain why a missed
lookup must eventually stop. See [course policies](../../POLICIES.md).
