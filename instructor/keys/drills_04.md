# Stage 4 · Private practice feedback

Use after an independent attempt. Ask for the prediction and reasoning before giving feedback. Accept equivalent evidence. These exercises are ungraded. Review the linked workshop and try the other prompt on a later day.

## D4-01 · 1.1 · Which Python ran?

**D4-01a** The console has distinct prefixes. Check sys.executable in each process and the scheduled command’s interpreter path.

**D4-01b** Activation changes shell command lookup. The independent scheduler still uses its explicit executable.

## D4-02 · 1.2 · Candidate windows

**D4-02a** The intersection is 5 and 6. Only 5 has a compatible build.

**D4-02b** No. The tracker caps orbit at 6 while the new lower bound is 7. Change a requirement or isolate the services.

## D4-03 · 1.2 · A native dependency

**D4-03a** The processor architecture differs and the CPython 3.11 ABI is incompatible with this 3.12 target.

**D4-03b** Check the approved channel for compatible versions of both the extension and library. Verify actual loading on the target.

## D4-04 · 1.3 · What shipped?

**D4-04a** Compare the wheel listing and RECORD with the installed file inventory and the path of the imported sky package.

**D4-04b** No. Build metadata can embed the description. Check whether a separate runtime resource was promised.

## D4-05 · 1.4 · One version owner

**D4-05a** Use name, version and requires-python in [project] with values dome, 3.2 and >=3.12 as strings. The backend belongs in [build-system].

**D4-05b** Declare version dynamic, configure the backend source and include that file in the sdist. Compare resolved versions in both artifacts.

## D4-06 · 1.4 · Promotion checklist

**D4-06a** Signer identity fails policy. Confirm the source and workflow and obtain approved evidence for the exact bytes before promotion.

**D4-06b** The destination needs separate authorization. A rebuilt file also needs its own digest-bound evidence.

## D4-07 · 2.1 · Entering a helper

**D4-07a** Step can enter the helper. Next normally waits for the next line or return in the current frame.

**D4-07b** Return stops as the current function returns. Continue may run on to the later breakpoint or termination.

## D4-08 · 2.1 · A precise stop

**D4-08a** Use `tbreak 44, frame_no > 600`. It disappears after the qualifying hit.

**D4-08b** Use `disable 2`, then `enable 2` and finally `clear 2`.

## D4-09 · 2.2 · Saved frames

**D4-09a** Use up twice, p site, then down twice. Confirm the path with where.

**D4-09b** It allows inspection of saved Python frames and values. It cannot resume the failed computation.

## D4-10 · 2.2 · Tracing scope

**D4-10a** It sees the call but requests no local tracing for the subsequent lines and return in that frame.

**D4-10b** Frames retain references to locals. Save only an immutable summary such as a function name and count.

## D4-11 · 2.3 · After cleanup

**D4-11a** Changes are +36 and −25 KiB. The remaining difference is +11 KiB, insufficient by itself to prove a leak.

**D4-11b** No. Start tracing with more frames before repeating the workload and group snapshots by traceback.

## D4-12 · 2.4 · Where did time go?

**D4-12a** Average total is 8 ms and child time is (240 − 60) / 30 = 6 ms.

**D4-12b** Measure waits by phase. The gap alone cannot identify a slow device or prove a particular function is at fault.

## D4-13 · 2.4 · Allocation volume

**D4-13a** Render accounts for 70%. Parent width already includes descendants, so adding both double-counts the subtree.

**D4-13b** Profile temporary buffers, compare a reuse strategy on identical input and verify equal output, peak memory and allocation volume.

## D4-14 · 3.1 · Scanner bytes

**D4-14a** The tag gives 410a. The four text characters encode as 36353130.

**D4-14b** 002A. Uppercase hexadecimal makes 2A and zero padding fills the width of four.

## D4-15 · 3.2 · Memory per reading

**D4-15a** The difference is 36 bytes per reading. Hold record count, input values and observation point fixed.

**D4-15b** It can omit referenced objects. For ordinary records also account for separate attribute dictionaries.

## D4-16 · 3.2 · Inherited storage

**D4-16a** Yes, the inherited instance dictionary can still hold color. Lens uses the slot.

**D4-16b** Give both empty slots so neither introduces a dictionary or a competing data layout.

## D4-17 · 3.3 · Binding a correction

**D4-17a** The nearest enclosing function binding becomes 11. The global remains 2.

