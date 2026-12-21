# Pack 25 · Slotted records and public modules

Meridian Library needs consistent shelf labels and a small Python interface for each branch. Bring formatting, inheritance, closures, dictionaries and unittest. Use Python 3.12 or trace the examples on paper. All records are fictional. The module exercise stays in memory.

## Classes

Each session runs 8:30–9:00 p.m. CT for 30 minutes. Predict results on paper, use the lesson timer and save your exit ticket. Allow 5–10 minutes per reading outside class. Python references checked Dec 17, 2026.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal or save as a `.py` file.

| 2027 | Lesson | Paper copy | Official reading |
|---|---|---|---|
| Fri Apr 2 | [L073 · One record for print and scan](class_073.html) | [Print](lesson_073_printable.html) | [Object slots](https://docs.python.org/3.12/reference/datamodel.html#object.__slots__) |
| Mon Apr 5 | [L074 · Follow a name through its scopes](class_074.html) | [Print](lesson_074_printable.html) | [Resolution of names](https://docs.python.org/3.12/reference/executionmodel.html#resolution-of-names) |
| Tue Apr 6 | [L075 · Design a lazy module interface](class_075.html) | [Print](lesson_075_printable.html) | [Customizing module attribute access](https://docs.python.org/3.12/reference/datamodel.html#customizing-module-attribute-access) |

## Plan the interface

Start with what a caller needs. Write one example of each conversion, mark which fields must be stored and decide which names should be discoverable. Compare the public promise with what a curious caller could reach through ordinary attribute access. Keep confidential data out of the module entirely.

The lab uses [ModuleType](https://docs.python.org/3.12/library/types.html#types.ModuleType) to simulate modules without writing packages. Use [the formatting and binary conversion hooks](https://docs.python.org/3.12/reference/datamodel.html#object.__bytes__) and [importing names from packages](https://docs.python.org/3.12/tutorial/modules.html#importing-from-a-package) as additional references. Checked Dec 17, 2026.

In the reference on packages, look for the example of wildcard imports. For real clients, use explicit names to avoid collisions. Exposing fewer public names can make changes easier to review, but callers can still access other attributes.

## Work to submit

| When | Task | Conditions |
|---|---|---|
| Wed Apr 7 by 11:59 p.m. CT | [HW-028 · Shelf label protocol](hw_028.py) | 30 minutes, open-book |
| Sat Jun 12 | [Lab · Meridian branch modules](lab_week_25.py) | Flexible 60–90 minutes, open-book |
| Sat Jun 12 after the lab | [Quiz · 10 questions, timed and auto-checked](quiz_week_25.html) ([paper copy](quiz_week_25.md)) | 30 minutes, timed, closed-book |

Sundays are clear. Before the lab, trace what happens on the first and second attribute reads. Use the [12-card deck](flashcards_week_25.tsv) or [study desk](../../dashboard/index.html#review). See [course policies](../../POLICIES.md).
