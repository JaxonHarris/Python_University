# Pack 7 quiz · Searching a catalog

**After the Pack 7 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

Use zero-based indexes and count one probe for each list position inspected.
Linear search scans forward to the first hit. Binary search uses inclusive
bounds and the lower middle. Both return (index, probes) with -1 for a miss.

### Q1. A repeated scan

Give the pair returned by linear search for 5 in `[8, 5, 3, 5]`.
Why does the second 5 make no difference?

### Q2. Empty input

What pair does each method return on an empty list? Explain the initial
bounds or loop behavior that prevents an invalid read.

### Q3. A misleading condition

After `position, probes = first_scan(ids, target)`, a program uses
`if position:` to announce success. Identify two troublesome values
and write a corrected condition.

### Q4. A hit

For `[3, 7, 11, 15, 19, 23, 27]`, list the indexes binary search probes
when seeking 7. Give the returned pair.

### Q5. A miss

Search the same catalog for 21 using binary search. Record low, high
and mid before each probe, then give the final pair.

### Q6. No progress

In `[6, 9]`, a search for 9 updates low to mid when the middle value is
too small. Why might the loop run forever? Give a corrected update.

### Q7. One remaining candidate

What goes wrong with a loop guarded by `low < high` if the inclusive
algorithm returns a miss immediately after the loop? Give a concrete input.

### Q8. Unordered data

Trace a binary search for 2 in `[4, 10, 2]`. Explain what breaks and
choose a reliable method for this input without changing its order.

### Q9. Growth

For a missing target above the largest ID, compare the probe counts for
lists of size 15 and 31 using both methods. State a close worst-case
Big O bound for each.

### Q10. Interpreting measurements

A supervisor sees one case where linear search took fewer probes and
concludes that it always runs faster. Give an example where the probe
ranking reverses. Name one factor outside the count that affects runtime.

Stop at the timer and submit the complete answer sheet.
