# Pack 7 · Private instructor guide

Keep all answers private until an appropriate submission. Inspect student work
without running it. The reference below uses only synthetic data.

## Reference functions for HW-010 and the lab

```python
def first_scan(ids, target):
    probes = 0
    for i in range(len(ids)):
        probes += 1
        if ids[i] == target:
            return i, probes
    return -1, probes


def last_scan(ids, target):
    found = -1
    probes = 0
    for i in range(len(ids)):
        probes += 1
        if ids[i] == target:
            found = i
    return found, probes


def binary(ids, target):
    low = 0
    high = len(ids) - 1
    probes = 0
    while low <= high:
        mid = (low + high) // 2
        value = ids[mid]
        probes += 1
        if value == target:
            return mid, probes
        if value < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, probes


def compare():
    for n in [7, 15, 31]:
        ids = list(range(1, n + 1))
        for target in [1, (n + 1) // 2, n, n + 1]:
            i, a = first_scan(ids, target)
            j, b = binary(ids, target)
            print(n, target, i, j, a, b)
            if i != j:
                print("Check indexes")
```

## HW-010 · 20 points

Use first_scan and last_scan above. For 42 expect (0, 1) and (2, 5).
For 23 both return (4, 5). For 99 both return (-1, 5). Empty gives
(-1, 0). Award 2 per correct index rule, probe count and miss handling
for each method. Award 1 per comparison case. Award 2 for explaining why
a later duplicate matters and 2 for both worst-case counts of n.

## Lab · 40 points

The lab's linear function has the first_scan behavior. For each size, both
indexes in order are 0, (n-1)//2, n-1 and -1.

| Size | Linear probes in target order | Binary probes in target order |
|---|---|---|
| 7 | 1, 4, 7, 7 | 3, 1, 3, 3 |
| 15 | 1, 8, 15, 15 | 4, 1, 4, 4 |
| 31 | 1, 16, 31, 31 | 5, 1, 5, 5 |

Award 8 per search (4 for indexes, 2 for probe counts, 2 for safe
termination), 8 for a consistently generated table with matching indexes
and all targets, 6 for the three edge checks and 2 for the gap trace.
Empty gives (-1, 0), singleton hit (0, 1), singleton miss (-1, 1).
For 6 the triples are (0,3,1), (2,3,2), then bounds cross.
Award 2 each for a suitable one-off scan, repeated sorted lookup, two
numerical observations and a growth explanation that acknowledges setup
costs. Linear search preserves arrival positions. Sorting changes them.

## Quiz · 20 points

1. (1, 2). The first match ends the call.
2. Both (-1, 0). The forward range is empty and high starts at -1 below low.
3. Zero is false and -1 true. Use `if position != -1:`.
4. Indexes 3 then 1. The result is (1, 2) because 15 excludes the upper half.
5. Triples (0,6,3), (4,6,5), (4,4,4). Bounds cross at 5 and 4. Return (-1, 3).
6. Mid is 0 and copying it to low leaves the same bounds. Use `low = mid + 1`.
7. A singleton hit such as [4] seeking 4 never enters the loop. Use <= with inclusive bounds.
8. Probes 10 then 4 and returns (-1, 2), a miss, though 2 is at index 2. Seeing 10 > 2, binary search wrongly discards the right half where 2 sits, because the list is unsorted. Linear search succeeds.
9. Linear 15 and 31, O(n). Binary 4 and 5, O(log n), by halving each time.
10. The middle target in seven sorted IDs takes four linear probes versus one binary probe. Accept a justified omitted cost such as validation or per-iteration overhead.

## Recovery

Give one point per result and one for the reasoning. Track Q1–3 for linear
search and result handling, Q4–8 for binary correctness, Q9–10 for growth.
Apply POLICIES.md to each raw skill before any deduction. Below 85%, trace a
fresh example together and reassess independently at the same difficulty.

For index mistakes, label positions above IDs and try a repeated first ID.
For bounds errors, cross out the probed index and every eliminated position
before writing the next interval. Retest on an even-length catalog with an
interior miss. For cost errors, compare 3 and 7 entries, then ask for a
prediction on 63 with a missing high target and a first-entry hit.
