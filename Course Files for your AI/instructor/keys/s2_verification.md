# Associate verification · Instructor notes

Keep private until the learner has attempted the relevant check. Accept equivalent implementations. Review the answer as text. For each listed subpoint look for a correct explanation and evidence from the task. Distinguish missing work from a wrong prediction. Ask for one new boundary example where uncertain. Use any omissions to plan practice. This sheet carries no grade and never replaces timed readiness or the separate mastery gate.

### V2-01 · 1.1.1 · Two label makers

Subpoints 1–7

`import shelf.east.labels` binds shelf for `shelf.east.labels.make()`. `import shelf.east.labels as east` binds east. `from shelf.east.labels import make` binds make. `from shelf.west.labels import make as west_make` binds west_make. Wildcards can silently replace make with the last export. Use `east.make()` and `west_make()`.

### V2-02 · 1.1.2 · Find the wrong catalog

Subpoints 1–7

Inspect `sys.path` and `catalog.__file__` in a fresh process. The first matching ordinary file wins, potentially shadowing a later library. `dir(catalog)` lists names, not their types. Inspect `type(catalog.Book)` and `type(catalog.find)` before assuming class and function. Sketch `sys.path.append(trusted_folder)` for a missing location. It leaves earlier choices ahead and expires with the process. Check spelling and whether the package root’s parent is on the path.

### V2-03 · 1.2.1 · Import without a demo

Subpoints 1–5

For example, define `LIMIT = 6`, a Book class and `def allowed(n): return n <= LIMIT`. Put demo prints under `if __name__ == "__main__":`. Another file can import rules and use `rules.Book()`, `rules.LIMIT` and `rules.allowed(6)`. Bytecode may be cached for later imports. Rename a file shadowing csv. Move shared definitions to a third module so neither import needs a partially initialized peer.

### V2-04 · 1.2.2 · Build a regular package

Subpoints 1–5

Place `shelf/__init__.py`, `shelf/desk/__init__.py` and `shelf/desk/loans.py` under the project root. Initializers can be empty or bind package names. Grouping separates desk tools from unrelated modules. Use `import shelf.desk.loans` and `from shelf.desk.loans import issue`. With only the root visible, desk is nested rather than a top-level package.

### V2-05 · 1.3.1 · Reconstruct an environment

Subpoints 1–4

sys belongs to Python and shelf is project code. Only the external distribution belongs in this example’s dependency list. `pip list` inspects the selected environment. `python -m pip install shelf-demo==2.1` and `python -m pip uninstall shelf-demo` use that interpreter. Record `shelf-demo==2.1` in requirements.txt and read with `python -m pip install -r requirements.txt`. Python, platform and unpinned indirect dependencies can still differ.

### V2-06 · 2.1.1 · Handler priority

Subpoints 1–5

Order `except UnicodeDecodeError as err:`, `except (ValueError, TypeError) as err:` and `except Exception as err:`. Inspect `type(err).__name__` and `err.args`. The four routes are first, second, second, third. Moving the tuple first catches decoding errors through ValueError, hiding the more precise diagnosis.

### V2-07 · 2.1.2 · Decide when to publish

Subpoints 1–5

Place conversion in try, retry in except, publication in else and checked in finally. Four as digits publishes 4 then records checked. The word triggers retry then checked. The absent key records checked then propagates KeyError. Keeping publication in else avoids classifying a later publishing error as a conversion failure.

### V2-08 · 2.1.3 · Exception families

Subpoints 1–4

KeyError descends from LookupError, Exception and BaseException. IndexError also descends from LookupError. Use `except LookupError as err:` and inspect `err.args`, here `("R7",)`. KeyboardInterrupt is a BaseException outside Exception. A root catch can unintentionally suppress interruptions.

### V2-09 · 2.1.4 · Pass a failure upward

Subpoints 1–5

