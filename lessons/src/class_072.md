---
format: deep
prereq: Lesson 071 (reading the failure path), Lesson 021 (probe counts and Big O) and Lesson 016 (totals by key).
recall-answer: It produced **`['import_one', 'parse_row']`**: the guard raised in `parse_row`, so `to_count` was never called. The repair belonged in `parse_row` because the **contract** made it responsible for rejecting blank fields, and other callers use `to_count` without any rows.
recall-check: ["parse_row", "contract|responsib|own|rule|other caller|before|row"]
---
**What you'll be able to do after this lesson**

- Read a function profile's **ncalls**, **tottime** and **cumtime** columns, and avoid counting the same time twice.
- Count calls to a helper with **cProfile** and **pstats**.
- Read a **tracemalloc** snapshot difference without calling every growth a leak.
- Replace repeated scans with **one pass and a dictionary**, and check the results first.
- Name the memory cost of that trade and design a fair comparison.

**Recall · 2 minutes** In Lesson 071, after the guard moved into `parse_row`, what frame list did a blank field produce? Why did the repair belong in `parse_row` instead of `to_count`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: measure a complaint

Meridian's daily summary gets slower as the number of branches grows. The team suspects the display code. What measurement would tell **many cheap calls** apart from **one costly call**? A stopwatch around the whole summary can't. You need a count of calls and a split of time by function.

Today you'll compare call counts, execution time and live allocation evidence before recommending a single change. Every number is either produced by a tiny synthetic run or invented for the exercise.

## 1 · Read a function profile

**cProfile** records call and return events during a run, and **pstats** groups and sorts the measurements. In its report, `ncalls` counts calls. Internal time, labeled `tottime`, is time spent in the function's own code and **excludes** time spent in the functions it calls. Cumulative time, labeled `cumtime`, **includes** them. A caller can have a high cumulative time while doing very little work itself. Adding up every cumulative row counts the same time twice, because a child's time appears again in each caller above it.

Imagine a report with 18 milliseconds of cumulative time, including 15 in a helper. If the helper is its only child, 3 milliseconds remain in the report itself. Treat these as illustrative elapsed times. The default timer measures wall-clock time, which can include waiting. For a CPU-focused experiment, choose a process CPU timer such as `time.process_time`, and say what it leaves out: time spent sleeping or waiting for other programs.

**Predict.**

```quiz
A caller has cumulative time 75 ms and internal time 15 ms. Its only child takes 60 ms. How much time does the profile attribute to the whole call?
* 75 ms, because cumulative time already includes the child
- 135 ms, the cumulative time plus the child
- 15 ms, the internal time
```

```quiz
A helper has many calls, low internal time and high cumulative time. Where should you look next?
* At the functions it calls, since most of its cumulative time is spent in them
- At its own lines, since it does most of the work
- Nowhere: high cumulative time is always harmless
```

## 2 · Count a repeated operation

This profile prints only stable observations. A lookup scans the same list once for every requested branch, and some requests repeat. Predict both the results and how often the Python helper is called.

```python
from cProfile import Profile
from pstats import Stats
def count_branch(rows, branch):
    return rows.count(branch)
def report(rows, requests):
    return [count_branch(rows, name) for name in requests]
profile = Profile()
values = profile.runcall(report, ["A", "B", "A"], ["A", "B", "A", "C"])
stats = Stats(profile)
print(values)
for key, record in stats.stats.items():
    if key[2] == "count_branch":
        print(record[1])
```

The output is `[2, 1, 2, 0]` and then `4`. `profile.runcall(report, rows, requests)` calls `report` with those arguments while recording, and returns its result. There's one helper call per request, including two for `A`, so `count_branch` runs four times. Each call scans all three rows, so the program looks at 12 rows to answer four questions, and two of those answers are the same.

`stats.stats` is a dictionary. Each key is a tuple of filename, line number and function name, so `key[2]` is the function name. Each value is a tuple of statistics whose second item, `record[1]`, counts total calls. For a human-readable report, try `stats.sort_stats("cumtime")` followed by `stats.print_stats(5)` separately. Timings and row order can vary from run to run, which is why this example prints only counts.

**Predict.**

```quiz
The requests change to `["A", "A", "A"]`. What does the loop print for the call count?
* `3`
- `1`
- `9`
```

```quiz
In `stats.stats`, what does `record[1]` hold for a function?
* The total number of calls to it
- Its cumulative time
- Its line number
```

## 3 · Diagnose: double counting and growth

Two misreadings cause most bad recommendations: adding cumulative times as if they were separate, and treating any memory growth as a leak. Here is an invented profile of three nested functions, `report` calling `scan` and `scan` calling `format`, and two caches measured after three equal batches.

```runbox
# Diagnosis: cumulative time already includes the children
profile = [  # name, tottime ms, cumtime ms (invented numbers)
    ("report", 15, 75),
    ("scan", 48, 60),
    ("format", 12, 12),
]
print(sum(cum for _, _, cum in profile), sum(tot for _, tot, _ in profile))
for name, tot, cum in profile:
    print(name, "in children:", cum - tot)
caches = {"A": [40, 80, 80], "B": [40, 80, 120]}
for label, kib in caches.items():
    print(label, [later - earlier for earlier, later in zip(kib, kib[1:])])
```

