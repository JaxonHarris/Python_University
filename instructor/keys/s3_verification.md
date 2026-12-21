# Stage 3 · Private verification guide

Release feedback only after a genuine attempt. Keep timed answers separate. For every prompt below inspect each requested part. Mark demonstrated only if the explanation matches the behavior and the learner supplies independent evidence. Mark incomplete for unsupported claims and identify the missing part. Treat unattempted items separately. This diagnostic carries no grade. Ask for a changed example after coaching and apply course policy separately to formal reassessment.

The subpoint ranges correspond to the December 17, 2026 review of PCPP1-32-102 v1.3. The evidence below illustrates acceptable responses. Other correct designs are welcome. Never execute an unreviewed submission.

## 1.1 · Language operations

**V3-1.1-a** · Parts 1–4 · Map the operations to `__init__`, inherited `__eq__`, `__str__`, `__abs__`, `__getitem__` and fallback `__getattr__`. The metaclass controls `__instancecheck__` and can admit a validated string without converting it.

**V3-1.1-b** · Parts 5–6 · Use `__add__`, check the other type and capacity, return NotImplemented for unrelated operands and build a fresh queue. Compare contents before and after and exercise an unsupported pair.

## 1.2 · Decorator transformations

**V3-1.2-a** · Parts 1–4 · A registry stores and returns the class. A prefix factory returns a decorator whose wrapper closes over the prefix. The meter constructor accepts the original function and returns a callable instance.

**V3-1.2-b** · Parts 5–9 · Require `outer(inner(f))` in each order. Trace entry and return in opposite directions. Store the function and count in `__init__`, increment and delegate in `__call__`. Use wraps on function wrappers or update_wrapper on instances. Check names, wrapper links and two invocations.

## 1.3 · Method receivers

**V3-1.3-a** · Parts 1–2 · Display binds self. Validation needs no receiver. Construction binds the runtime class even through an instance, preserving subtype information.

**V3-1.3-b** · Parts 3–6 · Require staticmethod and classmethod, calls through both class and instance, validation before counting and construction via cls. With inherited integer state, the first subclass increment reads the inherited value and writes a new subclass attribute.

## 1.4 · Managed attributes

**V3-1.4-a** · Parts 1–4 · A data descriptor with a getter wins over the dictionary and receives assignment and deletion. An ordinary getter-only descriptor yields to an instance entry. Deleting that entry exposes the getter.

**V3-1.4-b** · Parts 5–7 · Use `__set_name__` to derive storage per declared field, return the descriptor on class access, validate before storage, and use the instance for values. Demonstrate independence, unchanged good values after rejection and priority over a public dictionary entry.

## 1.5 · Built-in extensions

**V3-1.5-a** · Parts 1–2 · Iteration, indexing and content comparisons are inherited. Subclassing reuses list behavior, but independent mutation methods may bypass a single override.

**V3-1.5-b** · Parts 3–4 · Initialize the counter separately and call the base append once per explicit call. Extending can add values without dispatching to the override. Check the count and final sequence separately.

## 2.1 · Abstract contracts

**V3-2.1-a** · Parts 1–2 · Derive each contract from ABC and mark its required method abstract. Shared behavior can remain concrete. Outstanding abstract names block instantiation.

**V3-2.1-b** · Parts 3–6 · Trace successful class definition and failed partial instantiation. A complete compatible subclass must support both calls. A wrong signature can clear the abstract name yet raise TypeError at use, so exercise both interfaces.

## 2.2 · Class construction

**V3-2.2-a** · Parts 1–4 · Use three-argument type for construction and single-argument type for inspection. Check `__name__`, `__class__`, `__bases__` and `__dict__`. The class is an instance of its metaclass. Inherited fields need no entry in the new namespace.

**V3-2.2-b** · Parts 5–6 · The metaclass sets a default in the new namespace before delegating. The class method reads cls.revision, so base, implicit subtype and explicit subtype report 6, 1 and 8.

## 2.3 · Failure evidence

**V3-2.3-a** · Parts 1–4 · Both domain errors retain the handled conversion failure as context. An explicit raise from the original sets the cause too. Inspect args on the exception object using only synthetic text.

**V3-2.3-b** · Parts 5–9 · Walk `__traceback__` via tb_next. Use add_note on the original. Bare raise propagates it. Raising from None suppresses default chain display but preserves context. A failing finally can replace the top failure. Protect cleanup and report both failures.

## 2.4 · Grouped failures

**V3-2.4-a** · Parts 1–4 · Wrap the failures in one ExceptionGroup. The ValueError subgroup runs through the matching clause. Both remaining exceptions continue in a residual group.