Use `raise ValueError("empty tag")` in parse. In verify catch ValueError as err, record the failure and use `raise`. The remainder of normal processing is skipped. Desk can handle the propagated error, otherwise it continues up the stack. `raise err` explicitly raises the same object at this line. `raise TagError("invalid") from err` gives a new outer error and retains its explicit cause.

### V2-10 · 2.2.1 · Library error vocabulary

Subpoints 1–4

Derive LoanError from Exception and the two children from LoanError. In NoCopies.__init__ assign `self.code = code` and call `super().__init__(f"Empty shelf {code}")`. At zero use `raise NoCopies("S4")`. Handle NoCopies first for a wait option, then LoanError for other cases such as BadTag.

### V2-11 · 3.1.1 · One character, several bytes

Subpoints 1–3

The string contains two code points. A occupies one byte and é two, giving three bytes. `ord("é")` is 233 and `chr(233)` restores é. ASCII lacks that code point. Use `raw.decode("utf-8")` with the encoding used to create raw.

### V2-12 · 3.2.1 · Ordering shelf marks

Subpoints 1–5

a becomes B2B2 and b stays b2. They are unequal. Uppercase B sorts before lowercase b, so a is smaller. The first differing digits in b10 and b2 are 1 and 2, making b10 smaller too. A string does not allow individual positions to be replaced.

### V2-13 · 3.2.2 · Distinguish character classes

Subpoints 1–3

The numeric triples are TTT, FTT and FFT. The five flags are FTFFT for A3, TTFTF for a and FFTFF for space. Use `len(s) == 2 and s.isascii() and s.isdecimal()`. Two full-width digits pass the decimal test alone.

### V2-14 · 3.2.3 · Search a repeated mark

Subpoints 1–5

Forward methods give zero and reverse methods give three. Bounds 1, 5 leave the match at three. Missing ZZ returns −1 from find and rfind and raises ValueError from index and rindex. Count is two, startswith and endswith A both pass. Sorted gives two hyphens, three As and two Bs.

### V2-15 · 4.1.1 · Model a lending rule

Subpoints 1–6

Expose a due_day operation without exposing its arithmetic. Keep the start day and validation inside Loan. Inherit validation in ShortLoan and override its period or due_day. A desk calls due_day on either type. Keeping the method contract stable lets a period change stay local and avoids duplicating the rule.

### V2-16 · 4.1.2 · Class or copy

Subpoints 1–5

Desk is the superclass. A class-level site is shared through lookup. Initialize self.queue to a fresh list and append in enqueue. Factory and MobileDesk refer to the same class. The names a and b refer to one instance, so a sees the new entry. A fresh instance starts with an empty queue.

### V2-17 · 4.2.1 · Shared and hidden fields

Subpoints 1–5

Set `limit = 4` in the class and `self.name = name` in the initializer. Initially both see four. The instance assignment yields 2 and 4. The class update gives 2 and 8. Deletion uncovers the inherited value, so both see eight. The names remain instance data.

### V2-18 · 4.2.2 · Avoid accidental collisions

Subpoints 1–4

Expect `_Base__tag` and `_Child__tag` in the instance dictionary. The class dictionary has definitions such as methods rather than those per-instance entries. Base reads B through its own rewritten name. Direct inspection or use of the rewritten name is possible. This prevents accidental collisions without providing secrecy.

### V2-19 · 4.3.1 · Bind a method

Subpoints 1–6

Initialize self.value to zero. Define `def add(self, amount):` with `self.value += amount`. Return `f"Count {self.value}"` from __str__(self). The two calls add three and two, so printing displays Count 5. A one-parameter definition cannot accept the bound instance and an explicit amount together.

### V2-20 · 4.4.1 · Inspect an optional detail

Subpoints 1–4

Loop over the names site, code and floor. `hasattr(k, name)` yields True, True and False. `getattr(k, name, "unknown")` finds the class field through Desk, the instance code and the fallback. This lets one display work with different supported fields.

### V2-21 · 4.4.2 · Recover the defining module

Subpoints 1–4

