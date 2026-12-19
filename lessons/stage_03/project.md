# Stage 3 portfolio · Meridian circulation service

**Decision for the library director.** Can a desk pilot trust the availability counts when two clerks try to lend the last copy? Build a local API that rejects inconsistent requests, keeps its change history in step with inventory and lets a reviewer explain what happened without reading private records.

This is an individual, open-book project after [Pack 21](../week_21/README.md) and the [Stage 3 workshops](README.md). Allow five 45–60 minute study periods on non-Sundays. No fixed deadline is assigned. Use Python 3.11+ and the standard library. Keep the simulation offline, in one process with sequential requests. Use only the two fictional titles below. No credentials, real people, files containing records or listening service are needed.

This independent exercise supports the [syllabus mapping](../../SYLLABUS.md) to secure development, privacy and executive communication for Tulane’s MS in Cyber Technology. It carries no university credit.

## 1 · Prepare the desk

Copy [circulation.py](circulation.py) and [test_circulation.py](test_circulation.py) to a fresh practice folder. Keep the originals intact. Start with the contract tests, which will fail until you implement the starter. From the practice folder run the following commands.

```sh
python3 -m unittest -v test_circulation
python3 circulation.py
```

Keep imports free of database creation, log configuration and demonstration output. The starter supplies the schema, seed rows, in-memory logger destination and a demonstration driver. Inspect them before coding. Use a separate execute call per SQL statement. A single open connection holds the current state across requests. A fresh connection starts a new simulation.

| Book | Capacity | Available initially |
|---|---:|---:|
| BK-01 | 2 | 1 |
| BK-02 | 1 | 1 |

The books table holds those counts. The history table starts empty and keeps one row per successful change. Its sequence number determines order. It records only the book and action. Closing the connection discards both tables.

## 2 · Specify the boundary

Implement `handle(db, role, raw, log)` as the internal API. It returns a pair of integer status and a dictionary. The caller supplies a trusted role string separately from the untrusted JSON text. This simulates a decision made by an upstream identity layer. Never infer authority from the request. A reader can check availability. A clerk can check, lend and return. Other roles have no access. The caller also supplies a working dedicated logger and an idle connection created by the starter.

Apply these checks in order. Stop on the first failure. Every rejection returns exactly `{"error": "LABEL"}` with the lower-case label from the table.

| Stage | Rule | Status and label on failure |
|---|---|---|
| Role | Exactly reader or clerk | 403 forbidden |
| Envelope | raw is a string of at most 160 characters before trimming | 400 malformed |
| Decode | Parse exactly one JSON document. Reject repeated object keys and nonstandard NaN or Infinity tokens | 400 malformed |
| Shape | Exactly two keys, book and action, both string values. Book matches `BK-[0-9]{2}` in full. Action is check, lend or return | 422 invalid |
| Permission | This role may perform this action | 403 forbidden |
| Lookup | The well-formed book exists | 404 missing |
| Transition | Lend requires available above zero. Return requires room below capacity | 409 conflict |
| Database | An unexpected sqlite3.Error while serving an authorized request | 500 storage |

For decoding, json.loads can call `object_pairs_hook` with ordered key-value pairs before they become a dictionary. A callback can reject duplicates and return a mapping. The `parse_constant` callback receives nonstandard constant names. Raise ValueError for invalid input. Keep parsing errors separate from storage errors. A syntactically valid list or null fails shape validation. Compare exact strings without trimming or case folding.

On success return status 200 with exactly the book and the resulting available count. For example, a clerk lending BK-01 on a fresh connection receives `(200, {"book": "BK-01", "available": 0})`. A second lend conflicts. A check must leave both tables unchanged.

## 3 · Make changes atomic

Use bound parameters for all request values. Each successful lend subtracts one and each successful return adds one. Write the matching history row in the same transaction. Let errors reach the transaction manager before converting them into safe responses. Keep the connection open and idle after each request. No rejection may change either table. Check both bounds and both books independently.

The starter uses explicit BEGIN with SQLite legacy transaction control as in [Workshop 9](storage.md). A connection context alone does not issue BEGIN in this configuration. Test rollback by dropping history in a fresh disposable in-memory fixture, then attempting an otherwise valid lend. Expect a storage failure and unchanged book counts. Discard that fixture afterward.

## 4 · Build an observable service

Using [Pack 20](../week_20/README.md), implement EventFormatter and one event per request after its outcome is known. Use the logger supplied by the caller. The event is one JSON line containing exactly `event` with value `circulation`, `status` as an integer and `level` as the uppercase level name. Use INFO for success, WARNING for all 4xx responses and ERROR for 500. The order of JSON fields is immaterial. Pass the status as a LogRecord extra field named status. Do not log request text, roles, book identifiers, counts, exception details, headers or stack traces. Do not add handlers in handle.

Trace the six calls in the supplied demo by hand. Then compare the status sequence, final counts and ordered history with the observed output. Repeat from a fresh process and compare the two runs. The terminal status summary and a caller's returned data are separate from the event stream.

## 5 · Submit evidence and a decision

Submit the two Python files and a README as the Stage 3 portfolio. Include reproduction commands, interpreter version, observed test count, one regression you caught, and a short decision record. Name the trusted inputs, protected data, rejected design alternative, assistance used and one independent check on any generated suggestion. Explain why a new connection on every request would invalidate a double-lend test.

Keep the supplied tests. Add at least eight independent test methods. Cover both permission levels, validation order, duplicate keys, a 160/161-character boundary, Unicode digits, wrong field types, both inventory edges, repeat requests, cross-book isolation, rollback of the first write and exact log fields for all status families. Include a check that an unexpected programming error is not silently converted into an input rejection. Use fresh in-memory fixtures. Assert state as well as status.

Write a **120–180 word memo** for the library director. Recommend whether to proceed with a supervised pilot. Include the measured number of changes and refusals, explain one rejected operation in plain language, describe what the rollback test demonstrated, and name an owner and a prerequisite for the next decision. Be explicit about sequential execution, simulated identity and lack of durable storage. Avoid raw requests or identifiers in the memo. The demo cannot establish safety under concurrent clients or production readiness.

| Essential skill | Points | Evidence |
|---|---:|---|
| Input and permissions | 20 | Parsing and shape 10, authority and precedence 10 |
| State integrity | 20 | Bound SQL and transitions 8, atomic history and rollback 12 |
| Service behavior | 20 | Response contract 8, structured events 8, lifecycle 4 |
| Verification | 20 | Independent cases 8, failure injection 6, repeatability and regression evidence 6 |
| Engineering judgment | 20 | Executive decision 8, limitations and privacy 6, decision record and provenance 6 |

Projects contribute under [course policy](../../POLICIES.md). Advancement requires 17/20 raw in each skill. Retain attempts and repeat weak skills on an equivalent fresh scenario.

References checked Dec 17, 2026. See [JSON decoding](https://docs.python.org/3/library/json.html#json.loads), [SQLite transactions](https://docs.python.org/3/library/sqlite3.html#transaction-control) and [logging](https://docs.python.org/3/library/logging.html#logging.Logger.debug).
