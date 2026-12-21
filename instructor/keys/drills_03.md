# Stage 3 · Private practice feedback

Use after an independent attempt. Ask for the prediction and the reason before giving hints. Accept equivalent evidence. These ungraded prompts confer no mastery score. Revisit a weak skill with the linked workshop and use the other prompt on a later day.

## D3-01 · 1.1 · Equality and addition

**D3-01a** Both survive. A matching hash leads to an equality check. Sets need no less-than comparison.

**D3-01b** The right operand gets its reflected `__radd__`. With both declining and no other fallback, addition raises TypeError for these ordinary custom types.

## D3-02 · 1.2 · Wrapper behavior

**D3-02a** Metadata alone cannot adapt the wrapper. Accept and forward both `*args` and `**kwargs` to retain keyword calls.

**D3-02b** Outside the cache, tracing sees two calls. Inside, it runs once on the miss because the second result comes from the cache.

## D3-03 · 1.2 · Registering a show

**D3-03a** Append cls to a list then return cls. Returning the result of list.append instead binds the public name to None.

**D3-03b** Construct one counter instance per function. Keep the wrapped callable and total on that instance and invoke the callable from `__call__`.

## D3-04 · 1.3 · Choosing a factory

**D3-04a** Use `@classmethod` with cls and return `cls(...)` with the parsed arguments. Hard-coding Show loses the subclass.

**D3-04b** A static method receives the explicit text only. Both class and instance access can call it with the same argument.

## D3-05 · 1.4 · A stored reading

**D3-05a** The descriptor is shared on the class. Store the value under a private attribute on each instance, or in a per-instance mapping.

**D3-05b** The instance entry wins over this non-data descriptor. Implement `__set__` alongside the getter to gain data descriptor priority.

## D3-06 · 1.4 · A protected value

**D3-06a** Assignment raises AttributeError. A property is a data descriptor even without a setter, so its getter still controls reads.

**D3-06b** It recursively invokes itself. Validate before assigning to a separate backing field and raise on invalid input without touching that field.

## D3-07 · 1.5 · Extending a collection

**D3-07a** No. Try extending a new instance with a rejected value. Built-in list.extend can add it directly, so guard all entry points or wrap a list.

**D3-07b** Pass uppercase text to the base allocator in `__new__`. The immutable string value already exists when initialization starts.

## D3-08 · 2.1 · Abstract displays

**D3-08a** The check succeeds for the registered class. Registration does not put Display in its MRO or supply the helper.

**D3-08b** ABC machinery checks that the abstract name is implemented. It does not check the call signature. Calling with the expected arguments can raise TypeError.

## D3-09 · 2.2 · Class creation

**D3-09a** Once for that class declaration. Creating ordinary instances uses a separate call path.

**D3-09b** Check for the key in the new class namespace before adding any defaults. Looking up inherited attributes would admit a missing declaration.

## D3-10 · 2.3 · A readable failure

**D3-10a** The default formatted traceback includes the note and `__notes__` contains it. The ordinary exception message remains unchanged.

**D3-10b** A bare raise propagates the active failure. Explicitly raising the variable adds a traceback entry for that raise location.

## D3-11 · 2.3 · Crossing a boundary

**D3-11a** Raise the new CatalogError from the caught exception. Its `__cause__` points to the original ValueError.

**D3-11b** It suppresses default display of context. The prior exception remains accessible through `__context__` and messages may still contain private data.

## D3-12 · 2.4 · Several broken records

**D3-12a** A residual group with both TypeErrors propagates. Handling the ValueError subgroup leaves the rest unresolved.

**D3-12b** Matching retains the nested structure. The child group occupies one slot while representing two leaves. Traverse the subgroups to count individual errors.

## D3-13 · 3.1 · Two snapshots

**D3-13a** For ordinary lists, memoization preserves the shared reference inside the copy. The original list remains separate.

**D3-13b** The append affects only the new outer container. Clearing the shared inner row affects both views.

## D3-14 · 3.2 · Reopening the archive

**D3-14a** Loading can execute code before any dictionary check. Request bounded data in a format such as JSON and validate the schema before use.

**D3-14b** Read the dictionary, change zoom, assign the dictionary back under the same key, close, reopen and check the persisted value.

## D3-15 · 3.3 · Reading a row

**D3-15a** The first has an explicit empty string for zone. The short row receives None as the default rest value.

**D3-15b** Use csv.writer and csv.reader on a text stream opened with newline set to the empty string. Compare the reconstructed field to the full original title.