The values identify shelf.desk, route, Cart and shelf.desk respectively. C.__bases__ is a one-element tuple containing Desk. Object is an indirect ancestor. Neither alias renames a definition.

### V2-22 · 4.5.1 · Extend a label

Subpoints 1–5

Base.label returns `self.prefix + code`. In Local set `prefix = "E"` and return `super().label(code) + "*"` from the override. Base gives L7. Local delegates using the same Local instance, so Base reads E and the final result is E7*.

### V2-23 · 4.5.2 · Cooperate across a diamond

Subpoints 1–5

Desk, East, West, Root, object gives EWR. Desk, West, East, Root, object gives WER after reversal. Both paths converge on Root, forming a diamond. Explicitly calling Root from the first middle class would skip the sibling in the cooperative chain.

### V2-24 · 4.5.3 · Identity and behavior

Subpoints 1–3

Two equal list literals compare equal but are not identical. An alias is identical to its target and is not returns False for that pair. `isinstance(Cart(), Desk)` is True for this subclass. An unrelated class implementing the same label method works with a display that only calls obj.label().

### V2-25 · 4.6.1 · Initialize in stages

Subpoints 1–5

Shelf.__init__ assigns `self.code = code`. RollingShelf.__init__(self, code, wheels=4) calls `super().__init__(code)` then assigns self.wheels. RollingShelf("A") stores A then four. RollingShelf("B", 6) stores B then six on a separate instance.

### V2-26 · 4.6.2 · Validate at construction

Subpoints 1–4

Use `def __init__(self, capacity=3, tags=None):`. Reject `type(capacity) is not int` with TypeError and values below one with ValueError. Store capacity and `self.tags = [] if tags is None else list(tags)`. Test Bin(capacity=True) and Bin(capacity=0). Change one of two default bins and check the other stays empty. Also mutate an input list of strings after construction and verify its copy.

### V2-27 · 5.1.1 · Transform a queue

Subpoints 1–4

Use `[2*n for n in counts if n > 0]` for [4, 4, 10], `{n for n in counts if n % 2 == 0}` for {0, 2} and `{n: "low" if n < 3 else "high" for n in counts}` for keys 0, 2 and 5. A list preserves repetitions. Sets and dictionary keys collapse repeated twos.

### V2-28 · 5.1.2 · Flatten two shelves

Subpoints 1–5

Use `[x for row in rows for x in row if x > 0]` for [1, 2, 3]. Zero is checked second and skipped. `[[2*x for x in row] for row in rows]` gives [[2, 0], [4, 6]]. `[*rows[0], *rows[1]]` gives [1, 0, 2, 3]. `[*rows]` expands only the outer iterable, yielding its two row objects.

### V2-29 · 5.2.1 · Route by shape

Subpoints 1–4

Use `match event:` with cases `("loan", code)`, `("return", code)` and `_` last, each with its own action. A return pair binds its code in the second case. The short loan falls through. An if chain would need explicit checks for shape, length and operation before extraction.

### V2-30 · 5.2.2 · Detect a failed search

Subpoints 1–4

For each tag, break on X after reporting it. In the while version start i at zero, test `i < len(tags)`, check tags[i] and advance i on misses. Attach else to each loop. Empty and all-miss inputs reach missing. A match at zero breaks and suppresses that message. No extra found flag is needed.

### V2-31 · 5.3.1 · Choose a sort rule

Subpoints 1–4

Use `last = lambda s: s[-1]`. Calling last("A9") yields the string 9. `sorted(codes, key=last)` returns C1, B4, A9 by final character. A named function is clearer for validation, several steps or a documented shared policy.

### V2-32 · 5.3.2 · Consume once

Subpoints 1–4

Use `nums = map(int, items)` and `evens = filter(lambda n: n % 2 == 0, nums)`. First conversion gives [4] and the second gives []. The first pass consumes both iterators. Save the list once and reuse it, or construct a fresh pipeline.

### V2-33 · 5.3.3 · Branch-specific limits