**D4-17b** Global makes the module value 5 and leaves 8 alone. Without a declaration the local read before assignment raises UnboundLocalError.

## D4-18 · 3.3 · Deferred optics

**D4-18a** If no code requests optics or imports it another way, this run can end without seeing the missing dependency.

**D4-18b** Attribute lookup can invoke the hook. The underlying dictionary raises KeyError on a missing key.

## D4-19 · 3.4 · Public names

**D4-19a** Use `__all__ = ['plot']`. Explicit access to an existing attribute remains possible.

**D4-19b** A custom __dir__ can advertise both while a star import gets plot alone. Misaligned lists can confuse users about supported names.

## D4-20 · 4.1 · A reader protocol

**D4-20a** A Protocol may declare `def read(self, channel: int) -> str: ...`. Compatible providers can conform structurally.

**D4-20b** Yes. The wider input accepts every integer and a more specific textual result satisfies the output guarantee.

## D4-21 · 4.2 · Missing method

**D4-21a** Construction can succeed because the name is concrete. Passing a target to that method fails with TypeError.

**D4-21b** The instance check can succeed. Registration adds no inherited helper implementation or signature check.

## D4-22 · 4.3 · Filter order

**D4-22a** The order is View, A, B, End, object. The cooperative chain returns ABZ.

**D4-22b** The output becomes AZ. Explicit dispatch bypasses B even though B is still in the MRO.

## D4-23 · 4.3 · Creation order

**D4-23a** The prepared value yields size 12. The later assignment changes limit to 9 without recomputing size.

**D4-23b** No. The selected metaclass must be a subtype of both candidates. A compatible combined metaclass can meet this condition.

## D4-24 · 4.4 · Duplicate plugin

**D4-24a** Check membership before inserting. Reject the duplicate and leave the original entry intact.

**D4-24b** The registry can retain the original class. Register the final replacement in an outer decorator after transformation.

## D4-25 · 4.4 · Supplying a default

**D4-25a** Metaclass __prepare__ supplies the initial mapping. The subclass hook runs after the body has executed.

**D4-25b** The hook can consume an owner keyword, forward remaining keywords and set the attribute without introducing another metaclass constraint.

## D4-26 · 5.1 · Read both directions

**D4-26a** The pauses yield 2, then 7, then 5. Each sent number supplies the waiting expression.

**D4-26b** TypeError. Use next on the generator or send None to reach its first pause.

## D4-27 · 5.1 · Returning from a stream

**D4-27a** 4 and 18. The inner return feeds the delegation expression without becoming another ordinary yield.

**D4-27b** The exception reaches the suspended inner generator, whose return makes the next outer yield 6.

## D4-28 · 5.2 · Run boundaries

**D4-28a** ABBAA gives A1 B2 A2. Sorting first gives A3 B2.

**D4-28b** Both groups share a source. Consume the first group immediately or materialize it before advancing.

## D4-29 · 5.2 · Two scaling plans

**D4-29a** Use `partial(multiply, 3)` or a curried `scale(3)` returning a function of value. Both yield 18.

**D4-29b** The products are 6, 5, 8. Running sums are 6, 11, 19. The seeded final sum is 29.

## D4-30 · 5.3 · A small cache

**D4-30a** There are two hits and four misses. The last two keys are C and B, with B newest.

**D4-30b** Lists are unhashable. An ordered immutable tuple of hashable codes works if the function depends only on those values.

## D4-31 · 6.1 · Import limits

**D4-31a** Reject by byte length before decoding. The cap applies to the received bytes even if trimming could shorten the record.

**D4-31b** Reject bool with an exact integer type check. Use an object pairs hook to reject duplicates before the mapping loses them.

## D4-32 · 6.1 · Storage choices

**D4-32a** Loading can execute code before validation. Accept bounded data such as JSON and validate its full structure and permitted values.

**D4-32b** Use `SELECT n FROM visits WHERE site = ?` with `(site,)`. Choose between prewritten ordered variants from a fixed mapping.

## D4-33 · 6.2 · Verifier maintenance

**D4-33a** Deny access. A failed candidate has not been verified and cannot be used for a verifier update.

**D4-33b** Use a conditional update tied to the verified record version. Preserve a newer record if the comparison fails.

## D4-34 · 6.2 · Recoverable notes

**D4-34a** A digest alone provides no confidential recovery or keyed proof. Assess authenticated encryption such as Fernet against policy and key controls.