**V3-2.4-b** · Parts 5–8 · Preserve nesting and notes at the leaves. After the inner ValueError and outer LookupError handling, TypeError remains nested. A list supports inspection but needs explicit checking. A group propagates simultaneous failures through the exception mechanism.

## 3.1 · Copy graphs

**V3-3.1-a** · Parts 1–3 · One shared pair has matching id and is identical. The distinct list compares equal but has a different id while all objects remain alive.

**V3-3.1-b** · Parts 4–6 · Use copy.copy and copy.deepcopy. Shared mutable items survive the shallow copy. A single deep copy keeps internal aliases separate from the source. Replacing a mapping entry affects only that mapping. Immutable values can be shared.

## 3.2 · Persistence

**V3-3.2-a** · Parts 1–4 · Use dumps and loads on the fixture only. Check equal contents, preserved inner alias and separation from the source. Bytes require storage for persistence. Refuse untrusted pickle input before decoding.

**V3-3.2-b** · Parts 5–7 · c creates if missing, w requires an existing store and r is read-only. Assign changes back and close after each use. Each value is pickled independently, so separate keys cannot guarantee shared identity across retrievals.

## 3.3 · Exchange formats

**V3-3.3-a** · Parts 1–4 · Use writer and reader, then DictWriter with headers and DictReader. Set newline to the empty string on text files. Agree on UTF-8 and dialect explicitly. Preserve codes as text and validate numeric fields separately.

**V3-3.3-b** · Parts 5–7 · Use dumps and loads. Require string object keys for reliable round trips. Arrays decode as lists, including the original tuple. Strings and numbers retain ordinary counterparts. JSON true and null correspond to True and None.

**V3-3.3-c** · Parts 8–12 · Use qualified names or a prefix map with find and findall. Update text and serialize before reparsing. Parsing checks structure, not schema validity. Justify CSV for rows, JSON for nested values and XML for namespace or schema requirements.

## 3.4 · Type contracts

**V3-3.4-a** · Parts 1–3 · For example use `rows: list[Row]`, a list of Row parameters and an int result. State what field each row provides and what the result measures.

**V3-3.4-b** · Parts 4–6 · An editor can suggest fields. A checker can flag a visible mismatch but untyped data may bypass it. Annotations impose no runtime guard. Validate decoded rows before arithmetic or an int plus str can fail.

## 3.5 · Generated records

**V3-3.5-a** · Parts 1–5 · Require kw_only and slots, field metadata, an init=False result and validation in `__post_init__`. Metadata alone never enforces limits. Compare equal inputs and reject invalid or positional construction.

**V3-3.5-b** · Parts 6–9 · Use object.__setattr__ for the frozen derived field during initialization. Slots can avoid an instance dictionary, while freezing guards assignment. NamedTuple supports positional use. Pydantic can validate or coerce according to settings. Benchmark equivalent validated inputs and check behavior before comparing costs.

## 3.6 · Resource lifetime

**V3-3.6-a** · Parts 1–5 · Implement exit and override entry to return the buffer. The base supplies a default entry returning self. Close after successful entry, propagate by returning a false value, and handle partial acquisition inside entry because exit cannot run then.

**V3-3.6-b** · Parts 6–8 · Use contextmanager with try and finally around yield. A body failure returns at the yield as an exception. Finally attempts release on either path. A cleanup exception can obscure the original, so inspect the chain.

## 4.1 · Immutable state

**V3-4.1-a** · Parts 1–4 · Use a frozenset of strings for stable membership, a frozen mapping design for fixed bindings and a mapping proxy for a live view. Explain that mutable nested values can change and frozen mappings need implementation-specific hash checks.

**V3-4.1-b** · Parts 5–6 · The dataclass guards attribute replacement while an aliased list can still change. Converting strings to an owned tuple isolates this collection. A custom class must deliberately protect assignment and define any needed equality and hash rules.

## 4.2 · Pattern choice

**V3-4.2-a** · Parts 1–5 · match fails at position zero. search finds BK-07. findall gives two captured pairs and finditer supplies spans and groups. Use pattern.sub for both replacements and re.split on whitespace to obtain See, X, X.

**V3-4.2-b** · Parts 6–8 · Use non-capturing alternatives and one suffix capture with fullmatch on split tokens, or enforce explicit boundaries. Named captures with finditer expose values and positions. Reject the three-digit suffix without extracting a partial code.

## 4.3 · Display formatting

**V3-4.3-a** · Parts 1–5 · For width 3 expect 006 and for `f'{count=}'` expect count=6. Delegate stock to `__format__`. F-string expressions are compiled with the source and evaluated at execution. The other mechanisms consume supplied values through fields, operators or placeholders.

