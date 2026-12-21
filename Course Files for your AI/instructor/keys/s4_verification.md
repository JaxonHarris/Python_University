# Stage 4 · Private verification notes

Use after an independent attempt. Ask for the reasoning and evidence behind every requested step. Accept equivalent implementations and well-supported alternatives. Record a learning gap for review without awarding grades here. A paper walkthrough demonstrates reasoning only. Do not claim an actual publication, live installation, real identity check or external service test.

For the W6 extension, distinguish deferred intent from duplicate suppression. Require a stable identity, status change before notification, and a separate state owner per station. A process-local dictionary cannot establish delivery after a restart.

## 1.1 · Station environments

**V4-1.1-a** · Parts 1–2 · Separate interpreter environments avoid collisions. Venv isolates, Poetry and uv add project locking, and Conda can coordinate native builds and runtimes.

**V4-1.1-b** · Parts 3–4 · Expect four independent plans. Distinguish pyproject.toml from poetry.lock and uv.lock, and Conda input from exact platform builds. Check the actual executable and imports.

## 1.2 · Cross-platform selection

**V4-1.2-a** · Parts 1–2 · Choose 2 and identify one compatible artifact per platform. Freeze inputs and tool versions. Compare equal cache states, time resolution separately and check outcomes before claiming a speed advantage.

**V4-1.2-b** · Parts 3–4 · A wheel tag alone cannot provide an absent shared library. Check Conda compatibility, separate conflicting service requirements and test each target from its approved inventory.

## 1.3 · What is in the build?

**V4-1.3-a** · Parts 1–2 · The frontend invokes backend hooks using declared build requirements. Project metadata describes the distribution. A matching wheel avoids a local source build.

**V4-1.3-b** · Parts 3–4 · The CPU tag fails. Root-Is-Purelib controls placement, not eligibility. Compare resolved metadata, archive listing, RECORD and actual license texts against reviewed inputs and rights.

## 1.4 · Release handoff

**V4-1.4-a** · Parts 1–1 · Keep the build-system requires and build-backend entries. Use project name, version and a dependencies array with the range in a single requirement string.

**V4-1.4-b** · Parts 2–3 · Build and inspect both files. Sign attestations for each digest, check identity and provenance, bind tests and approval to bytes and destination. Block the changed file until fresh evidence exists.

## 2.1 · Stop at a bad reading

**V4-2.1-a** · Parts 1–3 · Expect repeatable observations versus interactive state, the breakpoint hook and correct frame movement. Jump can skip or repeat effects. Quit abandons the current session.

**V4-2.1-b** · Parts 4–5 · Use list and p. Evaluation can have side effects and clearing mutates state. Accept break 18, temp < 0 then break, disable and clear by number, plus tbreak 18. Keep all expressions synthetic.

## 2.2 · Failure context

**V4-2.2-a** · Parts 1–3 · Expect where or bt, up and down, post_mortem on the exception traceback and a python -m pdb script.py station plan. A global trace callback can opt into local events on that thread.

**V4-2.2-b** · Parts 4–6 · In 3.12 pm uses the legacy last traceback. Refer native crash evidence to an authorized specialist. Correlate task, thread, ID and time. Compare immutable snapshots before mutation without retaining private locals.

## 2.3 · Measure retention

**V4-2.3-a** · Parts 1–2 · Profile a fixed workload and capture call and return activity. Sampling observes selected instants. Enable tracing with several frames before the measured allocations.

**V4-2.3-b** · Parts 3–3 · Changes are +3, 0 and 0 MiB. Check warmup, owner references and continued matched batches. Persistent unexplained growth warrants investigation.

## 2.4 · Optimization evidence

**V4-2.4-a** · Parts 1–2 · 20 ms inclusive and 5 ms self per call. Descendant times and widths are included in parents. Formatting accounts for 80% of the allocation volume.

**V4-2.4-b** · Parts 3–3 · Reuse stable computed values and bound buffer retention. Check outputs on edge inputs and compare matched unprofiled timing separately from post-cleanup allocations.

## 3.1 · A compact reading

**V4-3.1-a** · Parts 1–1 · Define __format__ and __bytes__ on the class. Distinguish text display from an explicit binary representation independent of memory layout.

**V4-3.1-b** · Parts 2–2 · Expect 0F and a single byte of value 15. Check range, exact integer type, correct return types and ValueError for an unsupported spec.

## 3.2 · Layout tradeoffs

