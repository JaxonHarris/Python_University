# Pack 8 · Private instructor guide

Keep this guide private. Use synthetic records for demonstrations and inspect
submissions without running them.

## HW-011 · 20 points

```python
def wait_key(request):
    return request[1]


def service_view(rows):
    return sorted(rows, key=wait_key, reverse=True)


def initial_wait(days, n):
    if n == 0:
        return 0
    return initial_wait(days, n - 1) + days[n - 1]
```

The service IDs are P7, Z2, A1, B4. The totals for zero, two and four
requests are 0, 8 and 12. Adding a second key such as a ticket ID can
override the arrival rule. Check the explanation against the proposed
direction of the ID sort. The all-tied test must keep Z, A, M in that order.

Award 3 for selecting days, 5 for a new descending view preserving ties,
2 each for the empty case, shrinking call and correct index, 4 for calling
both functions and checking the original and ties, 2 for the explanation.

## Lab · 40 points

```python
def days(row):
    return row[1]


def books_recursive(rows, n):
    if n == 0:
        return 0
    return books_recursive(rows, n - 1) + rows[n - 1][2]


def books_loop(rows, n):
    count = 0
    for i in range(n):
        count += rows[i][2]
    return count


def audit(arrivals):
    snapshot = arrivals.copy()
    view = sorted(arrivals, key=days, reverse=True)
    print("Arrival", [row[0] for row in arrivals])
    print("Service", [row[0] for row in view])
    for n in range(len(view) + 1):
        a = books_recursive(view, n)
        b = books_loop(view, n)
        print(n, a, b, a == b)
    print("Preserved", snapshot == arrivals)
```

Service order Z1, A3, R8, C6, F5. The six prefix totals are 0, 3, 4, 6,
8 and 12. Both implementations should agree. The first one and two requests
account for 3 and 3 + 1 books. Confirm the original is still R8, Z1, A3, F5, C6.

Award 4 for correct waiting-day order, 3 for ties and 3 for a genuine
snapshot. Award 2 each for recursive base, progress, field and return.
Award 3 each for independent iteration and correct loop total. Award 4 for
the complete table and 4 for both hand checks. Award 1.5 per edge case
(empty, singleton, all tied, large last value) and 2 for the long-input choice.

## Quiz · 20 points

1. [5, 2, 5] then [2, 5, 5, 9]. sorted creates a fresh outer list.
2. None then [2, 6, 9]. The alias observes the list that sort changed.
3. ['12', '2', '9'] by string comparison. Use `sorted(["9", "12", "2"], key=int)` so only comparison keys are integers.
4. Calling days with no argument raises TypeError before sorting. Use `sorted(queue, key=days)`.
5. C, X, A, D. Stability preserves X ahead of A even in descending order.
6. Accept `def order(row): return row[1], row[0]`. Branch comes first and ticket breaks ties.
7. Calls 2, 1, 0. Returns 0, 2, 8. The value 11 lies outside the prefix.
8. The same positive n recurs until RecursionError. No call reaches the base case.
9. With [7] and n = 1 the return tries index 1, causing IndexError. The only valid nonnegative index is zero.
10. Both do linear work. Recursion retains O(n) calls while a loop needs constant extra working space for fixed-size quantities. A loop avoids the recursion limit.

## Recovery

Score 1 per correct result and 1 per explanation. Apply POLICIES.md by
raw skill. Group Q1–3 as sorting behavior, Q4–6 as key selection and
Q7–10 as recursion. Below 85%, guide a new trace and reassess separately
with equivalent unseen data.

For mutation draw the names and lists before and after sorting. Retest with
a descending alias example. For stability assign matching priorities to
three tickets with mixed label order. Retest on a shelf list requiring an
explicit tie key. For recursion write local n and returned value on separate
cards, then retest a short prefix that excludes an unusually large final value.