**V3-4.3-b** · Parts 6–8 · Locate loading, formatting and assembly versus method lookup and invocation. Control the interpreter, value types, setup and output equality over repeated trials. Avoid universal speed claims. Missing width gives NameError, invalid Q gives ValueError.

## 4.4 · Output boundaries

**V3-4.4-a** · Parts 1–2 · Evaluation treats incoming text as executable instructions. Even ordinary returned text can change page structure if inserted as raw markup.

**V3-4.4-b** · Parts 3–6 · Dollar substitution returns text. A t-string retains separate literal and interpolation data after evaluating expressions. Neither selects escaping automatically. Escape HTML text once, serialize original data with JSON and use bound database values.

## 5.1 · Design proposals

**V3-5.1-a** · Parts 1–3 · Discuss purpose, motivation, type, review, status, alternatives and compatibility. Distinguish Standards Track, Informational and Process. Verify implementation for the target version rather than assuming a draft is available.

**V3-5.1-b** · Parts 4–7 · Link PEP 20 to explicit errors and readability. Preserve a distinguishable failure path. PEP 8 addresses code conventions and PEP 257 guides docstrings.

## 5.2 · Style review

**V3-5.2-a** · Parts 1–6 · Require consistent four-space blocks, aligned or hanging continuation, conventional 79 and 72 limits for code and flowing prose, appropriate top-level spacing, separated import groups, consistent quotes and a comma on the final vertical argument.

**V3-5.2-b** · Parts 7–11 · Use a compatible snake_case name for new functions, CapWords for classes and uppercase constants. Use identity for None. Block comments align with the code and inline comments get two preceding spaces. Explain a constraint. Tools can check syntax conventions but cannot establish intent or API compatibility.

## 5.3 · Documentation

**V3-5.3-a** · Parts 1–4 · Use a first-statement string in each scope. Inspect `__doc__` or help. Comments explain implementation to readers but do not supply these runtime strings.

**V3-5.3-b** · Parts 5–7 · Keep an imperative summary, separate details with a blank line, document inputs, outcome and when the exception escapes. Stale guidance can lead callers to omit required handling.

## 5.4 · Tool decisions

**V3-5.4-a** · Parts 1–4 · Use the W7 commands with F401 and F841 or corresponding Pylint names. Distinguish static inspection, lint diagnostics, a Black or Ruff format preview, isort or import rules, and a checker for type compatibility. Preserve the original during preview.

**V3-5.4-b** · Parts 5–8 · Delete the unused local after checking effects. Prove registration is required and narrow any exception to that diagnostic, e.g. `# noqa: F401` or `# pylint: disable=unused-import`. Contrast a bounded disable and re-enable with a project override. Review a fix diff and retest.

## 5.5 · Coverage

**V3-5.5-a** · Parts 1–2 · Executed lines and transitions can be compared with possible paths. Unreachable text can mislead maintainers and may be optimized away, so a runtime report alone cannot establish its absence.

**V3-5.5-b** · Parts 3–5 · Exercise zero for empty and a negative value for ValueError. Inspect the unreachable legacy return against the contract and remove or repair it. Coverage alone cannot establish assertion quality.

## 6.1 · Network models

**V3-6.1-a** · Parts 1–3 · Identify https, catalog.invalid, 8443, /books/7, view=short and cover. A domain can resolve to addresses. A URL supplies location information, while a URI such as a URN can name a resource without a retrieval endpoint.

**V3-6.1-b** · Parts 4–6 · Show a client request and server response. TCP supplies ordered stream bytes requiring framing and possibly several reads. UDP preserves datagrams but permits loss or reordering. Include an expiration or recovery policy.

## 6.2 · HTTP messages

**V3-6.2-a** · Parts 1–5 · Map GET, POST, PUT, PATCH and DELETE to the stated contract. Distinguish interim, success, redirect, client and server error. Contrast text framing, multiplexed binary HTTP/2 streams and HTTP/3 over QUIC. Status intent is stable across these versions.

**V3-6.2-b** · Parts 6–7 · Prepare only. Inspect method and media type, separate transport failure from status checks, skip reading a representation on 204, and handle decoding failure separately. Distinguish urllib response bytes from Requests response attributes and json method.

## 6.3 · Resource clients

**V3-6.3-a** · Parts 1–3 · Separate client display from server resource state. Identify URI, method, JSON and response metadata. Show complete per-request context, explicit freshness rules and a layer that can mediate without changing client semantics.

