# PCAP-A · Private grading guide

Hold until the entire paper is submitted. Grade by item ID. Ignore case, spaces, commas and selection order. Reject duplicate or extra letters. One point for the exact set, zero for a blank or mismatch. Record 100 times correct divided by 42 as the course percentage. Compare the unrounded result to 90% (38 correct). A repeat of this form counts only once toward the three distinct forms. This is a study measure. Official section weights and exam scoring differ.

### PCAP-A-01 · Import names

**C** · Objective 1.1.1 · The from import binds down. The other import binds m, whose original attribute is floor.

### PCAP-A-02 · Inspect a module

**AD** · Objective 1.1.2 · A source module's file identifies its origin. sys.path shows search locations. dir on a string describes the string, while argv holds program arguments.

### PCAP-A-03 · Two imports

**B** · Objective 1.2.1 · The first import runs the top level under the name shelf. The second normally reuses the module in sys.modules.

### PCAP-A-04 · Package context

**D** · Objective 1.2.2 · One dot identifies the current package. Two dots refer to its parent, shelf.

### PCAP-A-05 · Dependency list

**A** · Objective 1.3.1 · The -r option requests a list of requirements. Without it, install does not interpret the argument as a requirements list.

### PCAP-A-06 · Error details

**C** · Objective 2.1.1 · The argument tuple contains two entries and the second is 7.

### PCAP-A-07 · Control flow

**B** · Objective 2.1.2 · Conversion succeeds even though the number is zero. Normal completion enters else and cleanup follows.

### PCAP-A-08 · Exception families

**BD** · Objective 2.1.3 · FileNotFoundError descends from OSError, which descends from Exception.

### PCAP-A-09 · Propagation

**D** · Objective 2.1.4 · A bare raise in the active handler propagates the same ValueError to the outer handler.

### PCAP-A-10 · A custom failure

**A** · Objective 2.2.1 · The base initializer receives one formatted message. The subclass is still a ValueError.

### PCAP-A-11 · Encoded size

**C** · Objective 3.1.1 · There are four code points. The last has decimal value 233 and contributes two UTF-8 bytes.

### PCAP-A-12 · Text comparison

**B** · Objective 3.2.1 · Discarding the lowercased result leaves Bay unchanged. Lexicographic comparison sees 1 before 2.

### PCAP-A-13 · Digit rules

**D** · Objective 3.2.2 · Superscript two counts as a digit but is outside the decimal category and ASCII.

### PCAP-A-14 · Two searches

**A** · Objective 3.2.3 · find returns -1. The second argument raises ValueError before the print call begins.

### PCAP-A-15 · A public interface

**C** · Objective 4.1.1 · A method can enforce the complete transition for every caller and leave state untouched on rejection.

### PCAP-A-16 · Attribute lookup

**B** · Objective 4.1.2 · The class update reaches x through lookup. The instance field on y still wins.

### PCAP-A-17 · Shared collection

**A** · Objective 4.2.1 · The append changes the class list. Assigning a new list to b leaves that original list alone.

### PCAP-A-18 · Internal fields

**D** · Objective 4.2.2 · Python mangles the double-leading name inside Bin to reduce accidental clashes with subclass fields.

### PCAP-A-19 · A saved method

**B** · Objective 4.3.1 · The method remains bound to t. Its current n is read at call time.

### PCAP-A-20 · Inspect a field

**C** · Objective 4.4.1 · Lookup finds the class field. The ordinary instance dictionary has no region entry.

### PCAP-A-21 · Immediate bases

**D** · Objective 4.4.2 · The bases tuple holds the direct base. The longer lookup order appears in __mro__.

### PCAP-A-22 · Dispatch

**A** · Objective 4.5.1 · The inherited method invokes label on the Map receiver, selecting its override.

### PCAP-A-23 · Diamond inheritance

**C** · Objective 4.5.2 · The resolution order continues from A through B to the common Root once.

