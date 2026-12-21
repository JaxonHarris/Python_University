# PCPP1-A · Private grading guide

Hold until the entire paper is submitted. Grade by item ID. Ignore case, spaces, commas and selection order. Reject duplicate or extra letters. One point for the exact set, zero for a blank or mismatch. Record 100 times correct divided by 45 as the course percentage. Compare the unrounded result to 90% (41 correct). A repeat of this form counts only once toward the three distinct forms. This is a study measure. Official section weights and exam scoring differ.

### PCPP1-A-01 · Distance from capacity

**C** · Objective 1.1 · str uses the signed delta. The implicit special method for abs is looked up on Shelf. The explicit attribute call sees the instance lambda.

### PCPP1-A-02 · A counted call

**A** · Objective 1.2 · Both names reference the same callable object. The calls share a counter, and keyword arguments pass through to the original function.

### PCPP1-A-03 · Two class decorators

**D** · Objective 1.2 · The inner B decoration runs first. S prefixes the result. The subclass inherits the final value without running either decorator again.

### PCPP1-A-04 · Constructor dispatch

**BD** · Objective 1.3 · Inherited class methods bind to the calling class, even through an instance. The static method receives just text, and the override uppercases it.

### PCPP1-A-05 · Lookup precedence

**B** · Objective 1.4 · A descriptor defining deletion is a data descriptor. Its getter wins over the instance entry, which remains directly visible in vars.

### PCPP1-A-06 · A property deleter

**C** · Objective 1.4 · Deleting through the instance invokes the registered deleter. Resetting the backing field leaves the class property in place.

### PCPP1-A-07 · Extending a collection

**A** · Objective 1.5 · The inherited list constructor consumes the initial iterable directly. Only the explicit append uses the override, and ordinary list slicing produces a list.

### PCPP1-A-08 · Independent contracts

**AD** · Objective 2.1 · Desk still has abstract write. Local overrides that name, satisfying ABC checks, but an extra positional argument to its bound method still fails.

### PCPP1-A-09 · Namespace inspection

**D** · Objective 2.2 · Class creation selects the compatible metaclass from Base. The new namespace lacks rank even though ordinary lookup later finds Base.rank.

### PCPP1-A-10 · Translating a parse failure

**C** · Objective 2.3 · The active ValueError is both context and explicit cause. Explicit chaining sets the context suppression flag for traceback display.

### PCPP1-A-11 · A diagnostic note

**A** · Objective 2.3 · Bare raise preserves the exception object. Adding a note appends diagnostic information separately from its message.

### PCPP1-A-12 · Routing a group

**B** · Objective 2.4 · The inner handler receives both ValueError leaves. The unhandled KeyError remains in a group that reaches the outer handler.

### PCPP1-A-13 · Nested aliases

**B** · Objective 3.1 · One deepcopy operation remembers previously copied objects. Both new positions share one new list and the original remains unchanged.

### PCPP1-A-14 · A trusted shelf

**D** · Objective 3.2 · With writeback disabled, mutating the decoded object does not mark the key for writing. Assigning it back explicitly stores the update.

### PCPP1-A-15 · Quoted fields

**C** · Objective 3.3 · CSV quoting protects the comma. The default reader supplies strings, retaining both the leading zero and the textual count.

### PCPP1-A-16 · A record in transit

**AC** · Objective 3.3 · A JSON array decodes to a list, so the tags no longer compare equal to the original tuple. The null and Boolean values decode to None and False.

### PCPP1-A-17 · A catalog vocabulary

**D** · Objective 3.3 · The default namespace qualifies both b elements. The attribute id is unqualified. The prefix in the search mapping can differ from the source notation.

### PCPP1-A-18 · Annotations at a boundary

**B** · Objective 3.4 · The annotations describe intended types without converting or enforcing them. Multiplying the string repeats it.

### PCPP1-A-19 · Field configuration

**BD** · Objective 3.5 · Keyword-only initialization disallows the positional form. Metadata is available for inspection and has no built-in range enforcement.

### PCPP1-A-20 · A derived value

**A** · Objective 3.5 · The generated initializer excludes free. The post-init hook sets its slot explicitly. This slotted class has no instance dictionary.

### PCPP1-A-21 · Leaving a block

**C** · Objective 3.6 · The exit result suppresses this ValueError. The earlier binding still refers to the string returned by entry.

### PCPP1-A-22 · A fixed tag set

**AD** · Objective 4.1 · Duplicates disappear and ordering has no effect on equality or hashing. The union with a new member cannot be the original frozen set.

### PCPP1-A-23 · Group shape

**B** · Objective 4.2 · The prefix group does not capture. Two captures produce tuples and findall supplies an empty string where the optional letter is absent.

