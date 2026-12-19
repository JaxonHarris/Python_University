---
format: deep
prereq: Lesson 089 (request context with `ContextVar`), Lesson 088 (gateway contracts) and Lesson 087 (limit concurrent tasks).
recall-answer: `set` returns a **token** that records the previous binding. `reset(token)` in **`finally`** restores it even when the handler raises. Awaited **directly**, a handler runs in the caller's own context, so without the reset the caller would keep the handler's ID, here `R3`.
recall-check: ["token|previous|earlier|old", "finally|fail|error|rais|except|direct|caller|leak"]
---
**What you'll be able to do after this lesson**

- Tell a log, a metric and a trace apart, and read a trace's spans by trace ID, span ID and parent span ID.
- Compute a span's own time without double counting its children.
- Follow trace context across a handoff by injecting and extracting a header, and spot a lost one.
- Compare head and tail sampling, and explain why a separate failure count is still needed.
- Estimate the retained volume of traces, and keep a disabled debug call from doing expensive work.

**Recall · 2 minutes** In Lesson 089, what does `request_id.set(code)` return, and why reset it in `finally`? If a handler is awaited directly and never resets, what does the caller see afterwards?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: follow the slow request

A desk request at Meridian takes 90 milliseconds. Inside it, a catalog lookup takes 60 milliseconds. Someone adds the two and reports 150 milliseconds of work. That's double counting: the 60 milliseconds happened **during** the 90, not after it.

Branch staff say the status page feels slow. Today you'll draw a trace of one request, estimate what it costs to keep such traces, and choose evidence that helps diagnose a delay without collecting private content, such as request bodies or patron details.

## 1 · Connect operations

Three kinds of evidence answer different questions:

- A **log** records an **event**: "catalog lookup failed for R2".
- A **metric** **summarizes** measurements: the number of requests, or how many failed, per minute.
- A **trace** **connects** the operations of one flow, such as one request passing from desk to catalog.

A trace is made of **spans**. Each span describes one operation, with its timing and its own **span ID**. Related spans share a **trace ID**. A child span also records its **parent's span ID**, and that field is what shows direct ancestry: two spans with the same trace ID belong to the same flow, but only `child.parent == parent.span` says one is the direct child of the other. A request label alone, like the ID from Lesson 089, need not encode any of those relationships.

Here is one request as three invented span records. Each span's **own** time is its total minus its direct children's totals:

```runbox
# Three spans from one desk request: who is whose parent, and where time went
spans = [
    {"name": "desk", "trace": "T7", "span": "S1", "parent": None, "ms": 90},
    {"name": "catalog", "trace": "T7", "span": "S2", "parent": "S1", "ms": 60},
    {"name": "index", "trace": "T7", "span": "S3", "parent": "S2", "ms": 25},
]
by_id = {s["span"]: s for s in spans}

for s in spans:
    children = [c["ms"] for c in spans if c["parent"] == s["span"]]
    own = s["ms"] - sum(children)
    parent = by_id[s["parent"]]["name"] if s["parent"] else "-"
    print(f'{s["name"]:8} parent={parent:8} total={s["ms"]} own={own}')

print("sum of totals:", sum(s["ms"] for s in spans))
desk, catalog, index = spans
print("index is a direct child of desk?", index["parent"] == desk["span"])
```

```output
desk     parent=-        total=90 own=30
catalog  parent=desk     total=60 own=35
index    parent=catalog  total=25 own=25
sum of totals: 175
index is a direct child of desk? False
```

Adding the totals gives 175 milliseconds for a request that took 90. `index` shares trace `T7` with `desk`, yet it is not desk's direct child: its parent is `S2`, the catalog span.

In **OpenTelemetry**, the common open standard for this, a **tracer provider** supplies **tracers**, and a tracer creates spans. A **sampler** helps decide which traces to record or export. **Span processors** can batch finished spans and pass them to an **exporter**, which sends them to a collector. In this lesson every trace is a small invented record: no collector or external account is needed.

**Predict.**

```quiz
Two spans share a trace ID. Which field shows that one is the direct child of the other?
- The trace ID, since it is shared
- The start times, since the child starts later
* The child's parent span ID, which must equal the parent's span ID
```

```quiz
A 90 ms desk span has one child, a 60 ms catalog span. How much time did the desk span spend outside its child?
* 30 ms
- 90 ms
- 150 ms
```

## 2 · Calculate the cost

The service records one root span per request and a variable number of children. A teaching policy retains two named traces in full. Separately, a debug log would format an expensive detail. Predict how many spans are kept and whether the formatting happens.

```python
import logging
spans = {"T1": 3, "T2": 1, "T3": 4, "T4": 2}
chosen = {"T1", "T4"}
kept = sum(n for trace, n in spans.items() if trace in chosen)
print(len(chosen), kept, sum(spans.values()))
log = logging.Logger("desk", level=logging.INFO)
work = []
def detail():
    work.append("formatted")
    return "summary"
if log.isEnabledFor(logging.DEBUG):
    log.debug("detail %s", detail())
print(len(work))
```