### PCAP-A-24 · Identity and type

**BD** · Objective 4.5.3 · Kit inherits from Item. Assignment aliases the same object, while the other call creates a fresh Kit.

### PCAP-A-25 · Initialization

**A** · Objective 4.6.1 · An initializer must return None. Returning a string prevents successful construction.

### PCAP-A-26 · Caller-owned data

**C** · Objective 4.6.2 · A fresh list copies the supplied elements. The or expression still aliases a nonempty input list.

### PCAP-A-27 · Filtered results

**B** · Objective 5.1.1 · IDs 6 and 8 are even with positive quantities. ID 4 has zero.

### PCAP-A-28 · Nested iteration

**D** · Objective 5.1.2 · The x loop is outermost. Exactly one y matches each x.

### PCAP-A-29 · Guarded pattern

**A** · Objective 5.2.1 · The tuple matches the sequence shape. The first guard fails, so the unguarded hold case runs.

### PCAP-A-30 · Exhaustion

**C** · Objective 5.2.2 · Continue skips the first print. The loop ends normally without a break.

### PCAP-A-31 · Sort key

**B** · Objective 5.3.1 · Negating the count reverses the primary order while preserving the natural text order for ties.

### PCAP-A-32 · Lazy results

**D** · Objective 5.3.2 · Filter excludes 100. Materializing the filtered iterator consumes the whole upstream map.

### PCAP-A-33 · Saved multiplier

**A** · Objective 5.3.3 · Each call to make creates its own enclosing binding for factor.

### PCAP-A-34 · Opening files

**CD** · Objective 5.4.1 · Append mode writes at the end and binary read mode returns bytes. Write mode truncates on opening and exclusive creation rejects an existing path.

### PCAP-A-35 · Mutable bytes

**B** · Objective 5.4.2 · The mutable copy changes independently. Indexing bytes returns an integer.

### PCAP-A-36 · Path operations

**A** · Objective 5.4.3 · iterdir visits direct children and is_file filters out directories. Recursive traversal can include deeper files.

### PCAP-A-37 · Testing an error

**D** · Objective 6.1.1 · Passing the callable and argument separately lets unittest invoke it within its exception check.

### PCAP-A-38 · Trace a failure

**C** · Objective 6.1.2 · get returns None by default for absence and keeps a present value unchanged. Subscription would fail before the fallback expression runs.

### PCAP-A-39 · Two branches

**B** · Objective 6.2.1 · A conflict needs a semantic resolution. A second unconditional return would be unreachable.

### PCAP-A-40 · Review evidence

**AD** · Objective 6.2.2 · A regression case checks the changed behavior. Reviewing the condition and running the combined suite checks interactions.

### PCAP-A-41 · Requesting assistance

**C** · Objective 6.3.1 · Synthetic examples, constraints, a rejection rule and requested evidence make the proposal easier to check without exposing private data.

### PCAP-A-42 · Independent validation

**B** · Objective 6.3.2 · Zero and None are both false in the or expression. Their required displays differ, so test both and distinguish None explicitly.

## Skill review

Record raw section results separately. Require 85% per essential skill using the related practical evidence and fresh equivalent retests. No automatic grade changes.

| Items | Focus | Return to | Fresh check |
|---|---|---|---|
| 01–05 | Modules | L031 and W1 | Trace two imports with changed aliases and a new nested package. |
| 06–10 | Exceptions | L038 and W3 | Predict handler order and cleanup for a different custom exception. |
| 11–14 | Strings | L037 and W3 | Compare a decomposed accent and a missing search term. |
| 15–26 | Objects | L025–029, L039 and W2 | Draw a new diamond, then predict attribute lookup after deleting a shadowing field. |
| 27–36 | Constructs and I/O | W4–W7 | Trace a different iterator and a byte edit on a fresh copy. |
| 37–42 | Quality and collaboration | L035 and W8 | Critique a fresh patch with a missing empty-input test and write a safe review prompt. |
