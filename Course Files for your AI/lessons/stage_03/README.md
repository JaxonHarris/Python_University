# Stage 3 · Professional workshops

Use these exercises after [Pack 16](../week_16/README.md). They supplement the numbered classes and have no separate calendar deadline. Split the blocks across study sessions. Keep Sundays clear. Follow each workshop’s prerequisite. Budget 90 minutes each for W3, W4 and W10 and 110 minutes each for W1, W2 and W5–9, including the transfer exercise. Predict before running each example and keep test evidence for review.

| Workshop | Runtime | Main question |
|---|---|---|
| [1 · Who receives the operation?](objects.md) | Python 3.9+ | How do methods, decorators and descriptors determine behavior? |
| [2 · Contracts and failure reports](errors.md) | Python 3.11+ | How do you report several failures without losing their causes? |
| [3 · What survives a snapshot?](snapshots.md) | Python 3.9+ | Which references survive copying and persistence? |
| [4 · One catalog, three formats](exchange.md) | Python 3.9+ | What changes in a CSV, JSON or XML round trip? |
| [5 · Typed records and reliable cleanup](models.md) | Python 3.11+ | How do records enforce rules and managers release resources? |
| [6 · From catalog text to a display](text.md) | Python 3.11+ | Which output rules belong to the layout and which belong to the data? |
| [7 · Review a maintenance patch](quality.md) | Python 3.9+ | How do you distinguish a warning from an unreachable path? |
| [8 · Follow a book through an API](client.md) | Python 3.9+ | How does an offline client decide what to do next? |
| [9 · Transactions and event records](storage.md) | Python 3.9+ | What survives a failed transfer? |
| [10 · Audit a generated patch](review.md) | Python 3.9+ | After the Pack 21 quiz, check an AI proposal against its callers. |

## Cumulative midterm

Take [S3-M1](midterm.html) after Workshops 1 and 2 and the Pack 17 lab and quiz. Allow 45 minutes for 12 closed-book questions on Packs 1–17 and those two workshops. Submit the saved responses together for manual review. No separate deadline is assigned.

## Practice map

Use the [subpoint checks](verification.md) for short, open-book demonstrations of the skills within each objective.

Use the [90 open-book practice exercises](drills.html) to revisit a workshop. Filter by section and switch rounds to get a fresh prompt for each timed item.

The objective numbers follow the [PCPP1-32-102 syllabus](https://pythoninstitute.org/pcpp1-exam-syllabus), reviewed Dec 17, 2026. These are original course exercises. The map shows where to practice each topic. Mastery requires separate assessment.

| Objective | Study | Evidence to submit |
|---|---|---|
| 1.1 | W1 A–B | Trace indexing, numeric behavior and custom membership. Implement crate operations. |
| 1.2 | [Pack 15](../week_15/README.md), W1 C | Compare both decorator orders and test a callable wrapper and class registration. |
| 1.3 | W1 B | Demonstrate a subclass factory and a static code check. |
| 1.4 | W1 D | Test both lookup paths, deletion, independent storage and a computed property. |
| 1.5 | W1 A | Extend a list and justify which inherited behaviors remain. |
| 2.1 | [Pack 14](../week_14/README.md), W2 A | Combine two abstract contracts and diagnose an incomplete class. |
| 2.2 | [Pack 16](../week_16/README.md), W2 B | Inspect a namespace and explain class-specific revisions. |
| 2.3 | W2 C | Compare explicit, implicit and hidden chains using notes and traceback evidence. |
| 2.4 | W2 D | Predict which grouped failures reach each handler and verify the result. |
| 3.1 | W3 A | Draw shared references and test mutations in both directions. |
| 3.2 | W3 B–C | Verify a trusted byte round trip and reopen a temporary shelf. |
| 3.3 | W4 A–C | Compare three formats on the same records, including punctuation and numeric types. |
| 3.4 | W5 A | Annotate a function and distinguish static advice from runtime behavior. |
| 3.5 | W5 B | Validate a slotted frozen record and justify a modeling choice. |
| 3.6 | W5 C–D | Test both manager designs on success and failure. |
| 4.1 | W6 A | Compare a live proxy with immutable fields and nested mutable state. |
| 4.2 | [Pack 17](../week_17/README.md), W6 B | Change capture groups and verify token boundaries. |
| 4.3 | W6 C | Trace evaluation, custom formatting, bytecode and errors. |
| 4.4 | W6 D | Compare dollar templates with Python 3.14 t-strings on paper and test escaping. |
| 5.1 | W7 A | Read PEP status and apply design guidance to an error case. |
| 5.2 | W7 A–B | Refactor a module while preserving keyword compatibility. |
| 5.3 | W7 B | Inspect and maintain documentation for public objects. |
| 5.4 | W7 C | Select rules and justify a fix or narrowly scoped exception. |
| 5.5 | W7 D, [Pack 19](../week_19/README.md) | Compare missing tests with unreachable statements. |
| 6.1 | W8 A–B | Parse a URL and compare stream and datagram behavior. |
| 6.2 | W8 A–D | Identify HTTP operations, versions and status handling. |
| 6.3 | W8 B–D | Follow an offline CRUD sequence and stop on invalid responses. |
| 6.4 | W9 A–B | Bind SQL values and verify both balances after rollback. |
| 6.5 | [Pack 20](../week_20/README.md), W9 C–D | Check JSON event fields, context and propagation. |
| 7.1 | [Pack 21](../week_21/README.md), W10 C | Compare branching, release flags, rollback and backport dependencies. |
| 7.2 | Pack 21 L062, W10 C | Record trade-offs and send no real updates during the simulation. |
| 7.3 | Pack 21 L063, W10 A–C | Audit a generated fix using source evidence, costs and independent cases. |
| 7.4 | W10 B–C | Define permissions, provenance checks and accountable decision owners. |

Requests and structlog examples are paper comparisons. The tested exercises use the standard library. After W10 complete the [circulation service portfolio](project.md). See the [professional practice exams](exam.md) for available timed forms. Follow the [course policies](../../POLICIES.md) for mastery and reassessment.
