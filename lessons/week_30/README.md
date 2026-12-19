# Pack 30 · Web gateways and service tracing

Meridian Library needs a status endpoint with trustworthy diagnostics. Bring callable objects, HTTP, async tasks and structured logging. Run the standard library examples in a standalone Python 3.12 script or trace them on paper. All requests and traces are synthetic. No server, external collector, network connection or package installation is required.

## Classes

Each session runs 8:30–9:00 p.m. CT for 30 minutes. Predict results on paper, use the lesson timer and save your exit ticket. Allow 5–10 minutes per reading outside class. Python references checked Dec 17, 2026.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal or save as a `.py` file.

| 2027 | Lesson | Paper copy | Official reading |
|---|---|---|---|
| Thu Apr 22 | [L088 · Trace two gateway contracts](class_088.html) | [Print](lesson_088_printable.html) | [WSGI reference utilities](https://docs.python.org/3.12/library/wsgiref.html) |
| Fri Apr 23 | [L089 · Keep request context separate](class_089.html) | [Print](lesson_089_printable.html) | [ContextVar.reset](https://docs.python.org/3.12/library/contextvars.html#contextvars.ContextVar.reset) |
| Mon Apr 26 | [L090 · Budget for service visibility](class_090.html) | [Print](lesson_090_printable.html) | [Logger.isEnabledFor](https://docs.python.org/3.12/library/logging.html#logging.Logger.isEnabledFor) |

## Two paper exercises

Draw a FastAPI endpoint for a fictional branch lookup. Describe a request body using a Pydantic BaseModel with a branch field. Use a dependency declared through Depends to provide a catalog reader. Trace an invalid request, an unauthorized caller and a successful lookup. Decide which layer owns each rejection. Do not start a server.

Then draw the trace between desk and catalog. Put a span around the desk operation. Inject trace context into a synthetic header mapping before the handoff. Extract that context at the catalog and use it as the parent for its lookup span. Record trace and parent IDs, outcome and elapsed time. Omit request bodies. Show the expected result if the header is lost.

## Reference shelf

Checked Dec 17, 2026. The examples above are offline teaching models. These sections explain the complete interfaces.

- L088 · [WSGI application contract](https://peps.python.org/pep-3333/), [ASGI HTTP response events](https://asgi.readthedocs.io/en/latest/specs/www.html), [Gunicorn workers](https://gunicorn.org/design/) and [Uvicorn](https://uvicorn.dev/).
- L089 · [FastAPI request bodies](https://fastapi.tiangolo.com/tutorial/body/), [dependency injection](https://fastapi.tiangolo.com/tutorial/dependencies/) and [asyncio.to_thread](https://docs.python.org/3.12/library/asyncio-task.html#asyncio.to_thread).
- L090 · OpenTelemetry [manual instrumentation](https://opentelemetry.io/docs/languages/python/instrumentation/), [context propagation](https://opentelemetry.io/docs/languages/python/propagation/) and [sampling](https://opentelemetry.io/docs/concepts/sampling/). Compare Python’s [QueueHandler](https://docs.python.org/3.12/library/logging.handlers.html#queuehandler).

## Work to submit

| When | Task | Conditions |
|---|---|---|
| Tue Apr 27 by 11:59 p.m. CT | [HW-033 · Response envelope checks](hw_033.py) | 30 minutes, open-book |
| Sat Jul 24 | [Lab · Meridian request context](lab_week_30.py) | Flexible 60–90 minutes, open-book |
| Sat Jul 24 after the lab | [Quiz · 10 questions, timed and auto-checked](quiz_week_30.html) ([paper copy](quiz_week_30.md)) | 30 minutes, timed, closed-book |

Sundays are clear. Before the lab, trace the first response event and the lifetime of its request ID. Use the [12-card deck](flashcards_week_30.tsv) or [study desk](../../dashboard/index.html#review). See [course policies](../../POLICIES.md).
