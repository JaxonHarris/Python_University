# Stage 4 portfolio · Meridian archive pipeline

**Decision for the director.** Should the library use three workers for the next archive rehearsal? A fast report is useful only if it accounts for every item. Prove that a rejected item, a failed operation and a missing reply lead to three different decisions.

Complete this individual, open-book project after [Pack 30](../week_30/README.md), including its lab and quiz, and the [ten workshops](README.md). Allow six study periods of 45–60 minutes. Use only the standard library. The distributed system is simulated with separate processes on one computer. Work offline with the supplied synthetic data only.

**What runs where.** The Python inside the dashboard cannot start processes. There you can write everything and test parts 2 and 3 (`process`, `reconcile` and `summary`). Your AI runs part 4, the full test file and the benchmark when it grades your submission. If you have Python 3.12 or later on your computer, you can also run them yourself: submit once, then find your files in `Course Files for your AI/submissions/project_stage_4`.

## 1 · Read the contract and predict outcomes

`pipeline.py` and `test_pipeline.py` are open as tabs. Preserve the supplied records, archive simulator, benchmark and five contract tests. The starter has five unfinished functions. Work in a standalone file so spawned Python interpreters can import the worker. Keep imports free of process creation, benchmarking and output.

Draw a diagram showing the parent’s manifest, each worker’s assigned slice and the return queue. On paper, predict one terminal reply for each sample item before coding.

| Code | Branch | Pages | Mode |
|---|---|---:|---|
| J03 | W | 12 | ok |
| J01 | E | 5 | once |
| J04 | W | 0 | ok |
| J02 | E | 8 | down |
| J05 | E | 7 | ok |

The input is a finite tuple of Job objects. Each code must be a unique nonempty string. Branch must be E or W and mode must be ok, once or down. A bad manifest raises BatchError before starting workers. A page count outside its contract is a record-level rejection. The type annotations help readers. Your code must validate values.

## 2 · Process one item

Implement `process(job)`. Assume the manifest has already passed validation. Return exactly one Reply containing code, status, credited pages and number of archive calls.

- Require an integer from 1 through 500 inclusive. Reject booleans and other types. Invalid pages give status `invalid`, zero credited pages and zero calls, even when the mode is down.
- For valid data, call `archive(job, attempt)` with attempt 1. Only Busy permits one retry, using attempt 2. Do not sleep in this deterministic simulation. Preserve the item code.
- Mode ok succeeds immediately. Mode once raises Busy the first time. Mode down raises Busy on both attempts. Credit the returned page count only on success, with status `stored`. Two Busy outcomes give status `failed` with zero credited pages.
- An unexpected exception must escape process. Never recast a programming error as a bad page count. The simulator has no external side effect. Explain in your decision record what would change if a remote archive could commit an item before losing its acknowledgment.

## 3 · Reconcile before reporting

Implement `reconcile(jobs, replies)` independently of process and archive. Validate the manifest. Accept replies in any order. Each must be a Reply with a string code and status and genuine integer page and attempt fields. Check the outcome against the source item and the deterministic rules. Reject a wrong count, impossible status, missing code, duplicate or unexpected code with BatchError. Equal input and output lengths alone cannot establish completeness.

Return an immutable tuple ordered by ascending code. Do not modify the inputs. An empty manifest with no replies returns an empty tuple. In `summary` reconcile again before producing this dictionary shape.

```text
{"stored": count, "invalid": count, "failed": count, "pages": {"E": total, "W": total}}
```

Keep both branch keys even when their totals are zero. Count only credited pages. A complete batch may contain failed and invalid items. An inconsistent batch produces no summary.

## 4 · Move work across processes

Use [Workshop 9](workers.md) for startup and cleanup. Implement the module-level worker and the parent’s run function. Use the trusted, small local messages below. Never accept queue messages from outside this simulation.

