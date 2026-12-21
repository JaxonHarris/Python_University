# Pack 20 · Services and logging

Meridian Library needs an offline catalog service simulation. Bring dictionaries, exceptions, JSON and unittest. Use Python with the standard library. Work with synthetic requests in memory.

## Classes

Each lesson takes about 30 minutes. Predict results on paper, use the lesson timer and finish with your exit ticket. Allow 5–10 minutes per reading outside class. Python references checked Dec 17, 2026.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal, then change and run yourself.

| Lesson | Paper copy | Official reading |
|---|---|---|
| [L058 · HTTP methods and resources](class_058.html) | [Print](lesson_058_printable.html) | [HTTPStatus](https://docs.python.org/3/library/http.html#http.HTTPStatus) |
| [L059 · JSON contracts and state](class_059.html) | [Print](lesson_059_printable.html) | [json.loads](https://docs.python.org/3/library/json.html#json.loads) |
| [L060 · Log records and handlers](class_060.html) | [Print](lesson_060_printable.html) | [Logger propagation](https://docs.python.org/3/library/logging.html#logging.Logger.propagate) |

Check [HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.6) for the Allow field and [assertLogs](https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertLogs) for event testing. No live service is needed.

## Work to submit

| Task | Conditions |
|---|---|
| [HW-023 · Read-only catalog](hw_023.py) | 30 minutes, open-book |
| [Lab · Meridian stock updates](lab_week_20.py) | 60–90 minutes, open-book |
| [Quiz · 10 questions, timed and auto-checked](quiz_week_20.html) | Timed, closed-book, one try. Take it after the lab. |

Before the lab, trace one invalid update and one valid zero count. Review with the [12-card deck](flashcards_week_20.tsv). See [course policies](../../POLICIES.md).
