# Stage 4 · Archive pipeline review

Use the student brief for point allocations. Record raw skill scores separately from any grade adjustments. Require 17/20 in each category. Review only synthetic work. Never run an unreviewed submission as part of course construction.

## Reference evidence

The private implementation is stage_04_pipeline.py. The private extension tests are stage_04_cases.py. In an isolated practice folder name those copies pipeline.py and cases.py and add the supplied public test_pipeline.py. Run `python3 -m unittest -v cases` for the five public and twelve private checks together. The private suite imports the public test class. Avoid counting it twice. The project checker verifies pinned file contents first.

| Code | Status | Pages credited | Attempts |
|---|---|---:|---:|
| J01 | stored | 5 | 2 |
| J02 | failed | 0 | 2 |
| J03 | stored | 12 | 1 |
| J04 | invalid | 0 | 0 |
| J05 | stored | 7 | 1 |

Expect three stored, one failed and one invalid. Both branches receive 12 pages. For the large fixture the four-job cycle repeats 250 times. Expect 500 stored, 250 invalid and 250 failed. East receives 1,000 pages and West 1,750. A missing envelope cannot be added to the failed count because the parent lacks evidence of the terminal state.

## Review prompts

- Check the call sequence independently. A program that invents the right status without calling the simulator has not demonstrated recovery. A broad exception handler conceals unexpected faults.
- Require explicit spawn, an importable worker and one cleanly disposable queue per run. Inspect parent code for validation before launch, deadline arithmetic, reads before joins and cleanup on every path. A timeout for each worker separately can multiply the waiting budget. A nonzero exit after delivery still blocks reporting.
- Test a duplicate code substituted for another code, a cross-slice swap and a forged page count. Require both type and value checks. True compares equal to 1. Reconciliation must not call the archive again. Confirm the output order depends only on the input IDs.
- Review failure evidence including a silent worker, an extra message, empty reply slice and nonzero exit. Confirm no live children remain and an independent rerun succeeds. For an equivalent retest change job order, branch distribution and the item that fails once.
- Check the memo against the learner’s own measurements. One local CPython 3.12 reference run gave medians of 0.0345 s with one worker and 0.0399 s with three, approximately 29,007 and 25,041 records/s. This is one observation on very small jobs. Other machines and runs can reverse the ranking. Do not require a speedup. Ask for another experiment with more expensive independent work before scaling.

The simulation uses disposable local state and known, deterministic outcomes. A remote system needs durable per-item records, stable idempotency keys and a way to query prior acceptance before replay. A single machine cannot establish partition tolerance, real service capacity or durable delivery. Keep the operational decision scoped to the rehearsal.