**D4-34b** The creation timestamp is visible. Check the metadata policy before accepting this format.

## D4-35 · 6.3 · Audit coverage

**D4-35a** Hold promotion, identify the gap and obtain current advisory evidence for the missing dependency and complete inventory.

**D4-35b** Route the possible exposure to the responsible owner for investigation and rotation if needed. Replace dynamic evaluation with permitted choices. Omit sensitive literals.

## D4-36 · 7.1 · Waiting or computing

**D4-36a** Waiting can overlap on one thread. This does not demonstrate simultaneous Python bytecode execution.

**D4-36b** Separate interpreters allow CPU parallelism subject to overhead. Threads share the interpreter lock and may offer little speedup here.

## D4-37 · 7.2 · Message accounting

**D4-37a** One acknowledgment remains. Join waits until the unfinished task count reaches zero.

**D4-37b** Call task_done once in finally for that retrieved job. Report the failure independently so acknowledgment cannot be mistaken for success.

## D4-38 · 7.2 · Lock inversion

**D4-38a** Each waits for a lock held by the other. Require both to acquire A then B and release reliably.

**D4-38b** The missing resource is an available worker. Move orchestration outside the occupied pool or perform the dependent step directly.

## D4-39 · 7.3 · Process messages

**D4-39a** The worker may wait for buffered data to flush. Drain the expected result with a deadline before joining.

**D4-39b** The closed peer can signal readiness without data. Mark the expected reply missing and withhold the incomplete report.

## D4-40 · 7.3 · Process state

**D4-40a** Both could read the same old value. Hold `counter.get_lock()` across the entire read, increment and write.

**D4-40b** Both conditions must pass. Hold the result, record the abnormal exit and clean up before a fresh run.

## D4-41 · 7.4 · Task outcomes

**D4-41a** Successful gather returns E, N, S in argument order regardless of completion order.

**D4-41b** No. The exception propagates while siblings can continue. Explicitly manage their cancellation and await cleanup where required.

## D4-42 · 7.4 · Start spacing

**D4-42a** Starts at 0, 0.3 and 0.6 seconds satisfy both constraints. The first slot is free by 0.4.

**D4-42b** The combined deadline expires during the fetch. A fetch-only timer permits the full 2.5 seconds under these assumptions.

## D4-43 · 8.1 · Gateway contract

**D4-43a** Call start_response with status and headers before sending body data and yield encoded bytes from the iterable.

**D4-43b** Send response start, then two HTTP response body events with True then False for more_body.

## D4-44 · 8.2 · Request decisions

**D4-44a** The integer 20 passes. The integer 21 exceeds the limit and the string fails strict typing.

**D4-44b** The body fits the schema. An independent permission check should refuse North with a forbidden response.

## D4-45 · 8.2 · Metadata wrapper

**D4-45a** Filter ID entries from the pair list, preserve other pairs in order and append the authoritative ID.

**D4-45b** Delegate scope, receive and send unchanged. Avoid synthesizing or modifying HTTP headers for a lifecycle event.

## D4-46 · 8.3 · Blocked loop

**D4-46a** One second divided by 0.025 seconds gives 40 requests per second.

**D4-46b** Use at most eight active reader calls in a bounded executor, limit pending work and time out admission rather than blocking the loop.

## D4-47 · 8.3 · Context lifetime

**D4-47a** The task sees X because the context is normally copied at task creation.

**D4-47b** Interleaving tasks share thread state. Use ContextVar and reset the token from set in a finally block.

## D4-48 · 8.4 · Trace continuity

**D4-48a** B has trace T and parent A. C has trace T and parent B when the current span is propagated.

**D4-48b** Inspect injection at the sender and extraction and parent selection at the receiver. A label cannot encode the required span relationship by itself.

## D4-49 · 8.5 · Log workload

**D4-49a** 240 records per second times 125 microseconds gives 30,000 microseconds or 0.03 CPU seconds per second.

**D4-49b** The backlog grows at 60 records/s and fills in 15 seconds. Monitor depth, drain rate and lost records.

## D4-50 · 8.5 · Evidence budget

**D4-50a** Expect 3,000 retained records or 1.8 million bytes, equal to 1.8 decimal MB per minute.

**D4-50b** Capture a fresh context for the worker or propagate the trace carrier explicitly. Temporarily increase targeted sampling while independently retaining required outcomes.