Subpoints 1–5

Define `def allowed(n): return n <= limit` inside make_rule and then `return allowed`. The rules give False and True for five. Each closure keeps its own enclosing limit available. Returning a call result would give a single decision instead of a reusable rule.

### V2-34 · 5.4.1 · Pick the right stream

Subpoints 1–5

Use sys.stdin for input, sys.stdout for ordinary output and sys.stderr for diagnostics. Choose rt, wt, ab, x or xt, and r+b respectively. The t is the text default and b selects raw bytes. Plus permits both directions while the base mode still determines creation and truncation.

### V2-35 · 5.4.2 · Trace a moving cursor

Subpoints 1–5

Use separate with blocks and write the text in w mode. Reading yields `"A"`, `"B\n"` and `["CD\n", "EF"]`. From rb input build `buf = bytearray(f.read())`, assign `buf[0] = ord("Z")` and write buf to a new xb destination. Catch FileNotFoundError and PermissionError with different corrective messages. Only the copy should change.

### V2-36 · 5.4.3 · One directory only

Subpoints 1–5

The first path depends on the working directory. The second is absolute. Use `p.write_text("é", encoding="utf-8")` and `p.read_text(encoding="utf-8")`. For a new q under root, call `q.write_bytes(p.read_bytes())` and compare q.read_bytes() with p.read_bytes(). Use `sorted(x.name for x in root.iterdir())`. Path writes replace existing content, so use fresh scratch names.

### V2-37 · 6.1.1 · Make regressions visible

Subpoints 1–5

Test 3, 1 and 6 as true. Test 0, 7, text 3 and True as false. Use fresh state per case and `assert allowed(6) is True`. Inside a verified success branch an invariant is `assert type(n) is int and 1 <= n <= 6`. Assertions can be disabled and cannot replace input validation. Compare observed False at six with expected True, repair, rerun that case and the full related suite.

### V2-38 · 6.1.2 · Read a failure trail

Subpoints 1–5

The innermost frame points to subscription of an absent key. Record only synthetic key presence and value type while tracing desk to clean. Spaces become an empty string, a logic error here. A missing colon is syntax. Use `value = row.get("tag")` then `return None if value is None else (value.strip() or None)`. Retest missing, None, empty, spaces and padded mixed-case text.

### V2-39 · 6.2.1 · Coordinate parallel edits

Subpoints 1–6

Use tag-missing and tag-case with commits such as “Handle absent tag without a lookup failure” and “Keep mixed-case tags unchanged.” Propose each change with tests against the shared branch. Compare both versions with the agreed contract, coordinate a combined edit, remove conflict markers and rerun both test sets before review. Agree ownership and synchronize small changes early.

### V2-40 · 6.2.2 · Decide whether to merge

Subpoints 1–6

Document the input Ab and observed ab against expected Ab. Request removal of lower and a mixed-case regression. The author should explain the revision, add the test, update the contract examples and record the resolution. Hold while the defect exists. Run isolated and combined tests on the current integrated revision in CI. Merge only after required review and checks pass.

### V2-41 · 6.3.1 · Ask for a reviewable draft

Subpoints 1–5

Specify Python 3.12, synthetic mappings, no dependencies or I/O, None for absent, None or blank tags and trimmed case-preserving text otherwise. Ask for code, a docstring, a walkthrough and tests including Ab. The proposal can raise KeyError or AttributeError, returns empty text and changes case. Ask for a revision comparing an explicit guard with a compact expression for readability and future changes.

### V2-42 · 6.3.2 · Own the approval

Subpoints 1–6

Decline to share credentials, personal data or proprietary material. Use minimal invented rows and check the standard string interface in trusted documentation or inspect the local type. There is no such built-in method. Review a strip-based replacement for contract fit, clarity, maintainability, dependencies and side effects. Only run reviewed local code in isolation, compare boundary and regression outcomes with expected results and retain the revision and evidence. The named human maintainer approves or holds the change and owns consequences.