**V4-3.2-a** · Parts 1–2 · Use slots=True in one class, equal inputs and separate allocation and timed lookup trials. Explain slot descriptors and dictionary flexibility without promising a speedup.

**V4-3.2-b** · Parts 3–4 · An unslotted child can regain a dictionary. Give only one base data storage and use empty slots on the mixin and child. New arbitrary fields then need a different design.

## 3.3 · Where names come from

**V4-3.3-a** · Parts 1–2 · Show lexical fallback and an example of shadowing. Bare lookup bypasses the module attribute hook. A lazy attribute can load and cache a dependency on demand.

**V4-3.3-b** · Parts 3–5 · The later binding can silently redirect a trusted call. Qualify the modules. Separate caller locals and module globals from names advertised by a custom discovery hook.

## 3.4 · A narrow package

**V4-3.4-a** · Parts 1–2 · Require a sequence of export names, discovery without eager loading, a guarded sibling import and cached binding. Unknown attributes raise AttributeError.

**V4-3.4-b** · Parts 3–3 · Wildcard exports communicate an API promise. Direct access may remain possible. Store no secrets in attributes and expose only deliberate public operations.

## 4.1 · A provider contract

**V4-4.1-a** · Parts 1–2 · Show a nominal abstract method, structural signature and runtime_checkable decorator. A name-only runtime check can pass while the call fails.

**V4-4.1-b** · Parts 3–3 · A protocol fits independent compatible objects. Regular ABC inheritance can supply implementation and require overrides. Test behavior in both cases.

## 4.2 · Conformance failures

**V4-4.2-a** · Parts 1–2 · Registration supplies membership without methods. A runtime protocol checks attribute presence. A narrower parameter and wider result each violate substitutability.

**V4-4.2-b** · Parts 3–3 · Missing abstract members block instantiation. A concrete name can satisfy abstractness while the incompatible call later raises TypeError.

## 4.3 · Class construction

**V4-4.3-a** · Parts 1–2 · Validate before delegating to type.__new__. Preserve the namespace and class cell. Distinguish metaclass from instance hooks. C3 preserves local order and postpones a shared ancestor.

**V4-4.3-b** · Parts 3–4 · A compatible metaclass must be a subtype of all candidates. Inconsistent ordering instead blocks linearization. Cooperative super follows the actual MRO while explicit dispatch can bypass it.

## 4.4 · Extension hooks

**V4-4.4-a** · Parts 1–2 · Prepare supplies a mapping before the class body. The subclass hook acts during creation after the body. Validate before insertion, forward unused keywords and retain the original class on duplicates.

**V4-4.4-b** · Parts 3–3 · A decorator opts in individual classes. Hooks suit a whole family. Metaclasses can control early namespace preparation but introduce coupling and possible conflicts.

## 5.1 · A two-way feed

**V4-5.1-a** · Parts 1–2 · Require priming, values sent to a waiting yield, a handled exception, yield from and a finally log. Closing the outer generator should close the suspended inner one.

**V4-5.1-b** · Parts 3–4 · Assuming zero initially and on reset, observations are 0, 6, 0 and 3. The delegation expression receives the inner return 3. A stream can avoid retaining all readings.

## 5.2 · Combining batches

**V4-5.2-a** · Parts 1–2 · Require separate captured bindings, ordered concatenation and unpacked calls. Running totals are 2, 6, 12, 20. Runs N, AA and N have totals 2, 10 and 8.

**V4-5.2-b** · Parts 3–4 · A curried call returns another function. Partial fixes arguments. With seed 5 the doubled values total 25. Consume groups immediately. Sorting merges separated station visits.

## 5.3 · Remembered results

**V4-5.3-a** · Parts 1–2 · Unbounded caching retains three entries with three misses. The LRU retains two with four misses. A list is unhashable. Cached results also keep references alive.

**V4-5.3-b** · Parts 3–3 · Accept equal results including empty input, representative repeat rates, measured costs with comparable cache state and a reason grounded in readability or error handling.

## 6.1 · External readings

**V4-6.1-a** · Parts 1–1 · Object reconstruction can run code before validation. Limit bytes, decode JSON with a duplicate-aware pairs hook and enforce exact field names, integer type and range.

**V4-6.1-b** · Parts 2–2 · Select from approved fixed statements for order, then pass a one-element parameter tuple for the name. Never interpolate the external text into the SQL.

## 6.2 · Verification choices