**V3-6.3-b** · Parts 4–7 · Follow the returned resource path on valid creation. Verify the representation before use, then inspect replacement and deletion statuses. Halt dependent operations on incomplete creation, decoding or unsuccessful updates. Keep a call log proving no further dependent request occurred.

## 6.4 · Database work

**V3-6.4-a** · Parts 1–4 · Use sqlite3.connect with :memory:, create a cursor and table with a primary key, and close in finally or a closing context. The transaction context alone does not close the database.

**V3-6.4-b** · Parts 5–8 · Use executemany for inserts, execute for parameterized SELECT, UPDATE and DELETE, fetchone for a chosen key and fetchall with ORDER BY for survivors. Compare actual codes and counts.

**V3-6.4-c** · Parts 9–10 · Check affected rows, explicitly fail on missing destination and roll back. Compare each balance and destination presence with the initial snapshot. On success check both deltas and total. Bind all data and choose sort identifiers from approved statements.

## 6.5 · Structured events

**V3-6.5-a** · Parts 1–5 · Use DEBUG for detail, INFO for routine success, WARNING for a recoverable concern, ERROR for an operation failure and CRITICAL for a severe system problem. Implement emit and format using record.name, getMessage(), levelname and an explicit job attribute.

**V3-6.5-b** · Parts 6–7 · A propagating record bypasses the parent logger threshold but the handler excludes INFO initially. The lower threshold allows it and the shared handler on both loggers can duplicate output.

**V3-6.5-c** · Parts 8–10 · Bind job before the call, attach event and outcome, add level before JSONRenderer, and verify parsed fields. Carry only an opaque identifier in routine events. Use restricted exception logging with reviewed, redacted traceback fields for diagnosis.

## 7.1 · Change history

**V3-7.1-a** · Parts 1–3 · Frequent integration on trunk needs quick checks. Short feature branches support focused reviews. A release branch can isolate maintenance, but long-lived divergence increases merge and backport costs.

**V3-7.1-b** · Parts 4–6 · Replaying T and U on S creates new commit identities. U alone needs T’s contract. Review dependencies, coordinate shared history and connect reviewed tags with artifacts, tests and data compatibility evidence.

**V3-7.1-c** · Parts 7–8 · Use a default-off release flag. Verify current and enabled behavior, name an owner, monitor the rollout and set a removal condition to prevent old branches accumulating in the code.

## 7.2 · Risk communication

**V3-7.2-a** · Parts 1–2 · The provider’s contract is a dependency, the expected format an assumption, incorrect parsing a risk and unavailable confirmation a blocker for approval. Track evidence, accountable owner and review date.

**V3-7.2-b** · Parts 3–5 · Require context, alternatives, assumptions, changed behavior, chosen option and consequences. Staff need impact and next action. Maintainers need interface, evidence and rollback detail.

**V3-7.2-c** · Parts 6–7 · Escalate to the responsible service or release owner with options, blocked work and deadline. State a safe interim action and assign follow-up so downstream teams avoid incompatible changes.

## 7.3 · Assisted review

**V3-7.3-a** · Parts 1–3 · Use retrieval to locate sources before granting edit power. A model can suggest patterns but stale indexes, dynamic calls and missing files limit completeness. Agent actions need stronger controls than suggested text.

**V3-7.3-b** · Parts 4–6 · Specify the synthetic scope, version, read-only first pass, citations to definitions and callers, preserved Boolean contract, independent failures, narrow diff and stop point. Check label and any additional claimed edges directly.

**V3-7.3-c** · Parts 7–10 · Trace missing keys and exact Boolean checks. Include 3 minutes of drafting and 17 of verification plus 12 of correction for 32 minutes versus 24 manual. After verification only 12 minutes of correction remain versus a fresh 24-minute patch. The proposal returns a nonempty list even for a failed check. Its truth value can incorrectly authorize review. Require an actual bool and all required keys. Assess maintenance and defect risk as well as time. Require permission before writes, execution outside the approved fixture, integration or release.

## 7.4 · Accountability

**V3-7.4-a** · Parts 1–2 · Question API existence, package trust and behavior, unsafe defaults, ownership and reuse permission. Logs can contain confidential details and credentials. Reject unnecessary disclosure.

**V3-7.4-b** · Parts 3–5 · Check claims against versioned documentation and source, derive counterexamples independently, test callers and inspect the diff. Add provenance, dependency, failure-mode and authorization reviews for the higher-risk change.

**V3-7.4-c** · Parts 6–9 · Use approved tools and synthetic inputs only. Document exclusions, source and rights, evidence, reviewer, maintainer signoff before integration and release owner signoff before deployment. Humans retain responsibility for correctness, security, licensing and consequences.
