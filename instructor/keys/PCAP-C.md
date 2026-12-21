# PCAP-C · Private grading guide

Hold until the entire paper is submitted. Grade by item ID. Ignore case, spaces, commas and selection order. Reject duplicate or extra letters. One point for the exact set, zero for a blank or mismatch. Record 100 times correct divided by 42 as the course percentage. Compare the unrounded result to 90% (38 correct). A repeat of this form counts only once toward the three distinct forms. This is a study measure. Official section weights and exam scoring differ.

### PCAP-C-01 · Exported names

**D** · Objective 1.1.1 · An explicit __all__ lists the exported names for this wildcard import, including the listed underscored name.

### PCAP-C-02 · Unexpected module

**AD** · Objective 1.1.2 · An early search directory may supply the local file. Renaming it removes the collision. An alias only changes the name bound after lookup.

### PCAP-C-03 · Cached state

**B** · Objective 1.2.1 · Both imports resolve to the same module in the import cache. The change is visible through either alias.

### PCAP-C-04 · Regular package startup

**C** · Objective 1.2.2 · The parent and subpackage initializers run in order. A separate module inside the subpackage is not loaded just because its file exists.

### PCAP-C-05 · Package metadata

**A** · Objective 1.3.1 · show reports installed distribution metadata. An upgrade could change the environment and freeze serves a different purpose.

### PCAP-C-06 · One argument

**D** · Objective 2.1.1 · The single argument is a whole string. The exception's message displays it, while its args tuple contains one element.

### PCAP-C-07 · Failure after success

**B** · Objective 2.1.2 · The conversion inside else falls outside the inner handler's protected suite. Cleanup runs before control reaches the outer handler.

### PCAP-C-08 · Numeric errors

**BC** · Objective 2.1.3 · ZeroDivisionError and OverflowError belong to the arithmetic exception branch. Type and indexing errors belong elsewhere.

### PCAP-C-09 · Interrupted calls

**A** · Objective 2.1.4 · The exception unwinds both calls before next can print. The matching handler completes and execution continues afterward.

### PCAP-C-10 · A custom description

**C** · Objective 2.2.1 · The custom string method affects the first display. The original argument remains B4.

### PCAP-C-11 · Letter arithmetic

**D** · Objective 3.1.1 · Uppercase D has code point 68. Subtracting two gives B, and lowercase d has code point 100.

### PCAP-C-12 · Slice a tray label

**B** · Objective 3.2.1 · The stepped slice takes positions 1 and 3. The final two characters are e and n.

### PCAP-C-13 · Blank records

**AC** · Objective 3.2.2 · A tab and newline are whitespace, as is the nonbreaking space. The empty string has no character and the last option includes a digit.

### PCAP-C-14 · Limit a search

**D** · Objective 3.2.3 · Positions 2 through 5 spell Rose. Searching from 2 skips the first hyphen and finds the next at 6.

### PCAP-C-15 · One operation, two results

**B** · Objective 4.1.1 · Calling the same operation on different receivers invokes their respective implementations. This is polymorphic behavior.

### PCAP-C-16 · Replace a reference

**A** · Objective 4.1.2 · Rebinding x leaves y pointing to the earlier object with size two.

### PCAP-C-17 · Increment a field

**C** · Objective 4.2.1 · The first increment reads the class integer then writes an instance field. Only b still inherits the updated class value.

### PCAP-C-18 · Two private counters

**D** · Objective 4.2.2 · The two class bodies create different mangled names. Plot.count reads the original one.

### PCAP-C-19 · Call a helper

**B** · Objective 4.3.1 · The method accessed through self is already bound to the receiver. It needs just the number.

### PCAP-C-20 · Computed attribute

**A** · Objective 4.4.1 · The attribute name comes from the string. Deleting the attribute leaves the independently bound integer in v.

### PCAP-C-21 · Namespace evidence

**CD** · Objective 4.4.2 · The object identifies Tag as its class. Color belongs to the class dictionary, while number is stored on the instance.

### PCAP-C-22 · Extend a calculation

**C** · Objective 4.5.1 · The override passes four to the base calculation. It adds one to the resulting eight.

### PCAP-C-23 · Shared ancestor

**B** · Objective 4.5.2 · The lookup order visits Corner, Left and Right before Root. Right defines the first matching field.

### PCAP-C-24 · Subtype queries

**CD** · Objective 4.5.3 · Fern derives from Plant. A class also counts as a subclass of itself.

### PCAP-C-25 · Order of setup

**A** · Objective 4.6.1 · The base initializer assigns a fresh list, replacing the first list before the append.

### PCAP-C-26 · Optional settings

**B** · Objective 4.6.2 · A keyword can set the later parameter while leaving depth at its default. The last call supplies depth twice.

### PCAP-C-27 · Distinct results

**D** · Objective 5.1.1 · The even values give remainders 2, 2, 1 and 0. A set keeps one of each.

### PCAP-C-28 · Read by column

**A** · Objective 5.1.2 · Each outer iteration fixes one column index. The inner list collects that column across all rows.

### PCAP-C-29 · Alternative patterns

**C** · Objective 5.2.1 · Both alternatives bind n. The guard applies to the whole alternative pattern and fails for three. The next pair pattern succeeds.

### PCAP-C-30 · Two loop exits

**B** · Objective 5.2.2 · The first inner loop breaks. The second exhausts normally. The outer loop never breaks.

### PCAP-C-31 · Lambda defaults

**D** · Objective 5.3.1 · The default captures two at definition time. Passing zero replaces that default on the second call.

### PCAP-C-32 · Pairwise mapping

**A** · Objective 5.3.2 · The two iterables advance together until the shorter one ends.

### PCAP-C-33 · A counter factory

**C** · Objective 5.3.3 · nonlocal updates the enclosing tally. Each call to the factory creates a separate binding.

### PCAP-C-34 · Keep the old log

**B** · Objective 5.4.1 · Append mode creates an absent file and directs writes to the end. Exclusive creation fails on an existing file.

### PCAP-C-35 · A blank line

**D** · Objective 5.4.2 · An empty line still contains a newline. The final empty string signals end of file.

### PCAP-C-36 · Build a path

**AC** · Objective 5.4.3 · Path composition constructs a path value. Its components can be inspected without creating or checking files.

### PCAP-C-37 · Read a test report

**C** · Objective 6.1.1 · The assertion fails when corresponding list positions differ. unittest records this as a failure.

### PCAP-C-38 · Find the missing item

**D** · Objective 6.1.2 · The stop value is exclusive. Using the length itself reaches the last index and gives no iterations for an empty list.

### PCAP-C-39 · Propose a fix

**A** · Objective 6.2.1 · A pull request exposes the branch comparison and preserves discussion before a merge.

### PCAP-C-40 · Unstable checks

**BC** · Objective 6.2.2 · Isolated folders remove shared state. Testing both orders and the suite checks that the dependency is gone.

### PCAP-C-41 · A counterexample

**D** · Objective 6.3.1 · A minimal failing input, explicit outcome and test request identify the required behavior without private data.

### PCAP-C-42 · Review a generated diagnostic

**A** · Objective 6.3.2 · Restricting output to necessary counts reduces disclosure. A marker test checks for unintended raw output.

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