### PCPP1-A-24 · Repeating a word

**C** · Objective 4.2 · The backreference matches a second copy of the word. The replacement keeps one capture and count limits the change to the first pair.

### PCPP1-A-25 · Custom field formatting

**D** · Objective 4.3 · The inner expression produces a width of three. The resulting 03d specification reaches Copies.__format__, which appends its own text.

### PCPP1-A-26 · A structured template

**A** · Objective 4.4 · A t-string produces a structured template with evaluated interpolation values. Its processor must implement output-specific escaping.

### PCPP1-A-27 · Reading a proposal

**C** · Objective 5.1 · A proposal category says little about availability. Confirm implementation and behavior in the supported version.

### PCPP1-A-28 · Organizing imports

**BC** · Objective 5.2 · Separate standard imports, then group standard library, third-party and local imports in that order. Localized imports are for specific needs.

### PCPP1-A-29 · A keyword in use

**A** · Objective 5.2 · Changing a public keyword can break callers. Cleaning local names and spacing retains the public contract.

### PCPP1-A-30 · Inspecting a summary

**D** · Objective 5.3 · The assignment is the first statement. A later string literal does not become a docstring, and comments never supply __doc__.

### PCPP1-A-31 · Choosing a tool

**B** · Objective 5.4 · Black's check mode reports whether it would reformat a file without applying changes. The other commands can rewrite source.

### PCPP1-A-32 · One intentional import

**C** · Objective 5.4 · The specific suppression retains unrelated checks and documents an intentional side effect backed by a regression test.

### PCPP1-A-33 · Coverage evidence

**AD** · Objective 5.5 · One input skips the assignment and one executes it. Both comparisons agree on those values, so the threshold itself remains untested.

### PCPP1-A-34 · Network roles

**D** · Objective 6.1 · TCP handles ordered byte delivery but does not preserve message boundaries. A UDP datagram can be lost or reordered.

### PCPP1-A-35 · Retry semantics

**A** · Objective 6.2 · PUT targets a complete replacement or creation at the chosen URI. A repeated increment or ordinary collection POST can apply another change.

### PCPP1-A-36 · Independent requests

**B** · Objective 6.3 · The request includes its processing context. Persistent resource data is compatible with stateless interaction.

### PCPP1-A-37 · Binding a value

**C** · Objective 6.4 · An unquoted placeholder accepts the sole value in the one-element tuple. The named variant would need a key named t.

### PCPP1-A-38 · A failed second step

**D** · Objective 6.4 · The initial insert precedes BEGIN. The failed duplicate insert lets an exception leave the connection context, rolling back the update.

### PCPP1-A-39 · Two handlers

**BC** · Objective 6.5 · The child handler rejects INFO. Propagation hands the record to ancestor handlers without checking ancestor logger thresholds. The parent stops further propagation.

### PCPP1-A-40 · A correlation field

**A** · Objective 6.5 · A dedicated identifier supports correlation while the renderer preserves structured fields. Restricting the field set minimizes disclosure.

### PCPP1-A-41 · Shared history

**D** · Objective 7.1 · A merge of the divergent tips records both parents. Replaying or squashing commits changes the ancestry.

### PCPP1-A-42 · Release readiness

**C** · Objective 7.2 · A failed mandatory check blocks release independently of an expected cost comparison. Ownership and escalation make recovery actionable.

### PCPP1-A-43 · Mapping dependencies

**B** · Objective 7.3 · Read-only scoping limits exposure and allows the engineer to verify inferred edges before approving an edit.

### PCPP1-A-44 · Reviewing a generated fix

**AC** · Objective 7.3 · Version-specific documentation establishes the API contract. Independent regression tests check actual behavior and guard the known boundary.

### PCPP1-A-45 · Release authority

**B** · Objective 7.4 · Testing does not resolve provenance or transfer accountability. The responsible human must follow the approval process.

## Skill review

Record raw section results separately. Require 85% per essential skill using the related practical evidence and fresh equivalent retests. No automatic grade changes.

| Items | Focus | Return to | Fresh check |
|---|---|---|---|
| 01–07 | Object behavior | W1 | Trace method binding, descriptor priority and a new decorator order. |
| 08–12 | Class creation and failures | W2 | Follow another exception group through two handlers. |
| 13–21 | Data and lifetime | W3–5 | Rebuild a record and demonstrate cleanup after a fresh error. |
| 22–26 | Text | W6 | Change a capture group and justify the output boundary. |
| 27–33 | Quality | W7 | Compare a missed branch with unreachable source. |
| 34–40 | Services | W8–9 | Trace a rejected write and the resulting event. |
| 41–45 | Engineering judgment | W10 | Compare a changed dependency and review a new proposal. |