```output
147 75
report in children: 60
scan in children: 12
format in children: 0
A [40, 0]
B [40, 40]
```

The cumulative column adds up to 147 ms, but the whole run took 75 ms: `format`'s 12 ms is counted three times and `scan`'s own work twice. The internal times are disjoint, so they add up to the true total. `cumtime - tottime` shows how much of each function's time was spent in its children. The largest **own** work is `scan` at 48 ms, so that's the place to look first.

**tracemalloc** tracks memory allocated by Python. Start tracing before the work, take a snapshot, do the work and take another. `later.compare_to(earlier, "lineno")` lists **signed differences** in live traced bytes and blocks for each source line. A positive difference shows growth at that observation point, and it could be a perfectly useful cache. Cache A grew once and then leveled off: it filled up. Cache B keeps growing by 40 KiB per batch, so it deserves a closer look. Repeat with the same keys, examine which references keep the data alive, and measure again after cleanup. A line that allocates many blocks is where the objects were **created**. The reference keeping them alive can be somewhere else. Temporary allocations can be large even when little survives until the snapshot.

**Predict.**

```quiz
A later snapshot shows 6 KiB more live memory at one line. Does that establish a leak?
* No: it could be intentional retention, so repeat equal batches after cleanup and inspect the references
- Yes: any positive difference is a leak
- No: tracemalloc can only measure temporary allocations
```

## 4 · Worked example: trade memory for work

Build a dictionary of counts in one pass, then answer each request with a lookup. Keep repeated requests in order and use zero for missing branches. Check against the original on empty rows, many copies of one branch and no requests. Each line prints the new results, whether they match the original, the rows visited by repeated scans, the row visits plus lookups for the new version, and the number of distinct keys the dictionary keeps. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: one pass and a dictionary, checked against the original
def report(rows, requests):
    return [rows.count(name) for name in requests]

def report_indexed(rows, requests):
    totals = {}
    for branch in rows:
        totals[branch] = totals.get(branch, 0) + 1
    return [totals.get(name, 0) for name in requests]

cases = [(["A", "B", "A"], ["A", "B", "A", "C"]),
         ([], ["A"]),
         (["A", "A", "A", "A"], ["A", "A"]),
         (["B"], [])]
for rows, requests in cases:
    old, new = report(rows, requests), report_indexed(rows, requests)
    print(new, old == new, len(rows) * len(requests), len(rows) + len(requests), len(set(rows)))
```

```output
[2, 1, 2, 0] True 12 7 2
[0] True 0 1 0
[4, 4] True 8 6 1
[] True 0 1 1
```

All four cases match, so the rewrite is safe to measure. `totals.get(branch, 0) + 1` counts each row once, and `totals.get(name, 0)` answers a missing branch with zero instead of raising `KeyError`. The repeated scans visit `rows × requests` rows, while the new version visits each row once and does one lookup per request: 12 against 7 here. The gap grows with both lists, but a visit count is not a timing promise.

The last column is the cost. The dictionary keeps one entry for every distinct branch, even ones nobody asked about, like `B` in the last case. For a fair speed comparison, verify identical results first, use equal inputs at representative sizes, repeat the timed runs, and measure memory separately. Profiling itself adds overhead, so don't promise a fixed improvement from a tiny sample.

## 5 · Measurement on one card

**Predict.**

```quiz
An index replaces repeated full scans. Which pair describes the trade?
* Fewer row visits, in exchange for memory to keep one total per distinct branch
- Less memory, in exchange for more row visits
- Faster in every case, with no extra memory
```

| Measurement | What it counts | Common misreading |
|---|---|---|
| `ncalls` | how often a function ran | many calls are always the problem |
| `tottime` | time in the function's own code | ignoring it and chasing a busy caller |
| `cumtime` | own time plus everything it called | adding the column across rows |
| `compare_to(..., "lineno")` | signed change in live bytes per line | treating any growth as a leak |
| visit count | rows touched by the algorithm | reading it as a fixed timing ratio |

The rule for the day: **verify results before measuring speed, read own time and cumulative time for what each includes, and treat memory growth as a question to test, not a verdict.**

**Independent practice** Profile `report` and `report_indexed` on the same synthetic rows and requests, and record only call counts. Then describe a fair timing comparison: equal inputs, several sizes, repeated trials and a separate memory observation. State how many distinct keys the dictionary keeps for your rows.

## 6 · Exit ticket

In two or three sentences: **A helper has many calls, low internal time and high cumulative time. What would you inspect next? Give one reason that removing repeated scans might increase memory use.** Save your answer to `submissions/lesson_072_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Introduction to the profilers](https://docs.python.org/3.12/library/profile.html#introduction-to-the-profilers). Then read the column descriptions in the instant user's manual on the same page, and compare `tottime` with `cumtime`. Pairs with Sections 1 and 3.

**Coming up:** HW-027, the first threshold crossing, is due **{date:homework-HW-027}, 11:59 p.m. CT**. The Pack 24 lab, Meridian summary diagnosis, and the Pack 24 quiz are on **{date:lab-Week-24}**. Pack 25 starts on {date:class-L073} with [Lesson 073: one record for print and scan](../week_25/class_073.html).

Python 3.12 · Introduction to the profilers | https://docs.python.org/3.12/library/profile.html#introduction-to-the-profilers