**V4-6.2-a** · Parts 1–2 · Check types and lengths before the comparison. Use PasswordHasher with generated salt, deny failures generically, rehash only after success and conditionally replace the verified version.

**V4-6.2-b** · Parts 3–3 · Fernet gives authenticated encryption but exposes creation time. Do not approve against the stated rule without a compliant design. Escalate key management, metadata and primitive choices to qualified review.

## 6.3 · Two release checks

**V4-6.3-a** · Parts 1–1 · Expect a source job, possible secret and dynamic evaluation review, remediation or authorized disposition and blocking on missing or unresolved evidence. Avoid copying secrets.

**V4-6.3-b** · Parts 2–2 · Verify supported lock input and current advisory access. Require exact coverage, resolve compatible fixed versions, regenerate the lock and rerun audit and tests.

## 7.1 · Choose a scheduler

**V4-7.1-a** · Parts 1–2 · Overlapping waits need no simultaneous bytecode execution. Ordinary threads share an interpreter lock. Independent processes can use multiple cores when work is sufficient.

**V4-7.1-b** · Parts 3–4 · Consider threads, asynchronous tasks and processes respectively. Compare actual wait times, throughput, startup and data-transfer costs under matched conditions.

## 7.2 · Threads and queues

**V4-7.2-a** · Parts 1–2 · Protect the whole read-modify-write sequence, start both before joining and acquire multiple locks in consistent order. Avoid waiting for a worker while holding its required lock.

**V4-7.2-b** · Parts 3–4 · Require one outcome per job, bounded waits and correct completion accounting if using task_done. Retrieve future results and handle exceptions explicitly.

## 7.3 · Work across processes

**V4-7.3-a** · Parts 1–2 · Expect 26 with a clean exit. Require a module-level target, main guard, dedicated endpoints, finite waits, queue drain before join and cleanup.

**V4-7.3-b** · Parts 3–4 · Hold the shared lock over the full increment. Gather pool outcomes and verify job identities. The scalar count alone cannot distinguish a duplicate from a missing result.

## 7.4 · Asynchronous admission

**V4-7.4-a** · Parts 1–2 · Expect async functions, task scheduling and a top-level asyncio.run. Scheduling may vary while successful gather results follow argument order.

**V4-7.4-b** · Parts 3–4 · Use a shared admission clock plus a semaphore under an outer deadline. Exercise cancellation cleanup and adapt the same awaitable boundary to an external client on paper only.

## 8.1 · Gateway selection

**V4-8.1-a** · Parts 1–1 · WSGI calls a synchronous callable and consumes body bytes. ASGI awaits events and can overlap waits. Blocking the event loop impedes other requests.

**V4-8.1-b** · Parts 2–2 · Expect environ and start_response, status such as 200 OK, a list of string header pairs and an iterable of bytes. Test the callback before consuming the response.

## 8.2 · Request boundary

**V4-8.2-a** · Parts 1–1 · Show a constrained Pydantic body, asynchronous route and Depends callable. Separate validation failure, permission denial and success. Do not launch a server.

**V4-8.2-b** · Parts 2–2 · Preserve non-HTTP scopes and unrelated headers, send a copied start event and reset the token in finally. Check isolation under interleaving and in the failing caller.

## 8.3 · A slow service

**V4-8.3-a** · Parts 1–2 · The serial ceiling is 20 requests per second. Interleaved tasks share a thread. Task-specific context with token restoration isolates request bindings.

**V4-8.3-b** · Parts 3–3 · Synchronous workers may suit the existing database if bounded by its pool. Awaitable feeds favor ASGI subject to connection and downstream limits. Accept justified alternatives.

## 8.4 · A distributed trace

**V4-8.4-a** · Parts 1–1 · A provider supplies tracers with sampling configuration. A processor handles span lifecycle and export. Related spans share trace identity and have distinct span identifiers.

**V4-8.4-b** · Parts 2–2 · Require the active span at each injection and the extracted parent at each receiver. With no ambient context a missing carrier starts a separate trace at that hop.

## 8.5 · An operating budget

**V4-8.5-a** · Parts 1–2 · Allow 0.05 CPU seconds and 0.4 blocking seconds per second. Propagate a fresh context to a worker and establish the binding before task creation. Bound queued records to limit memory.

**V4-8.5-b** · Parts 3–3 · Expect 6 decimal MB daily before indexing overhead. Protect required outcomes, cap optional volume, monitor queue pressure and limit enhanced sampling to a reviewed period.
