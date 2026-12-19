# Stage 2 · Verify a skill

Use these 42 open-book checks after the [associate workshops](README.md). Start with a missed item on a [timed form](exam.md) or a [practice pair](drills.html). The last two digits in its ID give the check number below. Each check covers a group of related skills. A timed question samples only part of that group.

The numbers follow the [PCAP-31-04 syllabus](https://pythoninstitute.org/pcap-exam-syllabus), blueprint 1.5, reviewed December 17, 2026. The 42 objectives contain 201 numbered subpoints. These original Meridian Library tasks use a single situation to exercise the subpoints listed under each heading.

## How to work

Allow 10–20 minutes for one check, up to 30 minutes for a program. Choose a study day outside holidays and Sundays. These checks are ungraded. Use Python 3.12 and synthetic data. Trace on paper or work in a fresh empty temporary folder. Keep environment changes, package installs, shared repositories, AI requests and messages entirely on paper. No real files, credentials or external services are needed.

Record the check ID, your prediction and your reasoning for every part. For code, include an example and an edge case with expected results. For decisions, explain the evidence and the consequence of an alternative. Ask for feedback after attempting the check. Review any incomplete part and retry with fresh values.

## 1 · Imports and packages

### V2-01 · 1.1.1 · Two label makers

Subpoints 1–7 · [W1](packages.md) · [D2-01](drills.html#D2-01) · Timed item 01

An import binds names in the importing scope. A module alias and an alias for one of its functions refer to different objects.

**Try it.** Both `shelf.east.labels` and `shelf.west.labels` export `make`. Show an ordinary module import and fully qualified call, a module alias, a selected import and a selected alias. List what each binds. Explain the risk if both use wildcard imports and show two unambiguous calls.

### V2-02 · 1.1.2 · Find the wrong catalog

Subpoints 1–7 · [W1](packages.md) · [D2-02](drills.html#D2-02) · Timed item 02

For ordinary top-level file searches, the order of locations matters. A cached module may also prevent a fresh search. A submodule uses its parent package’s search locations.

**Try it.** A launcher lists its own folder, a configured library, the standard library and installed packages in that order. Two contain catalog.py. Sketch a diagnostic using sys.path, dir and the loaded module. Interpret names Book and find. On paper add a trusted practice directory for just this process. Distinguish a misspelled import from a missing package parent.

### V2-03 · 1.2.1 · Import without a demo

Subpoints 1–5 · [W1](packages.md) · [D2-03](drills.html#D2-03) · Timed item 03

Modules can execute top-level statements during import. A compiled cache can shorten loading but does not store live Python objects.

**Try it.** Sketch rules.py with a constant, a class and a reusable function. Show how a second file uses them while a demo runs only on direct launch. Explain why a folder named __pycache__ appears. Diagnose a local csv.py and a pair of modules that import each other’s unfinished definitions.

### V2-04 · 1.2.2 · Build a regular package

Subpoints 1–5 · [W1](packages.md) · [D2-04](drills.html#D2-04) · Timed item 04

A regular package groups related names and runs its initializer when imported. A fully qualified import starts from the package root visible to the interpreter.

**Try it.** Draw a regular package for `shelf.desk.loans` using two initializers. Explain what they can do. Write one import for the module and one for its function issue. Explain why importing desk.loans from beside shelf can fail.

### V2-05 · 1.3.1 · Reconstruct an environment

Subpoints 1–4 · [W1](packages.md) · [D2-05](drills.html#D2-05) · Timed item 05

PyPI indexes distributions. The name of a distribution can differ from its Python import. A version pin limits change but cannot guarantee identical systems.

**Try it.** On paper classify sys, a local shelf module and fictional external shelf-demo version 2.1. Sketch listing, installing and removing a distribution using pip and the interpreter-specific form. Give the requirements file entry and restoration command. What can still differ?

## 2 · Exceptions

### V2-06 · 2.1.1 · Handler priority

Subpoints 1–5 · [W3](text.md) · [D2-06](drills.html#D2-06) · Timed item 06

Python selects the first matching handler. An exception captured with as is available for inspection inside the branch.

**Try it.** Write handlers for UnicodeDecodeError alone, then ValueError or TypeError together, then remaining ordinary exceptions. Capture and report the type and arguments. Trace invalid UTF-8, `int("x")`, `int(None)` and an absent dictionary key. What if the tuple handler moves first?

### V2-07 · 2.1.2 · Decide when to publish

Subpoints 1–5 · [W3](text.md) · [D2-07](drills.html#D2-07) · Timed item 07

The else suite belongs to successful completion of the protected operations. A finally suite runs on the way out, including during propagation.

**Try it.** Write a try that reads `int(row["copies"])`, handles only ValueError with retry, publishes the count on success and always records checked. Trace copies equal to the strings 4 and four, then a missing key. Explain which work belongs outside the try.

### V2-08 · 2.1.3 · Exception families

Subpoints 1–4 · [W3](text.md) · [D2-08](drills.html#D2-08) · Timed item 08

Exception types inherit behavior. Ordinary application errors share a narrower ancestor than the root of the entire hierarchy.

**Try it.** Draw the chain for KeyError through LookupError to the root. Show how to catch missing keys and invalid list positions with one superclass. Inspect the args for `KeyError("R7")`. Would a handler for Exception intercept KeyboardInterrupt?

### V2-09 · 2.1.4 · Pass a failure upward

Subpoints 1–5 · [W3](text.md) · [D2-09](drills.html#D2-09) · Timed item 09

A bare raise inside an active handler continues the original failure. Raising the captured object explicitly can add the current raise location to the traceback.

**Try it.** Sketch desk calling verify calling parse. Have parse raise ValueError for an empty tag and verify log then re-raise. Trace execution with and without a desk handler. Contrast bare raise, raising the captured error and raising a new error from it.

### V2-10 · 2.2.1 · Library error vocabulary

Subpoints 1–4 · [W3](text.md) · [D2-10](drills.html#D2-10) · Timed item 10

An application-specific base class allows callers to handle related errors together while still distinguishing individual conditions.

**Try it.** Design a LoanError family with BadTag and NoCopies. Initialize NoCopies with a fictional shelf code, retain the code and set a useful message. Raise it for a zero count. Show separate handling for a retryable shortage and a general loan problem.

## 3 · Text

### V2-11 · 3.1.1 · One character, several bytes

Subpoints 1–3 · [W3](text.md) · [D2-11](drills.html#D2-11) · Timed item 11

ASCII covers 128 codes. Unicode assigns code points across writing systems. UTF-8 encodes a code point in one to four bytes. A Python str is text and bytes holds integers from 0 to 255.

**Try it.** For `"Aé"` with a single precomposed é, compute both lengths before and after UTF-8 encoding. Use ord and chr to rebuild its second character. Explain why ASCII encoding fails and how to recover text from the UTF-8 bytes.

### V2-12 · 3.2.1 · Ordering shelf marks

Subpoints 1–5 · [W3](text.md) · [D2-12](drills.html#D2-12) · Timed item 12

String operations never change the characters of the original value. Ordering compares code points at the first difference, then length if one is a prefix.

**Try it.** Set `a = "b2"` and `b = a`. Reassign a to `(a[:1].upper() + a[1:]) * 2`. Predict both names, equality, `a < b` and `"b10" < b`. Explain why item assignment would fail.

### V2-13 · 3.2.2 · Distinguish character classes

Subpoints 1–3 · [W3](text.md) · [D2-13](drills.html#D2-13) · Timed item 13

A decimal character is a digit and every digit is numeric, but the reverse implications can fail. Case tests require a cased letter and ignore uncased digits.

**Try it.** Tabulate isdecimal, isdigit and isnumeric for `"5"`, `"²"` and `"½"`. Compare isalpha, isalnum, isspace, islower and isupper on `"A3"`, `"a"` and one space. Write a rule accepting only two ASCII decimal digits.

### V2-14 · 3.2.3 · Search a repeated mark

Subpoints 1–5 · [W3](text.md) · [D2-14](drills.html#D2-14) · Timed item 14

A bounded search uses an inclusive start and exclusive stop and reports an index in the original string. Reverse searches choose the last occurrence.

**Try it.** For `"AB-AB-A"` predict find, index, rfind and rindex for AB. Limit the search to positions 1 through 4, then try ZZ using all four methods. Give the count of AB, test both boundaries for A and sort the characters.

## 4 · Objects

### V2-15 · 4.1.1 · Model a lending rule

Subpoints 1–6 · [W2](objects.md) · [D2-15](drills.html#D2-15) · Timed item 15

Abstraction presents the operation a caller needs. Encapsulation puts state and the rules for changing it together. Inheritance specializes an existing type. Polymorphism lets callers use the same operation across different types.

**Try it.** Design a Loan and a ShortLoan with different due periods. Explain how each of the four principles appears. Identify a change to one period that should leave all desk callers intact.

### V2-16 · 4.1.2 · Class or copy

Subpoints 1–5 · [W2](objects.md) · [D2-16](drills.html#D2-16) · Timed item 16

A class defines a type and is itself an object. Calling it usually constructs an instance. A method describes behavior and data attributes record state.

**Try it.** Define Desk with class site, instance queue and an enqueue method. Make MobileDesk inherit Desk. For `factory = MobileDesk`, `a = factory()` and `b = a` draw references and predict who observes a call to b.enqueue. Identify the superclass.

### V2-17 · 4.2.1 · Shared and hidden fields

Subpoints 1–5 · [W2](objects.md) · [D2-17](drills.html#D2-17) · Timed item 17

For plain data attributes, assignment on an instance usually creates an instance entry. A same-named class entry still exists.

**Try it.** Write a Desk class with class limit 4 and an instance name. Construct east and west. Set east.limit to 2, set Desk.limit to 8, then delete east.limit. Trace both desks after each step and name the owner of each value.

### V2-18 · 4.2.2 · Avoid accidental collisions

Subpoints 1–4 · [W2](objects.md) · [D2-18](drills.html#D2-18) · Timed item 18

A double-leading underscore inside a class can rewrite a field name using its defining class. A regular instance’s dictionary holds its own stored attributes.

**Try it.** Base and Child each assign self.__tag, first B in Base and then C in Child after superclass initialization. Predict both keys in a Child instance’s __dict__. Contrast Child.__dict__ and explain what a Base method reading its tag returns. Is this access control?

### V2-19 · 4.3.1 · Bind a method

Subpoints 1–6 · [W2](objects.md) · [D2-19](drills.html#D2-19) · Timed item 19

A method retrieved through an instance receives that instance implicitly. The string conversion hook must return text.

**Try it.** Design a Counter with initial value zero, add(amount) and a readable __str__. Trace `c.add(3)` then `Counter.add(c, 2)` and print c. Explain what fails when the definition accidentally omits self.

### V2-20 · 4.4.1 · Inspect an optional detail

Subpoints 1–4 · [W2](objects.md) · [D2-20](drills.html#D2-20) · Timed item 20

Introspection asks a running object what it provides. Looking up an attribute by string can also invoke a property, so use an expected name.

**Try it.** An ordinary Kiosk inherits site from Desk, stores its own code and lacks floor. Use hasattr and getattr with strings to check all three. Return unknown for the missing field and explain each lookup.

### V2-21 · 4.4.2 · Recover the defining module

Subpoints 1–4 · [W2](objects.md) · [D2-21](drills.html#D2-21) · Timed item 21

An alias changes a local binding. Metadata such as __name__ usually retains the original definition name. The direct bases omit indirect ancestors.

**Try it.** A module shelf.desk defines class Desk, subclass Cart and function route. Import it as d and bind C to d.Cart. Predict d.__name__, d.route.__name__, C.__name__, C.__module__ and C.__bases__. Does the last value include object?

### V2-22 · 4.5.1 · Extend a label

Subpoints 1–5 · [W2](objects.md) · [D2-22](drills.html#D2-22) · Timed item 22

A subclass can inherit a method unchanged or replace it. Calling super lets an override reuse the next implementation in the lookup order.

**Try it.** Write a Base with prefix L and label returning its prefix plus a code. Make Local inherit Base, specialize the prefix to E and append a star to the inherited label with super. Trace both for code 7 as text.

### V2-23 · 4.5.2 · Cooperate across a diamond

Subpoints 1–5 · [W2](objects.md) · [D2-23](drills.html#D2-23) · Timed item 23

Method resolution order determines where lookup goes next. A cooperative method calls super once with a compatible signature, until the terminal implementation handles the result.

**Try it.** Build Root, East(Root), West(Root) and Desk(East, West). Root.route returns R. Each middle class prefixes its initial to super().route(). List the lookup order, predict Desk().route() and reverse the two immediate bases. Why avoid calling Root directly?

### V2-24 · 4.5.3 · Identity and behavior

Subpoints 1–3 · [W2](objects.md) · [D2-24](drills.html#D2-24) · Timed item 24

Identity tests whether two references designate one object. Equality depends on the type’s comparison behavior. Compatible methods can support the same caller across types.

**Try it.** Create two separate lists containing the same code and an alias to one. Compare with ==, is and is not. For Cart inheriting Desk, test whether a Cart is a Desk. Show how an unrelated object could serve the same display code.

### V2-25 · 4.6.1 · Initialize in stages

Subpoints 1–5 · [W2](objects.md) · [D2-25](drills.html#D2-25) · Timed item 25

An overriding initializer needs to arrange any required parent setup. It can pass only the values the parent expects.

**Try it.** Define Shelf with a required code. Define RollingShelf with that code and optional wheels defaulting to four. Delegate to the parent. Trace the attribute assignments for one default and one explicit wheel count.

### V2-26 · 4.6.2 · Validate at construction

Subpoints 1–4 · [W2](objects.md) · [D2-26](drills.html#D2-26) · Timed item 26

A default expression is evaluated when the function is defined. A fresh container inside the initializer avoids sharing mutable state between calls.

**Try it.** Design a Bin initialized by keyword with capacity default 3 and an optional list of tags. Require an actual positive integer capacity, rejecting booleans. Prevent changes to the caller’s list from altering the bin. Give two failure cases and a test for independence.

## 5 · Control flow, functions and streams

### V2-27 · 5.1.1 · Transform a queue

Subpoints 1–4 · [W4](loops.md) · [D2-27](drills.html#D2-27) · Timed item 27

A trailing if filters inputs. A conditional expression before for chooses a value for every retained input. Curly braces with a colon produce a dictionary and without one can produce a set.

**Try it.** For counts 0, 2, 2, 5 build three comprehensions. Double only positive counts into a list. Collect distinct even counts in a set. Map each count to low below three or high otherwise. Explain duplicate handling.

### V2-28 · 5.1.2 · Flatten two shelves

Subpoints 1–5 · [W4](loops.md) · [D2-28](drills.html#D2-28) · Timed item 28

Consecutive for clauses follow the order of nested loops. A comprehension inside another retains row boundaries. A starred list display expands an iterable by one level.

**Try it.** For `rows = [[1, 0], [2, 3]]` build a flat list of positive entries and a nested list of doubled entries. Trace source order and the rejection. Unpack the two rows into a flat list including zero. Why does merely expanding rows into a list still leave inner lists?

### V2-29 · 5.2.1 · Route by shape

Subpoints 1–4 · [W5](matching.md) · [D2-29](drills.html#D2-29) · Timed item 29

A match statement checks patterns in order and can bind pieces of a subject. An if chain evaluates conditions that may concern unrelated values.

**Try it.** Sketch a match for `("loan", code)`, `("return", code)` and an unmatched fallback. Trace both a two-part return and a one-part loan. Explain how the same task changes with if and elif.

### V2-30 · 5.2.2 · Detect a failed search

Subpoints 1–4 · [W4](loops.md) · [D2-30](drills.html#D2-30) · Timed item 30

A loop else runs when iteration ends normally, including zero iterations. Break bypasses it. The clause belongs to the loop at the same indentation.

**Try it.** Write for-else and while-else searches for the first tag X. Print missing only if no match occurs. Trace an empty list, a first-position match and a complete miss. Why is this useful for reporting failure?

### V2-31 · 5.3.1 · Choose a sort rule

Subpoints 1–4 · [W6](functions.md) · [D2-31](drills.html#D2-31) · Timed item 31

A lambda expression creates a callable that returns the result of a single expression. A sorting key receives one item at a time.

**Try it.** Store a lambda that returns the final character of a nonempty code. Call it on A9, pass it to sorted for A9, C1, B4 and predict the order. When would a named function be preferable?

### V2-32 · 5.3.2 · Consume once

Subpoints 1–4 · [W6](functions.md) · [D2-32](drills.html#D2-32) · Timed item 32

Map transforms items and filter retains items passing a predicate. Both typically defer work until iteration. A consumed iterator cannot restart itself.

**Try it.** Create a map of int over the strings 1, 4, 5, then filter even results with a lambda. Predict two successive list conversions of the filter. Show how two consumers could see the same results.

### V2-33 · 5.3.3 · Branch-specific limits

Subpoints 1–5 · [W6](functions.md) · [D2-33](drills.html#D2-33) · Timed item 33

A nested function can retain access to names from the enclosing invocation after that invocation returns. Different factory calls can create independent settings.

**Try it.** Build make_rule(limit) returning a nested function that accepts counts up to the limit. Configure rules for 3 and 7, test each on 5 and explain which data survives. Why return the function itself?

### V2-34 · 5.4.1 · Pick the right stream

Subpoints 1–5 · [W7](streams.md) · [D2-34](drills.html#D2-34) · Timed item 34

A stream carries data and a handle is the object used to interact with it. Text mode encodes or decodes str and binary mode works with bytes. A plus allows reading and writing.

**Try it.** Route an input command, normal result and diagnostic to the appropriate sys streams. Choose modes for reading text, replacing text, appending bytes, creating a new file only if absent and updating an existing binary file without truncation. Explain the meanings of t, b and +.

### V2-35 · 5.4.2 · Trace a moving cursor

Subpoints 1–5 · [W7](streams.md) · [D2-35](drills.html#D2-35) · Timed item 35

Each read advances the current position. Byte strings are immutable. A bytearray allows replacing individual byte values. With closes the handle on exit.

**Try it.** In an empty temporary folder, write `"AB\nCD\nEF"` as UTF-8. Reopen and trace read(1), readline() and readlines() in order. In a separate binary copy change byte zero of an in-memory buffer to Z before writing. Handle a missing source and denied access.

### V2-36 · 5.4.3 · One directory only

Subpoints 1–5 · [W7](streams.md) · [D2-36](drills.html#D2-36) · Timed item 36

Path joins components with the slash operator. Constructing a Path does not create the object it describes. Directory iteration has no guaranteed order.

**Try it.** Given an absolute, empty temporary directory root, contrast `Path("labels.txt")` with `root / "labels.txt"`. Write and read a UTF-8 label and a binary copy using Path methods. List only immediate names in a stable order. Identify the overwrite risk.

## 6 · Engineering practice

### V2-37 · 6.1.1 · Make regressions visible

Subpoints 1–5 · [W8](review.md) · [D2-37](drills.html#D2-37) · Timed item 37

A unit test checks a small behavior. A case specifies a setup, action and expected result. A suite groups tests. A passing comparison gives evidence for the inputs actually checked.

**Try it.** A desk accepts integers 1 to 6 inclusive and rejects everything else. Design isolated cases for a typical input, both boundaries, near misses, a wrong type and a Boolean. Write an assertion comparing actual to expected and one internal invariant for accepted values. A change makes 6 fail. What should be rerun?

### V2-38 · 6.1.2 · Read a failure trail

Subpoints 1–5 · [W8](review.md) · [D2-38](drills.html#D2-38) · Timed item 38

A syntax failure prevents normal execution, a runtime exception interrupts a running path and a logic mistake can silently return a misleading result. Trace a failing example through each call.

**Try it.** The contract accepts optional text, returning None for absent or blank input and trimmed text otherwise. desk calls clean(row). A traceback ends at `return row["tag"].strip()` with KeyError for tag. Trace an empty mapping and a blank tag. Contrast a missing colon. Propose a repair and retests.

### V2-39 · 6.2.1 · Coordinate parallel edits

Subpoints 1–6 · [W8](review.md) · [D2-39](drills.html#D2-39) · Timed item 39

A shared repository records history. Branches keep independent changes separate until integration. A merge conflict can signal competing edits to the same lines.

**Try it.** On paper two contributors edit clean. One handles missing keys and another preserves case. Name two branches, give meaningful commit messages and describe opening and resolving a pull request when both edit the return line. How could they reduce overlap?

### V2-40 · 6.2.2 · Decide whether to merge

Subpoints 1–6 · [W8](review.md) · [D2-40](drills.html#D2-40) · Timed item 40

Continuous integration runs agreed automated checks on shared revisions. A green build still depends on test quality and the revision actually checked.

**Try it.** An issue requires preserved case. A proposed patch uses lower and passes only lowercase tests. Draft an issue update, constructive review, author response and documentation change. Describe the CI run needed after combining two contributions and make a merge decision.

### V2-41 · 6.3.1 · Ask for a reviewable draft

Subpoints 1–5 · [W8](review.md) · [D2-41](drills.html#D2-41) · Timed item 41

A useful request gives the goal, permitted tools, examples, constraints and expected evidence. A proposed implementation can omit a case even when its explanation sounds plausible.

**Try it.** On paper draft a prompt for an assistant to complete a clean(row) stub for optional text tags. Request explanation, tests, documentation and an alternative refactor. The proposal is `row["tag"].strip().lower()`. Assess it for missing, blank and mixed-case values. Write a follow-up prompt comparing two designs.

### V2-42 · 6.3.2 · Own the approval

Subpoints 1–6 · [W8](review.md) · [D2-42](drills.html#D2-42) · Timed item 42

A human reviewer remains responsible for the decision to use generated work. A claim of successful tests is separate from reproducible evidence of those tests.

**Try it.** An assistant recommends `str.clean_edges()` and asks for real records and an access token. Plan a safe check of its claims and a correction. Specify review criteria, isolated execution and evidence required before accepting a revised function. Name the decision owner.
