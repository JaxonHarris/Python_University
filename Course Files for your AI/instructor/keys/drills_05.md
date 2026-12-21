# Stage 5 practice feedback

Instructor use only. Review the attempt first. Accept equivalent reasoning and clearly stated assumptions.

## D5-01 · 1.091 · A seat at the workshop

**D5-01a** Use can_seat(remaining, party_size) returning a bool. Keep the read and print outside so the rule is testable with numbers alone.

**D5-01b** Both call the same party_size <= remaining rule. Two guests with two seats should pass through both paths.

## D5-02 · 1.091 · Changing delivery

**D5-02a** The eligibility decision depends only on seat and party counts. A printer failure concerns delivery and says nothing about capacity.

**D5-02b** Return a stable outcome and translate it in the display layer. Language changes leave decisions intact.

## D5-03 · 1.092 · Substitute a reader

**D5-03a** Supply a mapping lookup with A and B holding different counts. Request B and check for its distinct value.

**D5-03b** Zero is a successful observation of a full room. A timeout leaves capacity unknown and needs a separate outcome.

## D5-04 · 1.092 · Observe calls

**D5-04a** Use a reader that records every call. Check both the invalid result and an empty call log.

**D5-04b** Replace the global dependency with a failing stub and inject a known successful fake. Check the fake was called and its result used.

## D5-05 · 1.093 · Audience limits

**D5-05a** Construct a fresh two-field object with room and status. Neither email nor fee serves the sign.

**D5-05b** Add a synthetic private_note to input and assert exact output keys. Removing known exclusions lets new fields through.

## D5-06 · 1.094 · Version gates

**D5-06a** bool subclasses int and True equals 1. Require type(v) is int before comparing the value.

**D5-06b** Reject as missing version. Shape alone cannot establish which semantics apply.

## D5-07 · 1.094 · Reject ambiguity

**D5-07a** Use -1 for the bound and the string "3" for type. Neither satisfies the contract.

**D5-07b** Flag unsupported version and skip conversion. Familiar keys could have changed units.

## D5-08 · 1.095 · Canonical records

**D5-08a** Both yield free=12 after subtracting occupied from total for A. Compare the same room and observation time.

**D5-08b** Use strip then upper to obtain A07. Integer conversion would discard the significant zero.

## D5-09 · 1.095 · Preserve meaning

**D5-09a** It turns unknown availability into a claim that the room is full. Report missing data separately.

**D5-09b** Reject the contradictory counts. Clamping hides the upstream error behind a plausible full status.

## D5-10 · 1.096 · Replay before switching

**D5-10a** They could disagree on which rooms are open. Compare normalized results per room on one frozen input set.

**D5-10b** Replay identical captured records through both. Time-dependent occupancy otherwise confounds the comparison.

## D5-11 · 1.097 · Name the interval

**D5-11a** End-to-end takes 15 ms and processing 8 ms. The first interval includes 7 ms of waiting.

**D5-11b** Use differences from time.perf_counter_ns() or a monotonic equivalent. Calendar corrections should not reverse elapsed time.

## D5-12 · 1.097 · Units and boundaries

**D5-12a** 2.5 ms. Each millisecond contains one million nanoseconds.

**D5-12b** No. The timed region excludes opening and may benefit from warm caches. Include the intended cold path and document setup.

## D5-13 · 1.098 · Rank versus index

**D5-13a** Ceiling of 0.95 times 20 gives rank 19. Subtract one for index 18.

**D5-13b** Sorted values are 2, 3, 5, 8. Ceiling of 3.8 selects rank 4, the maximum of this small sample.

## D5-14 · 1.098 · Evidence at the tail

**D5-14a** Show unavailable and n=0. No observed rank exists and zero falsely suggests instant service.

**D5-14b** Rank 95 is 6 ms and maximum is 900 ms. The percentile alone hides five severe delays.

## D5-15 · 1.099 · Comparable workloads

**D5-15a** Replay the same 40 searches and 10 bookings in the same order with equivalent starting state. This preserves mix and sequence.

**D5-15b** Include representative expensive operations in both runs and compare by type as well as overall. The original mix favored the candidate.

## D5-16 · 1.100 · Tick order

**D5-16a** Three. The service opportunity occurred before any jobs were present and unused capacity does not carry forward.