The first line prints `2 5 10`: two traces chosen, and they hold 3 + 2 = **five** of the ten spans. Keeping half the traces kept exactly half the spans here only by coincidence; in another workload the busy traces might be the ones kept, or skipped. Budget in **spans**, not traces.

The second line prints `0`. The logger's level is `INFO`, so `isEnabledFor(logging.DEBUG)` is `False`, and the guard skips the whole `log.debug(...)` line, including the call to `detail()`.

Why the guard? Python evaluates **every argument before calling** a function. `log.debug` can decide to discard the record, but only after it has been called, and by then its arguments already exist. `logging` does help a little: with `"detail %s"` and a separate argument, the `%` formatting happens only if the record is emitted. An f-string is formatted before the call, every time:

```runbox
# What a disabled debug call still costs, with and without a guard
import logging

log = logging.Logger("desk", level=logging.INFO)
calls = []

class Detail:
    def __str__(self):
        calls.append("str")
        return "summary"

def detail():
    calls.append("built")
    return Detail()

log.debug("detail %s", detail())               # argument built, never formatted
print(calls)
calls.clear()
log.debug(f"detail {detail()}")                # built and formatted up front
print(calls)
calls.clear()
if log.isEnabledFor(logging.DEBUG):            # guard: nothing runs
    log.debug("detail %s", detail())
print(calls)
```

```output
['built']
['built', 'str']
[]
```

With `%s`, `detail()` still ran, but `str()` never did. With the f-string, both ran for a message nobody will see. With the guard, neither ran. Use the guard when building the argument is itself expensive, and prefer `%s`-style arguments over f-strings in logging calls in general.

**Predict.**

```quiz
Debug logging is disabled. `log.debug("detail %s", detail())` runs without a guard. Does `detail()` run?
- No: the logger sees the level and skips the arguments
* Yes: arguments are evaluated before `log.debug` is even called
- Only if `detail()` returns a string
```

```quiz
In the same disabled logger, which call converts a `Detail` object to text?
- `log.debug("detail %s", detail())`
- Neither: a disabled logger never formats anything
* `log.debug(f"detail {detail()}")`
```

## 3 · Preserve the connection

When one service calls another, a **propagator** can **inject** the active trace context into the outgoing headers. The receiving side **extracts** it and starts its span with that context as the parent. If the header is lost, the receiver has nothing to extract and starts a **new, separate trace**. The same happens to a background worker that starts with no incoming context. So inspect trace IDs and parent IDs on both sides of every handoff.

Here a simplified header, in the spirit of the W3C `traceparent` header, carries the trace ID and the sender's span ID:

```runbox
# Inject trace context into headers at the desk, extract it at the catalog
import itertools

ids = itertools.count(1)

def start_span(name, parent=None):
    trace = parent["trace"] if parent else f"T{next(ids)}"
    return {"name": name, "trace": trace, "span": f"S{next(ids)}",
            "parent": parent["span"] if parent else None}

def inject(span, headers):
    headers["traceparent"] = f'{span["trace"]}-{span["span"]}'

def extract(headers):
    if "traceparent" not in headers:
        return None
    trace, span = headers["traceparent"].split("-")
    return {"trace": trace, "span": span}

desk = start_span("desk")
for keep_header in (True, False):
    headers = {"accept": "text/plain"}
    if keep_header:
        inject(desk, headers)
    lookup = start_span("catalog lookup", parent=extract(headers))
    print(desk["trace"], desk["span"], "->", lookup["trace"], lookup["parent"])
```

```output
T1 S2 -> T1 S2
T1 S2 -> T4 None
```

With the header, the catalog span joined trace `T1` with parent `S2`, the desk span. Without it, the lookup started trace `T4` with no parent: both spans still exist, but nothing connects them, and the desk trace shows a **missing child**. That's the expected result when the header is lost.

Never treat a trace header as proof of **authorization**. Any caller can send one; it says which flow a request belongs to, not who may do what.

**Predict.**

```quiz
The catalog receives a request whose trace header was dropped on the way. What does its lookup span look like?
- It joins the desk's trace, because both are part of the same request
* It starts a new trace with no parent, so the desk trace shows a missing child
- No span is recorded at all
```

## 4 · Worked example: a sampling budget

**Head sampling** decides early, when the trace starts, before its outcome is known. **Tail sampling** decides after the trace completes, so it can consider latency or failure, but it must **buffer** every trace until then, which costs memory and processing. Here 1,000 invented requests have three spans each, every kept span occupies 600 bytes before indexing, and five requests fail. Predict all three lines, then press **Show example output**.

