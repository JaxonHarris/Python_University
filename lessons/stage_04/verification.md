# Stage 4 · Weather station verification

These 62 open-book tasks cover 105 numbered parts of the [PCPP2-32-202 v2.3 blueprint](https://pythoninstitute.org/pcpp2-exam-syllabus), checked December 17, 2026. Each heading identifies one objective. The part numbers refer to the list inside that objective. A timed question samples the objective. Use the tasks to check the details that a single question may miss.

Choose a weak area after the linked [workshops](README.md). Allow 15–30 minutes per task on a study day. Keep Sundays and holidays clear. These checks are ungraded. They do not replace a timed attempt.

## Evidence to bring

Use the fictional weather station throughout. Give the task ID, prediction, reasoning and an independent check. For code include a normal and a boundary case. For a decision compare evidence for two options. After feedback, repeat any missing step with different data. Use the linked [drill pairs](drills.html) and the corresponding positions in [all three forms](exam.md) for focused review.

Use CPython 3.12 and only synthetic data. Work through tool commands, package management, debugger sessions, signing, publication, authentication, web frameworks, external requests and telemetry on paper. Trace standard library examples on paper or use a fresh local practice file. Do not collect real records, use credentials, inspect other processes or contact services. Label paper results as predictions.

For a separate course extension, use [W6](patterns.md) to redesign a station retry with a command and a proxy. Draw the change notification and explain why two stations might need independent state.

## 1.1 · Station environments

Study [W1 1](environments.md). Review [D4-01](drills.html#D4-01). Timed positions 01.

**V4-1.1-a** · Parts 1–2 · Two stations require different sensor libraries. Explain isolation and compare venv, Poetry, uv and Conda for a Python-only service and a native driver.

**V4-1.1-b** · Parts 3–4 · Using the W1 command sketches, write a separate setup plan for each tool. Mark the interpreter selector, project requirements, lock or environment configuration and one runtime check.

## 1.2 · Cross-platform selection

Study [W1 1–4](environments.md). Review [D4-02](drills.html#D4-02), [D4-03](drills.html#D4-03). Timed positions 02, 03.

**V4-1.2-a** · Parts 1–2 · On paper generate a lock table for N and S. Both require sensor 2 or 3. Only N has a build of 3. Both support 2. Require the same release. Design a fair uv versus pip or Poetry resolution trial.

**V4-1.2-b** · Parts 3–4 · If S needs a native runtime available only through the approved Conda channel, compare a wheel-only pip plan with a channel-based solve. Recommend an environment strategy for several services.

## 1.3 · What is in the build?

Study [W2 1–2](releases.md). Review [D4-04](drills.html#D4-04). Timed positions 04.

**V4-1.3-a** · Parts 1–2 · Draw the PEP 517 frontend and backend handoff for a PEP 621 weather project. Contrast installing a wheel with building from a source archive on a small kiosk.

**V4-1.3-b** · Parts 3–4 · Inspect a hypothetical cp312-cp312-manylinux_2_28_x86_64 wheel on an ARM station. Explain purelib and platlib, then list checks for dynamic version, included code and license files.

## 1.4 · Release handoff

Study [W2 1–4](releases.md). Review [D4-05](drills.html#D4-05), [D4-06](drills.html#D4-06). Timed positions 05, 06.

**V4-1.4-a** · Parts 1–1 · Adapt the W2 TOML to name forecast, version 2.0 and a runtime dependency gauge >=1,<3. Mark the fields that let the frontend find the build hooks.

**V4-1.4-b** · Parts 2–3 · Plan a Hatchling build and a Twine transfer to private preview and then public release on paper. Show separate signing, testing and approval steps. Insert a changed digest and trace the stop.

## 2.1 · Stop at a bad reading

Study [W3 1](diagnostics.md). Review [D4-07](drills.html#D4-07), [D4-08](drills.html#D4-08). Timed positions 07, 08.

**V4-2.1-a** · Parts 1–3 · A reading changes inside normalize. Compare a print probe with breakpoint() and a custom hook. Give a pdb plan using step, next, return and continue. Explain the risks of jump and when to quit.

**V4-2.1-b** · Parts 4–5 · At line 18 local temp is negative. On paper list source, inspect temp, compare evaluating len(rows) with executing rows.clear(), then set, list, disable and clear a conditional stop. Add a one-use stop.

## 2.2 · Failure context

Study [W3 1–3](diagnostics.md). Review [D4-09](drills.html#D4-09), [D4-10](drills.html#D4-10). Timed positions 09, 10.

**V4-2.2-a** · Parts 1–3 · Draw run → record → convert. Navigate both directions with pdb and show where to inspect a caught traceback. Give a launch sketch with a station argument. Explain which frames receive a thread-specific trace callback.

**V4-2.2-b** · Parts 4–6 · Contrast an interactive unhandled exception, a native crash and a silent mutation in a task while a worker waits. Choose between pm, a restricted dump review, a conditional stop and a logpoint. Specify task and thread evidence.

## 2.3 · Measure retention

Study [W3 3–4](diagnostics.md). Review [D4-11](drills.html#D4-11). Timed positions 11.

**V4-2.3-a** · Parts 1–2 · Design a deterministic cProfile run for classify. Explain how call counts differ from sampling. Show when to start tracemalloc to preserve caller chains.

**V4-2.3-b** · Parts 3–3 · Post-cleanup live readings are 9, 12, 12 and 12 MiB. Compare adjacent snapshots by traceback. What would justify investigating a leak?

## 2.4 · Optimization evidence

Study [W3 3–4](diagnostics.md). Review [D4-12](drills.html#D4-12), [D4-13](drills.html#D4-13). Timed positions 12, 13.

**V4-2.4-a** · Parts 1–2 · A pstats report has 50 calls with 1 s cumulative and 0.25 s self CPU time. Calculate both averages. A memory flame graph attributes 80 of 100 MiB to formatting. Explain both parent-child relationships.

**V4-2.4-b** · Parts 3–3 · Suggest distinct changes for repeated calculations and retained buffers. State how to verify output equivalence and measure the relevant cost without profiler bias.

## 3.1 · A compact reading

Study [W4 1](catalog.md). Review [D4-14](drills.html#D4-14). Timed positions 14.

**V4-3.1-a** · Parts 1–1 · Design a Reading object with a deliberate display format and scanner conversion. Identify which type hooks Python looks up for format and bytes.

**V4-3.1-b** · Parts 2–2 · Implement the two hooks for a sensor value from 0 to 255. Demonstrate 15 as uppercase two-digit hex and a one-byte value. Reject unsupported specs.

## 3.2 · Layout tradeoffs

Study [W4 2](catalog.md). Review [D4-15](drills.html#D4-15), [D4-16](drills.html#D4-16). Timed positions 15, 16.

**V4-3.2-a** · Parts 1–2 · Create matched slotted and ordinary dataclasses for hourly readings. Compare storage and repeated attribute reads. Identify descriptors and the instance dictionary where present.

**V4-3.2-b** · Parts 3–4 · Predict the effect of adding an unslotted subclass. Design a method-only mixin and a layout that avoids a conflict between two nonempty slot bases. State the flexibility cost.

## 3.3 · Where names come from

Study [W4 3–4](catalog.md). Review [D4-17](drills.html#D4-17), [D4-18](drills.html#D4-18). Timed positions 17, 18.

**V4-3.3-a** · Parts 1–2 · Trace one name through local, enclosing, global and built-in resolution. Contrast a missing bare name with a missing module attribute that triggers a deferred import.

**V4-3.3-b** · Parts 3–5 · Two station packages export read. Demonstrate a wildcard collision, repair the imports, and compare globals(), locals() and dir(module) when a lazy attribute is still unloaded.

## 3.4 · A narrow package

Study [W4 4](catalog.md). Review [D4-19](drills.html#D4-19). Timed positions 19.

**V4-3.4-a** · Parts 1–2 · On paper write weather/__init__.py with __all__, __dir__ and __getattr__ so a forecast reader is advertised, loaded once on access and unknown names fail.

**V4-3.4-b** · Parts 3–3 · Explain how an internal helper can remain reachable despite being absent from the export list. Propose a boundary that avoids exposing sensitive state.

## 4.1 · A provider contract

Study [W5 1](plugins.md). Review [D4-20](drills.html#D4-20). Timed positions 20.

**V4-4.1-a** · Parts 1–2 · Sketch both an ABC and a structural protocol for read(channel) returning text. Add a runtime-checkable form and predict the result for a method missing the channel parameter.

**V4-4.1-b** · Parts 3–3 · Choose an interface for unrelated vendor readers and a different arrangement for a family sharing a concrete calibration helper. Justify both choices.

## 4.2 · Conformance failures

Study [W5 1](plugins.md). Review [D4-21](drills.html#D4-21). Timed positions 21.

**V4-4.2-a** · Parts 1–2 · Register a virtual reader on paper. Contrast that with a runtime protocol check. Predict static checker feedback for an integer input contract when a provider accepts bool or returns object instead of str.

**V4-4.2-b** · Parts 3–3 · Demonstrate an abstract property that blocks construction and a concrete replacement method with a wrong signature. Identify the two distinct failure points.

## 4.3 · Class construction

Study [W5 2–3](plugins.md). Review [D4-22](drills.html#D4-22), [D4-23](drills.html#D4-23). Timed positions 22, 23.

**V4-4.3-a** · Parts 1–2 · Adapt the W5 creation trace to validate a station code in a type subclass. Show namespace preparation, class body, metaclass creation and initialization, instance creation and initialization. Derive the diamond order.

**V4-4.3-b** · Parts 3–4 · Construct two competing metaclasses on paper. Distinguish their conflict from inconsistent base ordering. Use mro() to explain why one hard-coded base call skips a mixin.

## 4.4 · Extension hooks

Study [W5 3–4](plugins.md). Review [D4-24](drills.html#D4-24), [D4-25](drills.html#D4-25). Timed positions 24, 25.

**V4-4.4-a** · Parts 1–2 · Build a station registry with __init_subclass__ that consumes a code keyword and rejects duplicates. Supply a default unit through __prepare__. Explain why these hooks run at different times.

**V4-4.4-b** · Parts 3–3 · Compare using a class decorator, a subclass hook and a metaclass for a project where only selected classes need registration. Defend the smallest suitable mechanism.

## 5.1 · A two-way feed

Study [W7 1](streams.md). Review [D4-26](drills.html#D4-26), [D4-27](drills.html#D4-27). Timed positions 26, 27.

**V4-5.1-a** · Parts 1–2 · Build a generator that yields its current rain total, accepts increments and returns its total on None. Delegate to it, inject a reset exception and demonstrate early close on a separate run.

**V4-5.1-b** · Parts 3–4 · Trace next, send(6), reset, send(3) and finish. Contrast the inner return with a yielded observation. Explain when eager collection would be a poor choice.

## 5.2 · Combining batches

Study [W7 2–3](streams.md). Review [D4-28](drills.html#D4-28), [D4-29](drills.html#D4-29). Timed positions 28, 29.

**V4-5.2-a** · Parts 1–2 · Use a closure to fix a scale, chain station batches NA and AN, and apply a function to station and value pairs with starmap. Show running sums and adjacent groups for values 1–4 scaled by two.

**V4-5.2-b** · Parts 3–4 · Compare a curried conversion with partial. Reduce the converted values with seed 5. Show how advancing groupby too soon loses readings and when sorting by station changes the question.

## 5.3 · Remembered results

Study [W7 3–4](streams.md). Review [D4-30](drills.html#D4-30). Timed positions 30.

**V4-5.3-a** · Parts 1–2 · Trace keys P, Q, R, P with cache and with lru_cache(maxsize=2). Compare retained entries, misses and the result of passing an ordinary list key.

**V4-5.3-b** · Parts 3–3 · Rewrite a cached map and reduce expression as a loop. Specify an input distribution, correctness check and measurement that could justify either implementation.

## 6.1 · External readings

Study [W8 1](defense.md). Review [D4-31](drills.html#D4-31), [D4-32](drills.html#D4-32). Timed positions 31, 32.

**V4-6.1-a** · Parts 1–1 · A station proposes unpickling external readings and checking their fields afterward. Explain the ordering risk and design a bounded alternative rejecting duplicate names and booleans as counts.

**V4-6.1-b** · Parts 2–2 · Review a SELECT that interpolates the station name and sort column. Replace the name with a bound SQLite value and constrain the structural choice.

## 6.2 · Verification choices

Study [W8 2](defense.md). Review [D4-33](drills.html#D4-33), [D4-34](drills.html#D4-34). Timed positions 33, 34.

**V4-6.2-a** · Parts 1–2 · On paper compare fixed-size byte tags with compare_digest. Then trace argon2-cffi enrollment, mismatch, invalid verifier and successful verification with updated parameters. Include the update guard.

**V4-6.2-b** · Parts 3–3 · A station needs recoverable notes and a rule against timestamp exposure. Evaluate Fernet and a proposed custom primitive combination against the rule. State who must review the decision.

## 6.3 · Two release checks

Study [W8 3–4](defense.md). Review [D4-35](drills.html#D4-35). Timed positions 35.

**V4-6.3-a** · Parts 1–1 · Draft a paper CI step for Bandit on a reviewed source tree. Include B105 and B307, assignment of owners and a condition that prevents a failed scan from passing.

**V4-6.3-b** · Parts 2–2 · A pylock inventory has a direct driver and an indirect formatter. A pip-audit report skips the formatter. Model the job, explain the gap and plan a retest after a fictional advisory affects it.

## 7.1 · Choose a scheduler

Study [W9 1–3](workers.md). Review [D4-36](drills.html#D4-36). Timed positions 36.

**V4-7.1-a** · Parts 1–2 · Draw timelines for overlapping station waits on one loop and simultaneous pure Python calculations on separate cores. Explain the conventional CPython 3.12 GIL in each case.

**V4-7.1-b** · Parts 3–4 · Choose a model for a blocking device library, an awaitable status service and a long pure Python transform. Give one measurement that might overturn each choice.

## 7.2 · Threads and queues

Study [W9 1](workers.md). Review [D4-37](drills.html#D4-37), [D4-38](drills.html#D4-38). Timed positions 37, 38.

**V4-7.2-a** · Parts 1–2 · Use two Thread objects to update the same station total. Show start and join, protect the update, and draw a deadlock possible with a second lock. Repair the order.

**V4-7.2-b** · Parts 3–4 · Move result delivery to Queue. Then compare a two-worker ThreadPoolExecutor for simulated blocking reads. Demonstrate how errors become visible in both designs.

## 7.3 · Work across processes

Study [W9 2](workers.md). Review [D4-39](drills.html#D4-39), [D4-40](drills.html#D4-40). Timed positions 39, 40.

**V4-7.3-a** · Parts 1–2 · Adapt totals_demo.py to give a spawned worker three temperatures of 1, 3 and 4. Send the job by Pipe, receive the sum of squares by Queue and verify exit and result independently.

**V4-7.3-b** · Parts 3–4 · Show how two processes can count completions in a synchronized Value. Compare with independent jobs in a process pool. State which evidence establishes every station was counted once.

## 7.4 · Asynchronous admission

Study [W9 3](workers.md). Review [D4-41](drills.html#D4-41), [D4-42](drills.html#D4-42). Timed positions 41, 42.

**V4-7.4-a** · Parts 1–2 · Create tasks for three synthetic station lookups. Use await and gather in a standalone event loop. Record submission order, possible completion orders and result order.

**V4-7.4-b** · Parts 3–4 · Use an offline awaitable transport with one stalled station. Design a timeout covering admission, two slots and a minimum 0.5 s gap between starts. Show which resources are released on cancellation.

## 8.1 · Gateway selection

Study [W10 1](service.md). Review [D4-43](drills.html#D4-43). Timed positions 43.

**V4-8.1-a** · Parts 1–1 · Compare a synchronous Gunicorn WSGI worker and an ASGI app on Uvicorn for overlapping waits. Contrast invocation and response delivery and identify a blocking hazard.

**V4-8.1-b** · Parts 2–2 · Write a tiny WSGI application for a fixed weather response. Give a fake environ and callback and show the callback fields and returned iterable.

## 8.2 · Request boundary

Study [W10 1–2](service.md). Review [D4-44](drills.html#D4-44), [D4-45](drills.html#D4-45). Timed positions 44, 45.

**V4-8.2-a** · Parts 1–1 · Adapt the W10 FastAPI sketch on paper to accept a strict station number 1–8. Inject an allowed set and trace a text number, a valid but disallowed station and an allowed one.

**V4-8.2-b** · Parts 2–2 · Write an ASGI wrapper around a fake app. Set a station ContextVar, replace an ID in the start event while retaining duplicate cookies, and demonstrate cleanup after an exception.

## 8.3 · A slow service

Study [W10 1–3](service.md). Review [D4-46](drills.html#D4-46), [D4-47](drills.html#D4-47). Timed positions 46, 47.

**V4-8.3-a** · Parts 1–2 · A database call blocks one event loop for 50 ms per request. Estimate its ideal ceiling. Explain why threading.local can mix station IDs and how ContextVar helps.

**V4-8.3-b** · Parts 3–3 · Choose WSGI workers or an ASGI runner for a blocking legacy database and again for many concurrent nonblocking feeds. Identify one capacity constraint for each.

## 8.4 · A distributed trace

Study [W10 3](service.md). Review [D4-48](drills.html#D4-48). Timed positions 48.

**V4-8.4-a** · Parts 1–1 · Draw how a TracerProvider, sampler, span processor and exporter participate in a weather lookup. Distinguish a trace ID from the ID of each individual span.

**V4-8.4-b** · Parts 2–2 · Adapt the W10 OpenTelemetry SDK sketch to draw station → forecast → archive on paper. Show both header injections, extractions and the expected parent chain. Remove one carrier and predict the effect.

## 8.5 · An operating budget

Study [W10 3–4](service.md). Review [D4-49](drills.html#D4-49), [D4-50](drills.html#D4-50). Timed positions 49, 50.

**V4-8.5-a** · Parts 1–2 · Each second 500 records take 0.1 ms formatting and 0.8 ms blocking delivery each. Calculate both costs, then diagnose a lost binding in a fresh executor thread versus a task spawned before binding.

**V4-8.5-b** · Parts 3–3 · Keep 10,000 outcomes and sample 5% of 100,000 diagnostics daily at 400 bytes per retained record. Estimate indexing volume and propose a plan for a temporary diagnostic surge.