**D5-16b** Four wait. Three depart from five and two arrive.

## D5-17 · 1.100 · Sustained demand

**D5-17a** Twenty jobs. Each minute adds two more than service removes.

**D5-17b** No. Six arriving together followed by none average three across two ticks and can exceed a single service opportunity.

## D5-18 · 1.101 · Oldest first

**D5-18a** A, B, C depart and D remains. New arrivals join the rear.

**D5-18b** append adds to the right and popleft removes the oldest on the left. Using pop would serve the newest.

## D5-19 · 1.101 · Waiting time

**D5-19a** Tick 7. The jobs ahead leave on ticks 5 and 6.

**D5-19b** Strict FIFO is lost. A continuous stream of small tickets could starve larger jobs.

## D5-20 · 1.102 · Full queue

**D5-20a** Two enter the two vacancies and three are rejected. Four remain waiting.

**D5-20b** No. It evicts accepted work. Check for space before appending in the single-threaded model and report rejection.

## D5-21 · 1.102 · Account for overload

**D5-21a** Two. Starting depth plus attempts minus service and final depth gives 2 + 9 − 5 − 4.

**D5-21b** Report rejected attempts divided by all attempts, here 50%. Accepted-only timing excludes visitors denied entry.

## D5-22 · 2.103 · Define a visit

**D5-22a** 180 of 200, or 90%. Include all visitor outcomes and exclude staff probes.

**D5-22b** One success in one request. Attempt counts belong in a separate diagnostic measure.

## D5-23 · 2.103 · Define success

**D5-23a** The first fails correctness. The second meets both requirements because the time bound is inclusive.

**D5-23b** Compare distinct incoming visitor IDs at admission with completed IDs. Requests without replies would otherwise disappear.

## D5-24 · 2.104 · Whole failures

**D5-24a** One. The allowance is floor of 399 divided by 200. Two would exceed 0.5%.

**D5-24b** Three remain because the allowance is 12 and nine have been used.

## D5-25 · 2.104 · Exact comparisons

**D5-25a** Use 200*g >= 199*n. Cross multiplication preserves the boundary without rounding.

**D5-25b** No. One failure exceeds 199/200 allowed failures. Compare exact counts before formatting.

## D5-26 · 2.105 · Unknown outcomes

**D5-26a** Yes. Four to seven failures are possible against a limit of five. Recover missing evidence before certifying success.

**D5-26b** Set difference identifies missing B. A separate duplicate check flags repeated A, so row totals alone are insufficient.

## D5-27 · 2.106 · Classify failures

**D5-27a** Only the timeout may be transient. The invalid code needs correction before resubmission.

**D5-27b** It could create a second booking. Reconcile the outcome or use an established replay-safe operation key.

## D5-28 · 2.106 · Attempt limits

**D5-28a** Timeout after three calls. The fourth result is outside the attempt budget.

**D5-28b** Nine if each outer attempt exhausts three inner attempts. Centralize the budget to limit amplification.

## D5-29 · 2.107 · One deadline

**D5-29a** 25 ms remain. Both work and waiting consume the original allowance.

**D5-29b** No. The combined 45 ms cannot fit. Stop before spending time on a futile pause.

## D5-30 · 2.107 · Check again

**D5-30a** Skip the call because there is no time remaining. Recheck on dispatch.

**D5-30b** Each call can consume a fresh 50 ms, up to 150 ms plus gaps. Compute one deadline at entry and share it.

## D5-31 · 2.108 · Recovery probes

**D5-31a** Only the one at 60. The pause still applies at 59.

**D5-31b** The dependency has yet to demonstrate recovery. Renew the pause to avoid a burst of failing calls.

## D5-32 · 2.109 · Repeat identity

**D5-32a** Distinct purchases would collide. Use a unique identifier for each intended purchase and preserve it across retries.

**D5-32b** The receiver sees independent operations and cannot recognize an already committed request.

## D5-33 · 2.109 · Conflicting intent

**D5-33a** Signal a conflict and leave state unchanged. The new payload does not match the original intent.

**D5-33b** Store the relevant canonical request fields or their stable fingerprint with the key. Compare those fields before reusing a result.

## D5-34 · 2.110 · All or nothing

**D5-34a** The original seat count and absence of the new reservation. Both writes belong to one transaction.

