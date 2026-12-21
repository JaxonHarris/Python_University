# PCPP1-C · Private grading guide

Hold until the entire paper is submitted. Grade by item ID. Ignore case, spaces, commas and selection order. Reject duplicate or extra letters. One point for the exact set, zero for a blank or mismatch. Record 100 times correct divided by 45 as the course percentage. Compare the unrounded result to 90% (41 correct). A repeat of this form counts only once toward the three distinct forms. This is a study measure. Official section weights and exam scoring differ.

### PCPP1-C-01 · Comparing specimens

**A** · Objective 1.1 · When neither side implements equality for the pair, == falls back to identity. Only the second pair shares identity.

### PCPP1-C-02 · A public label

**C** · Objective 1.2 · wraps copies the original name to the wrapper. Calling __wrapped__ directly bypasses the brackets.

### PCPP1-C-03 · A growing border

**D** · Objective 1.2 · The closure retains the original list, including the append. Rebinding the outer name leaves that list intact.

### PCPP1-C-04 · A bound factory

**AB** · Objective 1.3 · A class method binds the runtime class even on instance access. Oak inherits from Seed, so isinstance(tree, Seed) succeeds.

### PCPP1-C-05 · Deleting a reading

**B** · Objective 1.4 · Defining __delete__ makes Reading a data descriptor. Deletion removes raw and the descriptor still wins over the instance entry.

### PCPP1-C-06 · Shadowing a method

**D** · Objective 1.4 · A regular method is a non-data descriptor. The instance function wins on g, while class lookup still exposes the original function.

### PCPP1-C-07 · Building a tag

**B** · Objective 1.5 · __new__ sets the immutable value. The inherited str.lower returns a regular str in Python 3.12.

### PCPP1-C-08 · A shared procedure

**A** · Objective 2.1 · An abstract method can supply a body. Walk implements the method and explicitly reuses that body.

### PCPP1-C-09 · A class namespace

**C** · Objective 2.2 · Meta processes both declarations. Inherited attributes are accessible on Mint but absent from its local class body namespace.

### PCPP1-C-10 · Following a failure

**B** · Objective 2.3 · The traceback starts with the outer call site. The next Python frame is scan, which called the built-in conversion.

### PCPP1-C-11 · Translating a bad label

**CD** · Objective 2.3 · The handled error becomes both the implicit context and explicit cause. Its note stays with it and is separate from the outer message.

### PCPP1-C-12 · Partitioning errors

**A** · Objective 2.4 · Both KeyError and IndexError derive from LookupError. The remaining exceptions keep their order, starting with TypeError.

### PCPP1-C-13 · A circular collection

**D** · Objective 3.1 · The shallow copy points back to beds. Deep copying memoizes the new list and closes the cycle on that copy.

### PCPP1-C-14 · A plant register

**B** · Objective 3.2 · The default shelf returns a deserialized list. Only assigning the changed value to the shelf records the update here.

### PCPP1-C-15 · Two delimiters

**A** · Objective 3.3 · Quotes protect the interior semicolon and are removed by the reader. The default conversion keeps numeric text as a string.

### PCPP1-C-16 · A broken payload

**C** · Objective 3.3 · The trailing comma is invalid JSON. JSONDecodeError derives from ValueError and line numbers begin at one.

### PCPP1-C-17 · Reading mixed content

**B** · Objective 3.3 · Text before the first child belongs to the parent. Following text is the child's tail. itertext walks all three segments in order.

### PCPP1-C-18 · A nullable input

**CD** · Objective 3.4 · The annotation allows None but supplies no default. A checker can report the integer while Python performs no automatic enforcement.

### PCPP1-C-19 · Sharing a default

**A** · Objective 3.5 · The factory runs only for omitted arguments. The explicit list passed to b still belongs to a as well.

### PCPP1-C-20 · Frozen containers

**BD** · Objective 3.5 · Frozen fields prevent rebinding. Their list remains mutable through both operations and prevents successful hashing.

### PCPP1-C-21 · A failed entrance

**D** · Objective 3.6 · An exception from __enter__ bypasses that manager's __exit__ and the body. The surrounding handler receives it.

### PCPP1-C-22 · An index key

