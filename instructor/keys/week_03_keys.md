# Week 3 instructor guide

Private assessment material. Keep separate from student files. Use the supplied synthetic data and inspect student code without executing it.

## HW-004 · 30 points

- **Traversal (10)** Award 4 for a length-bounded while loop, 4 for advancing on both paths and 2 for preserving request order.
- **Lookup (10)** Award 5 for safe dictionary lookup, 3 for handling missing names and 2 for processing repeats independently.
- **Reporting (10)** Award 5 for response lines and 5 for correct totals including empty input.

Expected transcript

```text
ASSIGNED: Alice -> Morning
SKIPPED: UnknownUser
ASSIGNED: Bob -> Night
SKIPPED: Frank
ASSIGNED: Diana -> Morning
Assigned: 3
Skipped: 2
```

An empty list produces only two zero totals. Frank followed by Bob twice yields one skip and two assignments.

## Alert lab · 40 points

- **Control flow (15)** Five each for iterating in order, continuing on warnings and breaking immediately after the first critical message.
- **Lookups (10)** Five for parsing each entry and five for mapping known and unknown users correctly.
- **Accounting (10)** Five each for scanned and skipped totals including edge cases.
- **Trace (5)** Two for the initial prediction and three for explaining the different effects of continue and break with the supplied variations.

Expected transcript

```text
ana operator
kai no access
ben viewer
STOP: cy
Scanned: 5
Skipped: 1
```

A critical first entry yields (1, 0). The no-critical variant yields (3, 1) and prints kai then cy. Empty input yields (0, 0). Each pair gives scanned then skipped.

## Quiz · 10 points each

Split credit equally between the result and requested reasoning where applicable. For multi-part items divide credit evenly across parts.

1. 0 then 1 on separate lines. The break runs before printing 2.
2. 0, 1, 2, 1, 2, 3 on successive lines. The upper bound is excluded and the default start is zero.
3. 0, 1, 3, 4 on successive lines. Only the pass for 2 skips printing.
4. 2 then a KeyError for z. The direct lookup fails before the second print.
5. 1, 99, False on successive lines.
6. `a 1` then `b 2` on separate lines in insertion order.
7. 2. Assignment replaces the existing value under that key.
8. `print(priv.get(u, "no access"))` or equivalent.
9. Stop at the first event that ends the search. A warning skips that row's remaining work while the next iteration still runs.
10. Lists use positional indexes. Dictionaries associate keys with values. Accept a justified choice such as finding a role by username without searching every position.

## Mastery and recovery

Follow POLICIES.md. Track raw mastery per skill before late deductions. Group Q1–3 and Q9 under iteration, Q4–8 and Q10 under mapping. Use the rubric rows above separately for practical work.

Below 85% on a skill, trace a fresh example together, then reassess independently using the same criteria. For traversal, put a skipped entry first and track index changes. For lookups, contrast a missing key with a present key whose value is zero. For reporting, mark each row reached before counting outputs. For control flow, move the stop event to the middle of a four-row list and ask which rows remain unseen. Preserve prior attempts.
