# Pack 7 · Search and growth

Meridian Library needs a lookup for an arrival log and a second lookup for a
sorted catalog. Learn how input order affects correctness and how to compare
the work each search does. Bring your skills with lists, loops, tuple returns
and integer division.

[Open the interactive search desk](search.html). Predict the next probe,
step both searches and compare their traces. The same examples can be traced
on paper. Count one probe per inspected list position.

## Classes

Each class runs 8:30–9:00 p.m. Central for 30 minutes. Save your exit ticket
before closing. Use a separate local file for code practice.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal or save as a `.py` file.

| January 2027 | Lesson | Paper copy | Official reading |
|---|---|---|---|
| Thu Jan 14 | [L019 · Linear search](class_019.html) | [Print](lesson_019_printable.html) | [More on Lists · list.index](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists) |
| Fri Jan 15 | [L020 · Binary search](class_020.html) | [Print](lesson_020_printable.html) | [Searching Sorted Lists](https://docs.python.org/3/library/bisect.html#searching-sorted-lists) |
| Tue Jan 19 | [L021 · Probe counts and Big O](class_021.html) | [Print](lesson_021_printable.html) | [Performance Notes](https://docs.python.org/3/library/bisect.html#performance-notes) |

Allow 5–10 minutes per reading outside class. References checked Dec 16,
2026. The standard library uses insertion positions in its bisect examples.
Focus on the ordering assumption and the cost of searching versus inserting.
Our practice functions return an index or -1. No imports are needed.

## Assignments

| When | Task | Conditions |
|---|---|---|
| Wed Jan 20 by 11:59 p.m. CT | [HW-010 · First and last scans](hw_010.py) | Open-book, 30 minutes |
| Sat Feb 6 | [Lab · Catalog lookup study](lab_week_07.py) | Open-book, flexible 60–90 minutes |
| Sat Feb 6 after the lab | [Quiz · 10 questions, timed and auto-checked](quiz_week_07.html) ([paper copy](quiz_week_07.md)) | Closed-book, timed, 30 minutes |

Jan 23 and 30 are reserved for earlier packs. Sundays and Jan 18 are clear.
Use the [12-card deck](flashcards_week_07.tsv) or [study desk](../../dashboard/index.html#review).
For retrieval practice, start with a singleton list and explain why a missed
lookup must eventually stop. See [course policies](../../POLICIES.md).