**D5-34b** The earlier change is already durable. Keep both writes in one transaction until they can commit together.

## D5-35 · 2.110 · Failure checks

**D5-35a** Read the unchanged seat count and verify no reservation or replay row survived. This tests durable state beyond local variables.

**D5-35b** Partial writes might commit. Let the failure reach the transaction manager or explicitly roll back before reporting it.

## D5-36 · 2.111 · Reply lost

**D5-36a** Return the stored confirmation for B7 without reducing seats again. The committed record establishes success.

**D5-36b** The write may have rolled back or committed before reply loss. A missing reply cannot distinguish these states.

## D5-37 · 2.112 · Detect worsening

**D5-37a** Counts triple but the rate falls from 4% to 2%. Report volume alongside rates.

**D5-37b** Eight new failures among 400 gives 2%. Subtract snapshots before dividing.

## D5-38 · 2.112 · Bound the labels

**D5-38a** Use fixed categories such as success, rejected and timeout. Unique ticket labels grow with traffic.

**D5-38b** No. The reset breaks continuity. Split at the restart with supporting readings or flag incomplete evidence.

## D5-39 · 2.113 · Event order

**D5-39a** No. Event time puts the timeout first. Receipt order would give a misleading sequence.

**D5-39b** Record both timestamps and the spike magnitude as observations. Treat causation as a hypothesis requiring comparison or reproduction.

## D5-40 · 2.113 · Clock uncertainty

**D5-40a** No. Their possible time intervals overlap. Seek a shared sequence or a trusted clock.

**D5-40b** Use one request ID plus distinct attempt numbers. They connect the sequence without counting extra visitors.

## D5-41 · 2.114 · Confirm recovery

**D5-41a** No. No requests exercised the path. Check representative probes and a populated observation window.

**D5-41b** No. Exactly 2% breaks the strictly-below sequence and only one qualifying window follows.

## D5-42 · 2.115 · Inject one fault

**D5-42a** Inject a fake reader that raises TimeoutError and assert the controlled unavailable outcome. This exercises the path deterministically.

**D5-42b** Use a patch context covering only the simulated call. Exiting restores the original dependency even after exceptions.

## D5-43 · 2.115 · Check the control

**D5-43a** Run the same request through a successful fake and check the expected room. This separates fault handling from a broken setup.

**D5-43b** Either change could explain failure. Hold the valid input fixed while varying the injected fault.

## D5-44 · 2.116 · Paired outcomes

**D5-44a** A regresses and C improves. The equal total hides changed behavior.

**D5-44b** No. Flag the missing result and resolve it before claiming matched coverage. Dropping it could hide a failure.

## D5-45 · 2.116 · Decision threshold

**D5-45a** Hold the candidate. One regression violates the explicit gate despite net improvement.

**D5-45b** Compare their outputs with trusted expected results. Both implementations may share the same defect.

## D5-46 · 2.117 · Reader fallback

**D5-46a** Stored v2 records would be unreadable. Establish compatible output or a verified conversion before release.

**D5-46b** Use a mixture with known expected values for each version. Check the fallback reads both accurately.

## D5-47 · 2.117 · Rehearse reversal

**D5-47a** A failed read or wrong value on a newly written record shows the fallback cannot interpret current state.

**D5-47b** A valid open room may appear full. Assert exact semantic results including a known positive count.

## D5-48 · 3.118 · Copies in transit

**D5-48a** Follow file to view and file to export to chart. Check whether each destination stores age or only derived totals.

**D5-48b** Inspect old exports, downstream extracts and any saved copies. A changed exporter affects future output only.

## D5-49 · 3.118 · Derived data

**D5-49a** Record the source year, the transformation and the stored band or aggregate separately. The raw field and its derivatives have different exposure.

**D5-49b** Add the error path from input to diagnostic logs and identify their readers and retention. Failures create copies too.

## D5-50 · 3.119 · Purpose test

**D5-50a** Shift alone per attendance record suffices for grouping and counting. Neither personal field contributes.

**D5-50b** Identify a present decision and demonstrate why it requires the field and cannot use a less detailed alternative.

## D5-51 · 3.119 · Separate audiences

**D5-51a** Each audience would receive unnecessary information. Produce separate views limited to each purpose.