## D3-16 · 3.3 · A nested message

**D3-16a** The inner id dictionary arrives first. Its replacement becomes the value of sky when processing the outer object.

**D3-16b** The standard encoder raises TypeError. Pass a default callable that returns approved fields for Star and raises TypeError for unsupported objects.

## D3-17 · 3.3 · An exhibit tree

**D3-17a** Use `star.get('id')` for v and `star.text` for Vega. The identifier is an attribute, separate from the text node.

**D3-17b** A childless element can test false despite being present. Element truth testing is deprecated in 3.12. None checks absence explicitly.

## D3-18 · 3.4 · Type advice

**D3-18a** Use `list[float]` because ordinary true division on integers returns floats even when division is exact.

**D3-18b** True passes because bool subclasses int. Use `type(value) is int` for this strict input contract and check the permitted range separately.

## D3-19 · 3.5 · A record constructor

**D3-19a** `Show('Sky', zone=2)` works. `Show('Sky', 2)` raises TypeError because zone must be named.

**D3-19b** Pass the initialization-only input to `__post_init__` for conversion. It is a pseudo-field and absent from fields().

## D3-20 · 3.5 · A record’s identity

**D3-20a** No. Hiding a field from representation leaves its comparison flag enabled. Set compare=False to ignore that field for equality.

**D3-20b** An existing slot is writable unless frozen or otherwise restricted. The unknown attribute raises AttributeError because these instances have no dictionary.

## D3-21 · 3.6 · Leaving the dome

**D3-21a** B exits first and handles the failure. A exits next with three None values, assuming B raises no new exception.

**D3-21b** Use a finally block around the yield. Yielding a second time violates the single-yield contract and the manager raises RuntimeError.

## D3-22 · 4.1 · A read-only sky

**D3-22a** Yes to visibility and no to deletion. The proxy is a live read-only view and rejects item deletion.

**D3-22b** The nested list accepts append. Tuple item assignment fails and hashing raises TypeError because the list is unhashable.

## D3-23 · 4.2 · Label boundaries

**D3-23a** Use `[A-Z]{2}-[0-9]{3}` with fullmatch. Searching inside `xAB-123` would accept a fragment despite the extra prefix.

**D3-23b** Yes. Unicode decimal digits match by default. Use `[0-9]` or apply the ASCII flag to the digit pattern.

## D3-24 · 4.2 · Capturing a sector

**D3-24a** It returns `[('A', '1'), ('B', '2')]`. Remove both capturing groups to return the complete matches.

**D3-24b** `[EW]([0-9]+)` matches each direction but captures only the digits. findall returns the strings 12 and 3.

## D3-25 · 4.3 · On the display

**D3-25a** The output is the string 0007. The integer remains 7 because formatting creates a separate representation.

**D3-25b** The first delegates to the custom format hook. The second formats a str, whose formatter rejects km with ValueError.

## D3-26 · 4.4 · Text at the boundary

**D3-26a** substitute raises KeyError for zone. safe_substitute yields `Luna / $zone`, leaving the missing field visible.

**D3-26b** Escape the value to `A&amp;B` for the HTML text node. Neither mechanism automatically handles that context. A t-string renderer can process interpolations separately.

## D3-27 · 5.1 · Reading proposals

**D3-27a** Look for acceptance, implementation and version-specific documentation or a controlled runtime check. A draft alone establishes no available feature.

**D3-27b** Handle only an expected missing resource with a documented fallback. Surface corruption with actionable context so errors cannot silently erase the schedule.

## D3-28 · 5.2 · Spaces and lines

**D3-28a** `def slot(x: int = 2, y=3):` uses spaces around the annotated default and none around the unannotated default.

**D3-28b** Use implicit continuation within parentheses, with each argument indented on its own line and the closing parenthesis aligned with the start of the call.

## D3-29 · 5.2 · Names in public

**D3-29a** Use `load_sky` for a function and `SkyMap` for a class. Add a leading underscore to indicate a nonpublic module helper if appropriate.

**D3-29b** Calls passing ZoneID by name could fail. Keep the public parameter while using a local alias and test a call with the existing keyword.

## D3-30 · 5.3 · Useful documentation

**D3-30a** The function has no docstring and __doc__ is None. Put the documentation string first in the body.

**D3-30b** For example, `"""Return the next visible star."""`. For a multiline version add a blank line, describe the failure condition and end with quotes on a separate line.

## D3-31 · 5.4 · Choosing a tool