1. Validate run settings first. Workers must be an integer from 1 through 3. Timeout must be an int or float above zero and at most 60 seconds. Exclude booleans. Raise ValueError for invalid settings, including on empty input. Validate the manifest next. Empty jobs return an empty tuple without launching children.
2. Select `get_context("spawn")` explicitly. Create a fresh multiprocessing queue from that context. For each index from zero up to but excluding the smaller of worker count and job count, launch a Process with `jobs[index::workers]` as its slice. The parent is the producer and reconciler. Keep each child’s data separate.
3. Each worker calls process on its slice and puts one plain tuple `(index, replies)` on the queue. Replies is a tuple of Reply objects. Never depend on arrival order. A silent child must not be mistaken for an empty slice.
4. Collect with a shared deadline based on monotonic time. Pass the remaining time to each blocking get and join. Handle queue.Empty. Read expected replies before joining the producers. Require one envelope per expected integer index and reconcile each slice. Reject a repeated, unknown or malformed envelope. Check every exit code even if all expected replies arrived. After normal joins, check for extra queued envelopes. Reconcile the combined batch.
5. Raise BatchError on missing or inconsistent messages, deadline expiry or abnormal worker exit. Never publish partial totals. Release started children and queue resources on both paths. Use forced termination only for remaining disposable workers on failure. Discard affected channels. Do not reuse their contents. The deadline bounds ordinary waits. Cleanup and process startup can take additional time.

For testing, use small, deterministic faults such as a worker returning without a reply or returning a wrong slice. Avoid deliberately corrupting an operating-system pipe. This project covers trusted local workers and application-level mistakes. It does not establish recovery from machine failure.

## 5 · Demonstrate correctness and measure

These are the three commands that run everything on a full Python installation. The contract checks fail on the untouched starter.

```sh
python3 -m unittest -v test_pipeline
python3 pipeline.py
python3 -c "import pipeline; pipeline.benchmark()"
```

In the dashboard, **Run tests** runs the checks that need no extra process. The others stop with a message that processes cannot start. That message is expected and costs no points.

Keep the five supplied checks. Add at least eight independent test methods covering boundary page counts, booleans, retry call counts, unexpected exceptions, duplicate input before launch, fabricated replies, a missing or duplicated worker response, clean shutdown and equality between one and three workers. Test a failure after a plausible result as well. Use module-level test workers with spawn. Check that a new run after failure uses fresh resources.

The benchmark compares three runs per worker count on 1,000 reproducible jobs. It includes startup, messaging, reconciliation and cleanup. It checks every result against the sequential baseline. Report median elapsed seconds and records per second for each configuration. Use the original full precision for rates. Check the summary of the large fixture separately. Explain one reason changing the job mix might change the recommendation.

## 6 · Submit the decision

Submit your two Python files and a README containing the diagram, predictions, observed counts, Python version, reproduction steps, test count, one fault detected and the fix. Include a benchmark table if you ran the benchmark. If not, ask your AI for its benchmark numbers when it grades, then add them and submit again. Add the README with **＋ file** and name it `README.md`. Record sources, assistance and one independent check of any generated suggestion. Include the limits of the trust boundary and a proposed method to handle ambiguous remote acknowledgments.

End the README with a **120–180 word memo** for the library director. Recommend a worker count for the next rehearsal. Cite measured evidence, distinguish a failed item from a missing result, name one operating risk and identify a decision owner and a condition for expanding the trial. Keep individual identifiers and raw messages out of the memo.

| Essential skill | Points | Evidence |
|---|---:|---|
| Input and processing | 20 | Manifest and page checks 8, exact calls and retry handling 12 |
| Process lifecycle | 20 | Spawn and assignment 6, collection and deadline 8, shutdown 6 |
| Reconciliation | 20 | Identity and envelope checks 8, independent outcome checks 8, summary 4 |
| Verification | 20 | Independent cases 8, failure and recovery 8, reproducibility 4 |
| Engineering judgment | 20 | Measurements 6, design and provenance 6, executive decision 8 |

Apply [course policy](../../POLICIES.md). Advancement requires at least 17/20 raw in each skill. Retain all attempts and repeat weak skills on an equivalent new scenario.

Review [process startup and queues](https://docs.python.org/3.12/library/multiprocessing.html), [monotonic clocks](https://docs.python.org/3.12/library/time.html#time.monotonic) and [test doubles](https://docs.python.org/3.12/library/unittest.mock.html).