**D5-51b** Recipients can inspect or copy individual bookings even though totals suffice. Aggregate at the source.

## D5-52 · 3.120 · Rare combinations

**D5-52a** Only (art,PM) has frequency one. The individual values art and PM each occur multiple times.

**D5-52b** No. Someone with outside knowledge of room and shift could narrow the row to one person.

## D5-53 · 3.121 · Build a projection

**D5-53a** Build a new dictionary selecting those two keys explicitly. New fields then stay out automatically.

**D5-53b** Zero would turn missing evidence into an observed empty room. Validate presence or require direct key lookup.

## D5-54 · 3.121 · Private leftovers

**D5-54a** Compare the original mapping with a snapshot after projection. Removing source keys changes the original.

**D5-54b** The value can contain unapproved details. Validate the expected scalar type and shape before exporting.

## D5-55 · 3.122 · Date arithmetic

**D5-55a** May 4, 2027. Ten days reach April 30 and four more reach May 4.

**D5-55b** Due. An inclusive comparison includes equality, so a strict greater-than check would be a day late.

## D5-56 · 3.122 · Review triggers

**D5-56a** No. Carry the original creation date forward under this rule. Recopying would otherwise extend retention indefinitely.

**D5-56b** No. Flag missing evidence for review. Its age cannot be calculated from the supplied data.

## D5-57 · 3.123 · Scope of proof

**D5-57a** No matches in the checked desk file. Archive status remains unknown because it could not be checked.

**D5-57b** Compare checked stores against a required inventory and flag missing coverage. Zero checks provide no evidence of removal.

## D5-58 · 3.123 · Recheck copies

**D5-58a** Record a remaining match in the export and keep the review open. The primary result alone is insufficient.

**D5-58b** Place it in a controlled fixture and verify detection in the intended field. This catches scanners that always report zero.

## D5-59 · 4.124 · Limit the route

**D5-59a** Offer a staffed reservation channel without claiming to change anything. The request is outside its public information scope.

**D5-59b** Refer the mixed request to staff. The refund component requires authority the router lacks.

## D5-60 · 4.124 · Define the output

**D5-60a** Offer a booking availability link or desk contact. Selecting a route cannot reserve a seat.

**D5-60b** Pair a location request with a request to relocate a class. Shared words should not confer permission to change a booking.

## D5-61 · 4.125 · Repeatable baseline

**D5-61a** No. start contains art. Compare whole normalized tokens to avoid the accidental match.

**D5-61b** Abstain on equal top scores. Reverse category order and confirm the same abstention, avoiding order-dependent ties.

## D5-62 · 4.125 · Freeze the rules

**D5-62a** Evaluation examples influenced tuning. Freeze the rules and score on untouched cases for independent evidence.

**D5-62b** Compare "hours" with " HOURS ". Both should reach the same route after stripping and case normalization.

## D5-63 · 4.126 · Abstain usefully

**D5-63a** Abstain. The lead is only two despite a high top score.

**D5-63b** Ask which program or location they mean and offer the desk. A concrete next step makes uncertainty actionable.

## D5-64 · 4.127 · Rank candidates

**D5-64a** The map scores two versus one. Repeated occurrences count once under distinct overlap.

**D5-64b** Word overlap indicates relevance only. Scope checks must still establish applicability before answering.

## D5-65 · 4.127 · No useful match

**D5-65a** No candidate has lexical support. Request clarification or offer a human route instead of relying on list order.

**D5-65b** Use paired queries with both terms and unrelated controls. Check improved retrieval and new false matches on the same set.

## D5-66 · 4.128 · Effective window

**D5-66a** No. The upper bound excludes July 1, so seek an applicable successor.

**D5-66b** No, absent a precedence rule. Escalate the conflict because an identifier alone does not establish authority.

## D5-67 · 4.128 · Scope before use

**D5-67a** A valid source covering the south studio or all studios. Current dates cannot establish geographic scope.

**D5-67b** No. Approval and effective dates serve different purposes. Check the requested service date.

## D5-68 · 4.129 · Support each claim

**D5-68a** Keep Tuesday entry only. Parking requires its own supporting statement.

**D5-68b** Associate each claim with the specific record version and supporting passage. A changing home page loses that trace.

## D5-69 · 4.130 · Matrix counts

