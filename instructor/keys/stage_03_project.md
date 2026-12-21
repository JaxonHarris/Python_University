# Stage 3 portfolio · Instructor review

Use the five skill rows in the [student brief](../../lessons/stage_03/project.md). Review the work and its evidence manually. Do not run learner files unattended. The private model is [stage_03_circulation.py](stage_03_circulation.py) and the private extension suite is [stage_03_cases.py](stage_03_cases.py). From the project root run `python3 -B -m unittest -v checks.test_circulation_project`. The harness pins the approved fixture, executes the instructor implementation with the three starter tests and ten additional methods in a temporary folder, then checks five deliberate defects. Changing a pinned file requires source review before updating the hash.

## Evidence for full credit

1. **Input and permissions.** Award 10 for enforcing the envelope, duplicate handling, syntax and exact shape. Use a repeated key, list, trailing newline inside a book string and a valid count of 160 input characters. Award 10 for role-first rejection, no role from payload and permission before lookup. Invalid roles get 403 even on a malformed document.
2. **State integrity.** Award 8 for bound statements, two independent capacities and both bounds. Award 12 for matching history, explicit transaction control and verified restoration on failure. One connection must survive the entire sequence. With history unavailable, a successful first write must be undone. Dropping BEGIN in the supplied transaction mode leaves an incorrect committed debit.
3. **Service behavior.** Award 8 for exact statuses, response fields and safe errors. Award 8 for exactly one minimal JSON event after each result, including a storage failure. Award 4 for quiet import, no duplicate handlers, release of resources and idle state between calls.
4. **Verification.** Award 8 for independent tests derived from the contract, 6 for failure injection with state evidence and 6 for a repeatable demo plus a defect and regression explanation. A passing test of only a status is insufficient evidence of rollback.
5. **Judgment.** Award 8 for a concise recommendation using observed results. Award 6 for safety limits and minimized disclosure. Award 6 for reproducible decisions, provenance and independent verification. Accept different recommendations supported by the limits.

The six statuses are 200, 200, 409, 403, 200 and 409. There are three successes including a read, two committed changes and three refusals. Both titles finish with one available copy. The history contains lend and return for BK-01. Successful operations emit INFO and rejections emit WARNING. The separate forced storage failure emits ERROR. The demo makes no promise that the event sink and database commit form one durable transaction.

## Sample director memo

I recommend a supervised rehearsal with fictional inventory before any live rollout. In six requests the service accepted one availability check and two changes. It refused three requests. One refusal prevented a second loan after the last copy had already gone out. Both titles finished with their starting availability, and the change history agreed with the two accepted movements.

We also removed the history destination in a separate test. The attempted loan failed and the shelf count stayed unchanged. This gives us evidence that a missing record will not quietly reduce stock in this simulation.

We tested requests one at a time, supplied roles ourselves and kept records only until shutdown. The engineering lead should demonstrate concurrent updates, verified identity and recovery from durable storage before the director considers a live pilot.

## Recovery

Below 17/20 in a skill, explain the missed rule, retain the attempt and supply a fresh equivalent case. For example, seed the second title at zero with capacity three. Reverse the sequence to start with a return. Require a new prediction, a role check and a failed history write on that title. For communication recovery, ask for a revised note that separates successful reads from changes and names the remaining owner and evidence.