```runbox
# Worked example: a retention budget, head sampling and the failures it misses
SPAN_BYTES = 600
failed = {7, 23, 41, 560, 868}
requests = [{"n": n, "spans": 3, "failed": n in failed} for n in range(1, 1001)]

def report(label, kept):
    spans = sum(r["spans"] for r in kept)
    caught = sum(r["failed"] for r in kept)
    print(f"{label}: {len(kept)} traces, {spans} spans, {spans * SPAN_BYTES:,} bytes, "
          f"{caught} of {len(failed)} failures")

head = [r for r in requests if r["n"] % 10 == 0]        # decided at the start
report("head 1 in 10", head)

tail = [r for r in requests if r["n"] % 10 == 0 or r["failed"]]   # decided at the end
report("tail + errors", tail)

failure_count = sum(r["failed"] for r in requests)      # a metric counts them all
print("failure counter:", failure_count)
```

```output
head 1 in 10: 100 traces, 300 spans, 180,000 bytes, 1 of 5 failures
tail + errors: 104 traces, 312 spans, 187,200 bytes, 5 of 5 failures
failure counter: 5
```

Head sampling kept exactly 100 traces: 300 spans and 180,000 bytes of raw retained volume. It kept **one** failure, request 560, because the decision was made before anyone knew which requests would fail. One in ten traces kept does **not** mean one in ten failures kept: here it was one in five, and with rare errors it could easily be none.

The tail rule kept every failure for only 7,200 more bytes, but to do that it had to hold **all 1,000** traces until each finished. And the plain **counter** saw all five failures without storing a single span: plan a separate way, such as a metric, to count every failure, whatever the sampler keeps.

The 180,000 bytes also leave costs out. Indexing and storage overhead come on top; exporting spans uses CPU and network; tail sampling needs the buffer; and, on the **request path**, creating spans and writing logs add latency to every request, kept or not.

Now change the head rule to `r["n"] % 20 == 0`, and predict the first line before you run it.

**Predict.**

```quiz
What does tail sampling need that head sampling does not?
- A trace ID on every span
* A buffer that holds each trace until it completes, so the outcome can be judged
- A collector that counts every failure
```

## 5 · Service visibility on one card

A **blocking** log destination, such as a slow disk or network sink, can slow the request path, because the request waits while each record is written. A queue, such as Python's `QueueHandler` with a `QueueListener`, moves delivery work to another thread. It still needs a **capacity**, a **policy** for a full queue (drop or block, decided on purpose) and **shutdown handling** so queued records are flushed. Count dropped records, so that a gap in the logs is itself visible. Log low-volume operational events, such as "catalog unavailable", and exclude sensitive fields such as request bodies and card numbers.

**Predict.**

```quiz
One in ten traces is kept by a decision at the start. Must one in ten failures be retained?
- Yes: sampling is uniform, so every outcome is kept at the same rate
- Yes, as long as there are more than ten failures
* No: the decision is made before the outcome is known, so rare failures can be missed
```

| Idea | What to remember |
|---|---|
| log, metric, trace | an event, a summary, a connected flow |
| trace ID | which flow a span belongs to |
| parent span ID | which span is its direct parent |
| own time | total minus direct children's totals |
| inject / extract | carry trace context through headers across a handoff |
| head / tail sampling | decide at the start / decide after the outcome, with buffering |
| `isEnabledFor` guard | skip building an expensive argument for a disabled level |
| `QueueHandler` | moves delivery off the request path; needs capacity, a full-queue policy and shutdown |

The rule for the day: **Connect spans by trace and parent IDs, budget retention in spans and bytes, count every failure separately from sampling, and never build expensive log arguments for a disabled level.**

**Independent practice** Estimate the volume for your own small policy: 2,000 requests, four spans each, one in twenty traces kept, 500 bytes per span. Then write a check that takes a list of span records and reports any span whose parent ID names no span in the same trace. Finally, propose one low-volume operational event, one sensitive field to exclude, and the number you would watch to reveal dropped log records.

## 6 · Exit ticket

In two or three sentences: **A branch reports missing child spans and rising response time. Give one context check, one measurement of logging overhead, and a sampling decision you could defend to a manager.** Save your answer to `submissions/lesson_090_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Logger.isEnabledFor](https://docs.python.org/3.12/library/logging.html#logging.Logger.isEnabledFor) in the `logging` documentation. Then read the section [Optimization](https://docs.python.org/3.12/howto/logging.html#optimization) in the Logging HOWTO, which shows the same guard for expensive arguments. Pairs with Section 2.

**Coming up:** HW-033, response envelope checks, is due **{date:homework-HW-033}, 11:59 p.m. CT**. The Pack 30 lab, Meridian request context, and the Pack 30 quiz are on **{date:lab-Week-30}**. Pack 31 starts on {date:class-L091} with [Lesson 091: separate decisions from delivery](../week_31/class_091.html).

Python 3.12 · Logger.isEnabledFor | https://docs.python.org/3.12/library/logging.html#logging.Logger.isEnabledFor