**C** · Objective 4.1 · The tuple needs hashable components. A string and a frozenset of strings both qualify.

### PCPP1-C-23 · Two identical labels

**A** · Objective 4.2 · The named backreference must repeat the captured text exactly and fullmatch consumes the entire label.

### PCPP1-C-24 · Limiting a match

**D** · Objective 4.2 · The lazy quantifier stops at the earliest closing bracket that works. The greedy one consumes through the last bracket.

### PCPP1-C-25 · A format hook

**B** · Objective 4.3 · The first field passes the spec to Label. The explicit string conversion in the second field applies the fill and alignment to ivy.

### PCPP1-C-26 · Template processing

**AC** · Objective 4.4 · Expressions run at template creation. The resulting structure separates text from values so the renderer can apply appropriate escaping.

### PCPP1-C-27 · A failed import

**C** · Objective 5.1 · A broad silent fallback hides unexpected defects. Catch expected failures deliberately and expose other failures to the caller.

### PCPP1-C-28 · Default arguments

**A** · Objective 5.2 · An annotated default uses spaces around the equals sign. An ordinary unannotated default omits them.

### PCPP1-C-29 · Naming a module

**BC** · Objective 5.2 · Class names conventionally use CapWords and module constants use uppercase with underscores. Modules and functions normally use lowercase.

### PCPP1-C-30 · Documenting a helper

**D** · Objective 5.3 · A summary suitable for indexing comes first. A blank line separates the elaboration and the closing delimiter stands alone.

### PCPP1-C-31 · One deliberate exception

**A** · Objective 5.4 · The code-specific noqa comment targets Ruff F401 on this line. A bare noqa suppresses other findings too.

### PCPP1-C-32 · Separating checks

**C** · Objective 5.4 · A type checker can compare argument and parameter types statically. Formatting and coverage target different properties.

### PCPP1-C-33 · A missing path

**B** · Objective 5.5 · Zero takes the false edge directly to return. Statement coverage alone cannot distinguish this from executing the increment.

### PCPP1-C-34 · Splitting a message

**CD** · Objective 6.1 · TCP supplies an ordered byte stream. The protocol must frame messages because read boundaries can split or combine writes.

### PCPP1-C-35 · A protocol upgrade

**B** · Objective 6.2 · HTTP/2 multiplexes framed streams over TCP. HTTP/3 uses QUIC and HTTP/1.x lacks this stream framing.

### PCPP1-C-36 · Finding a new plant

**A** · Objective 6.3 · Location on a 201 response can identify the new resource even when no representation accompanies the response.

### PCPP1-C-37 · A batch insert

**D** · Objective 6.4 · Each parameter tuple inserts a row. The filter matches two rows with values 2 and 4.

### PCPP1-C-38 · A rejected batch

**C** · Objective 6.4 · The duplicate raises inside the connection context, rolling back the second tag. The earlier committed row survives.

### PCPP1-C-39 · Filtering a record

**B** · Objective 6.5 · The logger accepts WARNING. The DEBUG handler accepts that level, while ERROR is a higher threshold.

### PCPP1-C-40 · Tracing a request

**AD** · Objective 6.5 · A nonpersonal identifier follows the operation across events. Clearing scoped context avoids accidental reuse in later operations.

### PCPP1-C-41 · An unfinished feature

**C** · Objective 7.1 · A release flag separates integration from exposure. Testing enabled and disabled behavior guards both paths.

### PCPP1-C-42 · An escalation threshold

**D** · Objective 7.2 · The observed risk meets the agreed threshold already. A pause preserves options while the owner evaluates the evidence.

### PCPP1-C-43 · Scoping generated tests

**A** · Objective 7.3 · The prompt names boundary cases and an independent contract, supplies synthetic context and limits the artifact to tests.

### PCPP1-C-44 · Reviewing an oracle

**BD** · Objective 7.3 · Independent expectations break the circular check. A controlled mutation shows whether the test can detect a plausible defect.

### PCPP1-C-45 · A contribution record

**B** · Objective 7.4 · Correctness checks cannot establish provenance. The named reviewer must resolve the source and permissions issue or exclude the snippet.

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