**D3-31a** Use a formatter such as Black for layout and a linter such as Ruff with F401 enabled for unused imports.

**D3-31b** Check the minimum count at runtime and add a negative test. The int type includes negative values and says nothing about the business range.

## D3-32 · 5.4 · Reviewing warnings

**D3-32a** Test registration in a fresh process with and without the import. A cached module can conceal a missing side effect.

**D3-32b** A narrow suppression leaves the rule active elsewhere. A project-wide ignore could hide unrelated regressions. Record the reason beside the exception.

## D3-33 · 5.5 · What ran?

**D3-33a** The false edge bypassing the surcharge has no evidence. Add zero and assert the base amount, then check any separate negative-input contract.

**D3-33b** No input reaches that line. Check intent, remove dead code or repair the control flow and test the newly reachable behavior.

## D3-34 · 6.1 · A message in transit

**D3-34a** Keep buffered bytes and the declared length. Continue until that many payload bytes arrive, retaining any surplus for the next message. Treat early EOF as truncation.

**D3-34b** It cannot yet distinguish loss from delay or reordering. Sequence numbers and a documented timeout or freshness rule help classify later packets.

## D3-35 · 6.2 · Interpreting a response

**D3-35a** No. This is a 2xx success with no content. Check the status before attempting to parse a representation.

**D3-35b** Only 89 is fresh. The freshness lifetime must exceed current age. At equality the representation is stale.

## D3-36 · 6.3 · Resource state

**D3-36a** No. The intended effect is the same because show 4 is absent after both requests. Identical status codes are unnecessary.

**D3-36b** The first request may have succeeded. Reconcile using a request identifier or a server-supported idempotency key before recreating the booking.

## D3-37 · 6.4 · Binding data

**D3-37a** Use `db.execute('SELECT id FROM shows WHERE name = ?', ("O'Neil",))`. The comma creates the one-value tuple and binding handles the quote.

**D3-37b** A bound value is data and cannot select an SQL identifier. Map approved choices to fixed query strings and reject unknown sorts.

## D3-38 · 6.4 · Saving a transfer

**D3-38a** Raise a failure and roll back both steps as one transaction. Check both account states against their pre-transfer values, including the missing destination.

**D3-38b** The transaction manager can commit or roll back an open transaction. Close separately in a finally block or use an outer closing context.

## D3-39 · 6.5 · Selecting events

**D3-39a** Only ERROR. The logger rejects DEBUG first. The handler then rejects INFO but accepts ERROR.

**D3-39b** Propagation offers the record to both attached handlers. Keep the handler on one ancestor and allow propagation, or handle locally and stop propagation.

## D3-40 · 6.5 · Event context

**D3-40a** Use an event name, time, severity, opaque operation ID and a fixed reason code. Avoid exception payloads containing the request.

**D3-40b** Give each operation a different opaque ID. Inspect captured events after success and failure, ensure the second has only its own ID and clear context on exit.

## D3-41 · 7.1 · Integrating changes

**D3-41a** Review both diffs against the common base, combine the new limit and message, then test just below, at and above the limit before completing the merge.

**D3-41b** Check dependent commits and API differences. Apply only a compatible fix in isolation, run the regression case on the target branch and review the diff.

## D3-42 · 7.2 · Making a decision

**D3-42a** State the measured gain and loss of caption access. Recommend retaining the old renderer until an owner verifies captions on representative shows.

**D3-42b** Require a successful isolated restore with integrity checks before launch. The release owner should review elapsed time and recovered records against agreed limits.

## D3-43 · 7.3 · A narrow request

**D3-43a** Specify the synthetic fixture, inclusive limit, expected handling of 19, 20 and 21, and request proposed test text only. Prohibit changes and execution.

**D3-43b** Compare the documented input contract with real call sites in the synthetic project, including parsing boundaries. Add a representative test for each permitted type.

## D3-44 · 7.3 · Independent review

**D3-44a** An off-by-one error can agree with itself. Derive expectations from the inclusive limit and assert acceptance of 20 and rejection of 21.

**D3-44b** The assisted total is 44 minutes, four more than manual. Compare defect rates and equivalent workloads over more trials before making a broad recommendation.

## D3-45 · 7.4 · Responsible approval

**D3-45a** Use invented examples covering accepted and rejected formats. Any real access would need a documented purpose and authorization from the responsible data owner under policy.

**D3-45b** Record the source, version, purpose, unresolved license and integrity questions, reviewer and decision. Withhold approval until independently verified or replace the dependency.
