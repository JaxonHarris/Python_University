# Stage 3 · Show your work

Use these original, open-book checks after the linked workshops. Choose a weak area after reviewing a completed form. Work on one prompt at a time, usually 10–20 minutes or up to 30 minutes for a program. No fixed deadline. Keep Sundays and holidays clear. This is ungraded feedback and cannot replace a timed attempt.

The numbers track the [PCPP1-32-102 syllabus](https://pythoninstitute.org/pcpp1-exam-syllabus) version 1.3, checked December 17, 2026. Each heading gives an objective. Each prompt covers a numbered range within that objective. The linked [practice bank](drills.html) pairs use the same question positions as [forms A, B and C](exam.md). A form samples the objective. Use the prompts below to demonstrate details the form may omit.

## How to respond

Give the prompt ID, prediction, reasoning and an independent check. For code include a small example and a boundary case. For a judgment give the decision, evidence, rejected option and consequence. Check each part of a multi-part request. For feedback share only your own answer and synthetic evidence with your instructor. If any part is missing, review the referenced section and try another example with different inputs.

Use Python 3.12 and fictional library data. For storage use memory or new temporary data only. Work through third-party packages, Python 3.14 syntax, network requests, Git, AI interaction and release decisions on paper. Do not connect to any service, install tools, send messages or alter real repositories.

## Notes for the checks

- **Class behavior.** An instance lookup can fall back to `__getattr__` after normal lookup fails. The second operand of `isinstance(value, Kind)` is itself an object. Its metaclass controls the instance test. An ordinary instance method named `__instancecheck__` on Kind will not customize that test.
- **Data exchange.** A namespace gives an XML name a stable identity across prefix changes. A schema can constrain element order, required fields and permitted values. Parsing well-formed XML alone does not establish those rules.
- **Models.** Decide which conversions are allowed before choosing a validation library. Check a text digit and a Boolean against a strict count contract. Compare creation time and memory on the same accepted inputs. Include nested objects when estimating total storage.
- **Quality tools.** A preview can show the patch a tool would produce. A diagnostic identifies a location and rule. Neither proves that a change preserves behavior. Capture the selected rules, before and after examples and a check of public behavior.
- **Diagnostics.** A stack shows active calls at a point in time. A traceback records the path of an exception. Both can reveal internal details. Keep ordinary events minimal. A restricted diagnostic event may include an approved subset of frame names linked by an opaque operation ID.
- **Governance.** A retrieval system brings selected documents into the prompt. Verify the version, check the claim against source and test a counterexample. A proposed dependency requires independent review of origin, permissions, transitive dependencies and operational support. An assistant cannot authorize its own release.

## 1.1 · Language operations

Study [W1 A–B](objects.md). Review [D3-01](drills.html#D3-01). Timed positions 01.

**V3-1.1-a** · Parts 1–4 · Explain construction, equality, display, absolute value, indexing and a missing attribute on the workshop cart. Explain why a string may satisfy the Code instance test.

**V3-1.1-b** · Parts 5–6 · Extend a queue so adding two compatible queues returns a new one. Show the unsupported-operand path and prove both inputs survive.

## 1.2 · Decorator transformations

Study [W1 C](objects.md). Review [D3-02](drills.html#D3-02), [D3-03](drills.html#D3-03). Timed positions 02, 03.

**V3-1.2-a** · Parts 1–4 · Sketch three ways to track library work. Register a class, wrap a function with a prefix chosen at definition time and construct a callable meter around a function. Identify each input and result.

**V3-1.2-b** · Parts 5–9 · Apply a counting decorator outside a label decorator, then swap them. Expand both spellings into assignments. Preserve metadata, trace two calls and locate the original function.

## 1.3 · Method receivers

Study [W1 B](objects.md). Review [D3-04](drills.html#D3-04). Timed positions 04.

**V3-1.3-a** · Parts 1–2 · Decide which receiver each operation needs to display one loan, validate a code without state and construct a particular loan subtype. Explain access through an instance.

**V3-1.3-b** · Parts 3–6 · Write and call a static validator and an alternate constructor that increments a class counter on successful creation. Trace a newly derived class after its parent creates one object.

## 1.4 · Managed attributes

Study [W1 D](objects.md). Review [D3-05](drills.html#D3-05), [D3-06](drills.html#D3-06). Timed positions 05, 06.

**V3-1.4-a** · Parts 1–4 · Predict reads, writes and deletion with a getter-only descriptor and a descriptor that also sets and deletes. Put a conflicting key in the instance dictionary first.

**V3-1.4-b** · Parts 5–7 · Build a reusable positive-count descriptor for two fields. Show the chosen private names and test a failed assignment, a shadow key and two owners’ instances.

## 1.5 · Built-in extensions

Study [W1 A](objects.md). Review [D3-07](drills.html#D3-07). Timed positions 07.

**V3-1.5-a** · Parts 1–2 · A list of holds needs an extra display method. Identify three operations the subclass gets for free and a reason to prefer composition when every insertion needs validation.

**V3-1.5-b** · Parts 3–4 · Make a list subclass that counts explicit append calls, delegates storage and reports the count. Compare an append with inherited extend.

## 2.1 · Abstract contracts

Study [W2 A](errors.md). Review [D3-08](drills.html#D3-08). Timed positions 08.

**V3-2.1-a** · Parts 1–2 · Define separate abstract contracts for loading and displaying a branch line. Include one shared concrete helper and explain why incomplete implementations should fail early.

**V3-2.1-b** · Parts 3–6 · Combine both contracts, implement just one operation, then complete the second. Demonstrate a bad signature that escapes the construction check and explain the impact on callers.

## 2.2 · Class construction

Study [W2 B](errors.md). Review [D3-09](drills.html#D3-09). Timed positions 09.

**V3-2.2-a** · Parts 1–4 · Construct a catalog subtype dynamically with type. Inspect its name, class, bases and namespace. Explain how the distinction between local and inherited fields supports version checks.

**V3-2.2-b** · Parts 5–6 · Add a metaclass rule that supplies revision 1 only when omitted in a class body. Show how a class method on a base with revision 6 reports values for two subclasses, one explicitly at 8.

## 2.3 · Failure evidence

Study [W2 C](errors.md). Review [D3-10](drills.html#D3-10), [D3-11](drills.html#D3-11). Timed positions 10, 11.

**V3-2.3-a** · Parts 1–4 · Translate a bad shelf number into a domain exception twice, once implicitly and once with an explicit cause. Record types, arguments, context and cause without sensitive payloads.

**V3-2.3-b** · Parts 5–9 · Add a row note to the original, inspect traceback frame names and compare bare reraising with hidden context. Diagnose a cleanup error that obscures the first failure.

## 2.4 · Grouped failures

Study [W2 D](errors.md). Review [D3-12](drills.html#D3-12). Timed positions 12.

**V3-2.4-a** · Parts 1–4 · Three branch reads independently raise ValueError, TypeError and KeyError. Raise them as a group and catch only the conversion error with except*. Trace what escapes.

**V3-2.4-b** · Parts 5–8 · Nest the last two failures inside a branch group. Add synthetic branch notes, handle lookup errors outside the first handler and compare this design with returning a list.

## 3.1 · Copy graphs

Study [W3 A](snapshots.md). Review [D3-13](drills.html#D3-13). Timed positions 13.

**V3-3.1-a** · Parts 1–3 · Draw a mapping with two keys referring to one list and a third key holding an equal, distinct list. Verify all three relationships using equality, identity and id.

**V3-3.1-b** · Parts 4–6 · Copy the mapping once shallowly and once deeply before changing the shared list and rebinding a string field. Predict every view and test the diagram.

## 3.2 · Persistence

Study [W3 B–C](snapshots.md). Review [D3-14](drills.html#D3-14). Timed positions 14.

**V3-3.2-a** · Parts 1–4 · Round-trip a trusted, locally created list with two references to one record using pickle bytes. Explain whether an in-memory round trip persists after process exit and identify a source to reject.

**V3-3.2-b** · Parts 5–7 · On paper trace a new shelf opened with c, an update with w and a check with r. Compare saving two records together with storing a shared list under separate keys.

## 3.3 · Exchange formats

Study [W4 A–C](exchange.md). Review [D3-15](drills.html#D3-15), [D3-16](drills.html#D3-16), [D3-17](drills.html#D3-17). Timed positions 15, 16, 17.

**V3-3.3-a** · Parts 1–4 · Round-trip a title containing a comma and newline plus the code 007 through both CSV interfaces. Name the agreed encoding and which conversions belong at the application boundary.

**V3-3.3-b** · Parts 5–7 · Encode a dictionary of titles, a tuple of counts, a Boolean and a missing value as JSON. Decode and explain every type change and the key restriction.

**V3-3.3-c** · Parts 8–12 · Build a two-book XML catalog with a namespace, code attributes and titles. Find one book and then all, update a title and reparse. Choose formats for a flat export, a nested service and a schema-governed document.

## 3.4 · Type contracts

Study [W5 A](models.md). Review [D3-18](drills.html#D3-18). Timed positions 18.

**V3-3.4-a** · Parts 1–3 · Annotate a local collection, an input parameter and a return value for a function totaling counts from typed rows. Explain what another maintainer can infer.

**V3-3.4-b** · Parts 4–6 · Predict editor help, static diagnostics and runtime behavior if a text count reaches integer addition. Identify a validation point during a team handoff.

## 3.5 · Generated records

Study [W5 B](models.md). Review [D3-19](drills.html#D3-19), [D3-20](drills.html#D3-20). Timed positions 19, 20.

**V3-3.5-a** · Parts 1–5 · Make a keyword-only slotted dataclass with width, metadata for its unit and a derived usable width two units smaller. Reject widths below two. Trace generated construction, display and equality.

**V3-3.5-b** · Parts 6–9 · Freeze the record, then compare it with NamedTuple and a validation model such as Pydantic. Explain mutation, storage and how to decide whether conversion overhead matters.

## 3.6 · Resource lifetime

Study [W5 C–D](models.md). Review [D3-21](drills.html#D3-21). Timed positions 21.

**V3-3.6-a** · Parts 1–5 · Manage a report buffer with AbstractContextManager. Show which object enters the block, what exit receives on failure and what needs cleanup if entry fails halfway.

**V3-3.6-b** · Parts 6–8 · Write the equivalent single-yield manager and trace success, a body error and a failing close. Explain why a release after an unguarded yield can leak.

## 4.1 · Immutable state

Study [W6 A](text.md). Review [D3-22](drills.html#D3-22). Timed positions 22.

**V3-4.1-a** · Parts 1–4 · Choose representations for an unordered collection of unique branch codes, a snapshot of code-to-title bindings and a live read-only view. Explain why each suits its consumer.

**V3-4.1-b** · Parts 5–6 · Compare a frozen dataclass holding a list with a custom record that copies incoming titles into a private tuple and blocks reassignment. Test mutation through the original list.

## 4.2 · Pattern choice

Study [W6 B](text.md) · [L049](../week_17/class_049.html) · [L050](../week_17/class_050.html) · [L051](../week_17/class_051.html). Review [D3-23](drills.html#D3-23), [D3-24](drills.html#D3-24). Timed positions 23, 24.

**V3-4.2-a** · Parts 1–5 · Use the compiled workshop pattern on `See BK-07 CD-12`. Compare match, search, findall and finditer, then replace the codes with X and split the result into words.

**V3-4.2-b** · Parts 6–8 · Return only two-digit suffixes for complete BK or CD tokens. Show how to get named values and positions instead. Include a token with an extra trailing digit.

## 4.3 · Display formatting

Study [W6 C](text.md). Review [D3-25](drills.html#D3-25). Timed positions 25.

**V3-4.3-a** · Parts 1–5 · Format count 6 as three digits with a nested width, show the debug form and add a custom stock specification. Compare evaluation with str.format, percent formatting and dollar templates.

**V3-4.3-b** · Parts 6–8 · Compare disassemblies and plan a fair timing trial for equivalent quantity labels. Predict the errors from an unknown width variable and from an invalid integer presentation code.

## 4.4 · Output boundaries

Study [W6 D](text.md). Review [D3-26](drills.html#D3-26). Timed positions 26.

**V3-4.4-a** · Parts 1–2 · An editor proposes evaluating an incoming title as a Python expression and then inserting the result into a page. Identify two distinct hazards without executing it.

**V3-4.4-b** · Parts 3–6 · Compare dollar substitution with a Python 3.14 t-string on paper. Show how a trusted layout should handle the same title for HTML text, JSON and a SQL value.

## 5.1 · Design proposals

Study [W7 A](quality.md). Review [D3-27](drills.html#D3-27). Timed positions 27.

**V3-5.1-a** · Parts 1–3 · Explain how a proposal about the language might advance through review. Use PEP 1 to distinguish a standards proposal from guidance and name evidence needed before depending on it.

**V3-5.1-b** · Parts 4–7 · A function silently hides a catalog failure. Use import this or the workshop discussion to explain a design change. Assign style and documentation questions to the right PEPs.

## 5.2 · Style review

Study [W7 A–B](quality.md). Review [D3-28](drills.html#D3-28), [D3-29](drills.html#D3-29). Timed positions 28, 29.

**V3-5.2-a** · Parts 1–6 · Rework the workshop sample as a UTF-8 module with grouped imports and a long multiline call. Justify indentation, wrapping, blank lines, spaces, quote choices and a trailing comma.

**V3-5.2-b** · Parts 7–11 · Review a patch introducing `Book_count` as a function, `if value == None` and a comment repeating the assignment. Supply a block comment and an inline comment worth keeping. Explain what tools miss.

## 5.3 · Documentation

Study [W7 B](quality.md). Review [D3-30](drills.html#D3-30). Timed positions 30.

**V3-5.3-a** · Parts 1–4 · Document a module, class, public method and helper function in a small catalog example. Show how to inspect the result and describe what happens to ordinary comments.

**V3-5.3-b** · Parts 5–7 · Convert a one-line summary into documentation for a lookup that now raises KeyError. Describe the maintenance cost if the documentation still promises None.

## 5.4 · Tool decisions

Study [W7 C](quality.md). Review [D3-31](drills.html#D3-31), [D3-32](drills.html#D3-32). Timed positions 31, 32.

**V3-5.4-a** · Parts 1–4 · Prepare a paper tool run for the workshop review sample. Select unused imports and unused variables in Flake8, Pylint and Ruff, preview formatting and import sorting, then identify a separate type check.

**V3-5.4-b** · Parts 5–8 · Choose actions for an unused local and an import whose registration effect is required. Contrast a suggested fix, line exception, scoped suppression and shared configuration.

## 5.5 · Coverage

Study [W7 D](quality.md). Review [D3-33](drills.html#D3-33). Timed positions 33.

**V3-5.5-a** · Parts 1–2 · Explain how an execution tracer can collect statement and branch data. Identify why a legacy return below another return in the same block is a maintenance risk.

**V3-5.5-b** · Parts 3–5 · Use W7 route with positive inputs only. Identify missing behaviors, add distinguishing cases and decide what to do with the final return.

## 6.1 · Network models

Study [W8 A–B](client.md). Review [D3-34](drills.html#D3-34). Timed positions 34.

**V3-6.1-a** · Parts 1–3 · Annotate the workshop URL, including port, name, path, query and fragment. Distinguish a network address from a domain, and give an identifier that need not locate a server.

**V3-6.1-b** · Parts 4–6 · Draw a client and service exchanging two updates. Compare TCP reads with UDP deliveries and explain what a Python receiver must handle in each case.

## 6.2 · HTTP messages

Study [W8 B–D](client.md) · [L058](../week_20/class_058.html). Review [D3-35](drills.html#D3-35). Timed positions 35.

**V3-6.2-a** · Parts 1–5 · Choose a method for reading, creating, replacing, editing one field and removing. Classify 100, 201, 301, 404 and 503, then compare framing under HTTP/1.1, HTTP/2 and HTTP/3.

**V3-6.2-b** · Parts 6–7 · Prepare a local urllib request and inspect a simulated HTTPStatus response. On paper adapt the Requests example to a replacement. Mark method, headers, body and handling for timeout, 204 and malformed JSON.

## 6.3 · Resource clients

Study [W8 B–D](client.md). Review [D3-36](drills.html#D3-36). Timed positions 36.

**V3-6.3-a** · Parts 1–3 · Sketch an intermediary between a library client and catalog service. Locate the resource, endpoint and representation. Explain separation, uniform operations, caching and stateless handling.

**V3-6.3-b** · Parts 4–7 · Run a create, read, replace and delete sequence against the injected W8 transport. Test a missing Location, a malformed success and a rejected write. Record which operation must stop in each case.

## 6.4 · Database work

Study [W9 A–B](storage.md). Review [D3-37](drills.html#D3-37), [D3-38](drills.html#D3-38). Timed positions 37, 38.

**V3-6.4-a** · Parts 1–4 · Explain the relation between a Python connection, cursor and table. Create an in-memory branch table with a unique code and integer count. Ensure the connection closes on failure.

**V3-6.4-b** · Parts 5–8 · Insert three branches in one batch, including a quoted code. Fetch a single branch, change a count, delete a different branch and list survivors in a predictable order.

**V3-6.4-c** · Parts 9–10 · Transfer a copy to a nonexistent branch and then repeat with a valid destination. Give evidence for transaction safety and distinguish value binding from ordering by a chosen column.

## 6.5 · Structured events

Study [W9 C–D](storage.md) · [L060](../week_20/class_060.html). Review [D3-39](drills.html#D3-39), [D3-40](drills.html#D3-40). Timed positions 39, 40.

**V3-6.5-a** · Parts 1–5 · Design a logger, memory handler and JSON formatter for one transfer. Explain five severity choices and show how the formatter obtains source, message, severity and job.

**V3-6.5-b** · Parts 6–7 · Trace a child INFO event past a parent set to ERROR with a WARNING handler. Assume the child explicitly accepts INFO. Predict the change if the handler accepts INFO and is attached twice along the path.

**V3-6.5-c** · Parts 8–10 · On paper bind a synthetic job to the W9 structlog pipeline. Draw the JSON fields and explain how to isolate diagnostic stacks while correlating events.

## 7.1 · Change history

Study [W10 C](review.md) · [L061](../week_21/class_061.html). Review [D3-41](drills.html#D3-41). Timed positions 41.

**V3-7.1-a** · Parts 1–3 · Choose integration strategies for a team delivering frequent small updates and maintaining an older release. Explain the review and divergence costs of each branch lifetime.

**V3-7.1-b** · Parts 4–6 · Draw the W10 history before and after rebasing private work. Compare taking only the test commit. Plan release and rollback evidence.

**V3-7.1-c** · Parts 7–8 · A search feature is integrated before launch. Plan both flag states, ownership and cleanup. Explain how the plan affects future reviewers.

## 7.2 · Risk communication

Study [W10 C](review.md) · [L062](../week_21/class_062.html). Review [D3-42](drills.html#D3-42). Timed positions 42.

**V3-7.2-a** · Parts 1–2 · An import depends on an unconfirmed upstream date format. Distinguish the dependency, assumption, risk and actual blocker. Decide when to revisit each.

**V3-7.2-b** · Parts 3–5 · Write a decision record comparing delaying the import with a reversible adapter. Draft separate updates for desk staff and maintainers.

**V3-7.2-c** · Parts 6–7 · The team cannot resolve the format by the review deadline. Write an escalation with a decision owner and the next update time. Explain how this protects coordination.

## 7.3 · Assisted review

Study [W10 A–C](review.md) · [L063](../week_21/class_063.html). Review [D3-43](drills.html#D3-43), [D3-44](drills.html#D3-44). Timed positions 43, 44.

**V3-7.3-a** · Parts 1–3 · Compare a read-only retrieval assistant, a patch-generating assistant and an editing agent for discovering callers of the workshop gate. Choose a mode and state where evidence can be incomplete.

**V3-7.3-b** · Parts 4–6 · Draft a staged prompt to map dependencies, diagnose the supplied model patch, generate breaking cases and propose a small refactor. Check the alleged callers against the listing.

**V3-7.3-c** · Parts 7–10 · Evaluate the proposal against the existing interface. Estimate effort including correction, compare quality risks and mark where human approval is needed.

## 7.4 · Accountability

Study [W10 A–C](review.md) · [L063](../week_21/class_063.html). Review [D3-45](drills.html#D3-45). Timed positions 45.

**V3-7.4-a** · Parts 1–2 · A model proposes an undocumented helper and asks for production logs. Inventory correctness, dependency, implementation, rights and disclosure risks.

**V3-7.4-b** · Parts 3–5 · Prepare an independent validation plan for the gate patch and a stricter one for a new dependency affecting access decisions.

**V3-7.4-c** · Parts 6–9 · Write an approval record for a fictional team whose policy bans external tools for proprietary code. Assign responsibility for input selection, review, commit and deployment.