**D5-69a** TP 9, FN 3, FP 4, TN 14. Each actual class splits into detected and misclassified cases.

**D5-69b** False negatives. The true positive class was predicted negative.

## D5-70 · 4.130 · Reconstruct a table

**D5-70a** Five false positives remain among predictions and ten false negatives remain among actual positives.

**D5-70b** The cells total 23. Reconcile the missing prediction before interpreting rates.

## D5-71 · 4.131 · Different denominators

**D5-71a** Precision is 8/10 or 80%. Recall is 8/16 or 50%. The denominators are referrals and actual need respectively.

**D5-71b** Precision has zero predicted positives and is undefined. Recall is zero out of five.

## D5-72 · 4.131 · Choose a measure

**D5-72a** Recall. It divides true positives by all cases actually needing help.

**D5-72b** All flagged cases, true plus false positives. This is the denominator for precision.

## D5-73 · 4.132 · Coverage and cost

**D5-73a** Coverage is 72/90 or 80%. Answered accuracy is 63/72 or 87.5%.

**D5-73b** A costs 19 and B costs 17. B has lower cost under these assumptions even with more deferrals.

## D5-74 · 4.133 · Channel counts

**D5-74a** 48 plus 10 gives 58 of 80 or 72.5%. Email leads by 30 percentage points.

**D5-74b** Kiosk has the higher rate at 90% versus 80%. Desk solves more cases because volume is higher.

## D5-75 · 4.133 · Changing mix

**D5-75a** Yes. The higher rate receives more weight. Report channel-specific rates and volumes alongside the total.

**D5-75b** Zero volume makes the denominator zero. Show unavailable with the count to distinguish it from observed failures.

## D5-76 · 4.134 · One changed label

**D5-76a** From 60% to 80%, a 20 percentage point increase. Each observation weighs one fifth.

**D5-76b** The rates rise by 10 and 0.5 percentage points respectively. Small samples are more sensitive to individual labels.

## D5-77 · 4.134 · Sparse evidence

**D5-77a** Show 2/2, identify the tested cases and request broader evidence. Two successes cannot establish reliable general performance.

**D5-77b** Review the changed case and gather more comparable windows. One outcome accounts for the full 25-point drop.

## D5-78 · 4.135 · Investigate drift

**D5-78a** Replay both versions on matched ordinary and festival cases. Compare within each group to isolate version effects.

**D5-78b** Align eligibility and outcome definitions across periods. A denominator change alone can move the reported rate.

## D5-79 · 4.136 · Real authority

**D5-79a** Give an authorized person a way to reroute or pause the case and record the correction. Visibility alone cannot remedy it.

**D5-79b** Assign a backup owner and escalation route with a response limit. A nominal review option otherwise leaves cases stranded.

## D5-80 · 4.136 · Deliver a correction

**D5-80a** Check the actual destination and visitor-facing outcome against the correction. A local edit alone may leave the old action in force.

**D5-80b** The disputed system can block its own correction. Provide an independent authorized review path.

## D5-81 · 4.137 · Trace an appeal

**D5-81a** Keep a synthetic case ID, decision time, original version and route, reason and appeal reference. Current behavior cannot reconstruct the prior decision alone.

**D5-81b** The original decision and sequence disappear. Preserve the initial event and append the dated review, reason and outcome.

## D5-82 · 4.137 · Close the loop

**D5-82a** A linked delivery or follow-up event with the corrected destination and time. Review approval only records authorization.

**D5-82b** Use distinct decision IDs for affected routes and separate appeal IDs linked to each decision. Counts then reflect both units.

## D5-83 · 4.138 · Selected feedback

**D5-83a** No. The 60% applies to appealed cases only. Visitors who appeal can differ from those who do not.

**D5-83b** Sample unappealed cases across channels and outcomes for independent review. Voluntary feedback misses people who never challenge a route.

## D5-84 · 4.138 · Follow-up evidence

**D5-84a** Include both meanings in similar sentences and one ambiguous case requiring clarification. Test the fix across these distinct intents.

**D5-84b** Check link visibility, attempted reviews and independent routing quality. Lower appeal volume may reflect the harder review path.

## D5-85 · 5.139 · Define the system

**D5-85a** The index and rules also determine visitor outcomes. Record their versions and responsible owners to reconstruct behavior.

