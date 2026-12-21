# Pack 27 · Generators, transformations and caching

Meridian Library receives delivery records at several branches. Bring loops, iterators, closures, exceptions, decorators and unittest. Use Python 3.12 or trace on paper with fictional data. Do not collect real operational records.

## Classes

Each session runs 8:30–9:00 p.m. CT for 30 minutes. Predict results on paper, use the lesson timer and save your exit ticket. Allow 5–10 minutes per reading outside class. Python references checked Dec 17, 2026.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal or save as a `.py` file.

| 2027 | Lesson | Paper copy | Official reading |
|---|---|---|---|
| Mon Apr 12 | [L079 · Send values through a generator](class_079.html) | [Print](lesson_079_printable.html) | [Generator methods](https://docs.python.org/3.12/reference/expressions.html#generator.send) |
| Tue Apr 13 | [L080 · Group consecutive deliveries](class_080.html) | [Print](lesson_080_printable.html) | [itertools.groupby](https://docs.python.org/3.12/library/itertools.html#itertools.groupby) |
| Wed Apr 14 | [L081 · Measure reuse and eviction](class_081.html) | [Print](lesson_081_printable.html) | [functools.lru_cache](https://docs.python.org/3.12/library/functools.html#functools.lru_cache) |

## Practice before the lab

First record the consumer’s question. For chronological runs keep the delivery order and sum each run before requesting the next. For branch totals across a day the original order may be immaterial. Compare the number of retained records in both designs.

For the cache trace, write one row per request. Count a hit only when the full key is present. Record the least recently used entry before inserting a new key into a full cache. Changing a revision can create a distinct key without forcing older entries out immediately.

Further reading checked Dec 17, 2026. See [yield expressions and delegation](https://docs.python.org/3.12/reference/expressions.html#yield-expressions), [iterator tools](https://docs.python.org/3.12/library/itertools.html), [partial](https://docs.python.org/3.12/library/functools.html#functools.partial) and [reduce](https://docs.python.org/3.12/library/functools.html#functools.reduce).

June 18 and 19 are clear for Juneteenth. The next available Saturday after Pack 26 is June 26.

## Work to submit

| When | Task | Conditions |
|---|---|---|
| Thu Apr 15 by 11:59 p.m. CT | [HW-030 · Batch checkpoint generator](hw_030.py) | 30 minutes, open-book |
| Sat Jul 3 | [Lab · Meridian delivery runs](lab_week_27.py) | Flexible 60–90 minutes, open-book |
| Sat Jul 3 after the lab | [Quiz · 10 questions, timed and auto-checked](quiz_week_27.html) ([paper copy](quiz_week_27.md)) | 30 minutes, timed, closed-book |

Sundays are clear. Before the lab, compare an exhausted iterator with a reusable immutable result. Use the [12-card deck](flashcards_week_27.tsv) or [study desk](../../dashboard/index.html#review). See [course policies](../../POLICIES.md).
