# Pack 27 · Generators, transformations and caching

Meridian Library receives delivery records at several branches. Bring loops, iterators, closures, exceptions, decorators and unittest. Use Python or trace on paper with fictional data. Do not collect real operational records.

## Classes

Each lesson takes about 30 minutes. Predict results on paper, use the lesson timer and finish with your exit ticket. Allow 5–10 minutes per reading outside class. Python references checked Dec 17, 2026.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal, then change and run yourself.

| Lesson | Paper copy | Official reading |
|---|---|---|
| [L079 · Send values through a generator](class_079.html) | [Print](lesson_079_printable.html) | [Generator methods](https://docs.python.org/3.12/reference/expressions.html#generator.send) |
| [L080 · Group consecutive deliveries](class_080.html) | [Print](lesson_080_printable.html) | [itertools.groupby](https://docs.python.org/3.12/library/itertools.html#itertools.groupby) |
| [L081 · Measure reuse and eviction](class_081.html) | [Print](lesson_081_printable.html) | [functools.lru_cache](https://docs.python.org/3.12/library/functools.html#functools.lru_cache) |

## Practice before the lab

First record the consumer’s question. For chronological runs keep the delivery order and sum each run before requesting the next. For branch totals across a day the original order may be immaterial. Compare the number of retained records in both designs.

For the cache trace, write one row per request. Count a hit only when the full key is present. Record the least recently used entry before inserting a new key into a full cache. Changing a revision can create a distinct key without forcing older entries out immediately.

Further reading checked Dec 17, 2026. See [yield expressions and delegation](https://docs.python.org/3.12/reference/expressions.html#yield-expressions), [iterator tools](https://docs.python.org/3.12/library/itertools.html), [partial](https://docs.python.org/3.12/library/functools.html#functools.partial) and [reduce](https://docs.python.org/3.12/library/functools.html#functools.reduce).

## Work to submit

| Task | Conditions |
|---|---|
| [HW-030 · Batch checkpoint generator](hw_030.py) | 30 minutes, open-book |
| [Lab · Meridian delivery runs](lab_week_27.py) | 60–90 minutes, open-book |
| [Quiz · 10 questions, timed and auto-checked](quiz_week_27.html) | Timed, closed-book, one try. Take it after the lab. |

Before the lab, compare an exhausted iterator with a reusable immutable result. Review with the [12-card deck](flashcards_week_27.tsv). See [course policies](../../POLICIES.md).