**D5-85b** Yes. The handoff, capacity and decision authority determine whether a visitor receives help. Include them in the workflow.

## D5-86 · 5.139 · Inventory changes

**D5-86a** Record site, model version and document snapshot per deployment. A common model ID alone hides different evidence sources.

**D5-86b** Revisit intended use, excluded uses, affected people, data and decision authority. The new task changes the consequences and required controls.

## D5-87 · 5.140 · Control evidence

**D5-87a** Check the service date against record validity before answering. An expired-only fixture should trigger a handoff.

**D5-87b** For example, a shift lead pauses new pilot intake when the queue exceeds ten cases and directs work to a staffed fallback. Define who acts and when.

## D5-88 · 5.140 · Residual exposure

**D5-88a** A current notice for the wrong site passes the date check. Add a separate site check and corresponding fixture.

**D5-88b** Assign a role, define a measure and threshold, retain dated review results and specify escalation. This supports verification of actual action.

## D5-89 · 5.141 · Evidence freshness

**D5-89a** Hold approval until a fresh rehearsal passes. Historical success falls outside the required window.

**D5-89b** No. Obtain actual results against the acceptance criteria for the relevant version. Planning only demonstrates intent.

## D5-90 · 5.142 · Equal horizons

**D5-90a** A totals 1,200 and B totals 1,320. A costs 120 less over the year.

**D5-90b** After six months because six times 40 equals 240. Earlier months leave setup partly unrecovered.

## D5-91 · 5.142 · Hidden costs

**D5-91a** 1,500 units. Add 24 hours times 25 to the quoted cost.

**D5-91b** Add comparable required training to B and state the assumptions. Otherwise the totals cover different services.

## D5-92 · 5.143 · Staff capacity

**D5-92a** Demand is 180 minutes, leaving a 30-minute shortfall. A full queue cannot clear in the allotted time.

**D5-92b** 17 cases consume 119 minutes. One minute remains and cannot cover another full case.

## D5-93 · 5.143 · Sensitivity

**D5-93a** Demand rises from 200 to 300 minutes, an extra 100. The workload scales with referral volume.

**D5-93b** 204 minutes remain after subtracting 36. Use available time when checking feasibility.

## D5-94 · 5.144 · Brief the director

**D5-94a** Hold expansion until the shift lead secures 60 additional minutes or reduces scope and verifies capacity. Savings alone cannot clear the queue.

**D5-94b** Name the baseline, metric, observed change, sample, trade-off and requested decision. Readers can then evaluate the evidence and its limits.

## D5-95 · 5.145 · Trace the numbers

**D5-95a** Provide the frozen case IDs, expected labels, recorded outcomes, scoring rule and version. A reviewer can then recount nine successes in ten.

**D5-95b** The chart can change after approval. A snapshot ties the claim to the data used for that decision.

## D5-96 · 5.145 · Challenge provenance

**D5-96a** Compare snapshot identifiers and affected cases. Repeat checks on the proposed combination because retrieval can change.

**D5-96b** Compare included case IDs and exclusion rules. The shared numerator and different denominators suggest a coverage discrepancy.

## D5-97 · 5.146 · Version changes

**D5-97a** Replay affected terms, ambiguous cases and unrelated controls on both versions. The list can change routing independently of the model.

**D5-97b** Use the same documented rubric to rescore both on matched cases. Mixing definitions confounds the change.

## D5-98 · 5.146 · Separate causes

**D5-98a** Hold cases fixed and try old and new retrieval with each router version. The four combinations expose individual and joint effects.

**D5-98b** Restore the complete prior configuration in an isolated fixture and compare known outputs. Code alone may fail to recreate earlier decisions.

## D5-99 · 5.147 · Bound the pilot

**D5-99a** For example, use one staffed kiosk for one shift with the prior menu ready. Review results before expanding so exposure stays bounded.

**D5-99b** Restore the tested fallback, inform the responsible lead and verify visitor routing. The agreed stop condition has been reached.

## D5-100 · 5.147 · Defend a decision

**D5-100a** Six routine cases omit difficult conditions. Hold broad rollout and test ambiguous requests, failures and handoffs on a larger matched set.

**D5-100b** Hold until a repaired fallback passes a documented rehearsal against current records. Strong results on other gates cannot replace this requirement.
