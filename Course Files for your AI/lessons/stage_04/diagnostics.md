# W3 · Why did West get East’s notices?

After [L072](../week_24/class_072.html) · Objectives 2.1–2.4 · CPython 3.12 · 110 flexible minutes

Meridian’s daily report returns plausible totals. Yesterday East had two notices and West had one. Both branches appeared to have three. The job exited successfully. Find the first wrong state and design a performance investigation that preserves the corrected behavior.

Use only this synthetic case. All debugger commands are paper exercises. The Python blocks run individually in fresh interpreters or can be traced by hand. Keep debugger sessions, trace hooks and performance experiments separate.

## 1 · Stop before the wrong write (30 minutes)

Treat the first line as line 1 of `report.py`. The script accepts an optional label, which this reduced reproduction ignores.

```python
def add(groups, branch, value):
    target = groups[branch]
    target.append(value)

def report():
    groups = dict.fromkeys(("E", "W"), [])
    for branch, value in [("E", 2), ("E", 5), ("W", 4)]:
        add(groups, branch, value)
    return groups

print(report())
```

Predict both lists. Then draw the references created on line 6. A print of `branch, len(target)` before the append is cheap to plan and easy to repeat. A debugger lets you ask an unplanned question about ownership. Pauses and extra output can both change timing.

Start a paper session with `python -m pdb report.py daily`. The script sees `daily` in `sys.argv[1]`. Work through these commands in order.

```text
break 3, branch == "W"
break
continue
list
where
p target
p groups["E"] is groups["W"]
up
p branch
down
next
p target
```

The conditional breakpoint fires before West appends. The target already contains 2 and 5. The two keys point to the same list. `where` or `bt` shows the call path, `up` selects the older caller and `down` returns toward the newest frame. `next` runs the append and stops at the return event here. The first bad relationship existed back at initialization.

**Alternative runs.** Start each in a fresh session. Predict which frame you would see.

- `tbreak 8` then `continue` sets a one-use stop. `step` enters add. From there `return` runs until the current function is about to return. From line 8, `next` normally stays in report while the call runs.
- Set `break 3`, use `condition 1 branch == "W"`, then `disable 1`. List breakpoints, `enable 1`, then `clear 1`. Explain why a disabled stop is easier to reuse. Use `quit` to abandon a session.
- At line 8 in the newest frame, consider `jump 7`. A permitted jump changes the next instruction without undoing earlier mutations. Some transfers across control structures are forbidden. Never use a jump as proof that a fix works.
- Imagine placing `breakpoint()` just before the append. It dispatches through `sys.breakpointhook`. The standard default invokes pdb. A trusted custom hook could record a synthetic counter instead. Save and restore the previous hook. The default hook also honors `PYTHONBREAKPOINT`, including 0 to disable it.

A logpoint can capture a small immutable observation and resume. On paper, after setting a fresh `break 3`, enter `commands 1`, `silent`, `p (branch, tuple(target))` and `continue` on separate lines. The resume command ends the command list. Issue `continue` again to start. Write all three observations.

A debugger can execute Python with the process’s privileges. On this paper fixture, compare `p eval("len(target)")` and `!exec("target.clear()")` at the West stop. Which changes East too? Use a fresh run after any experiment. Never evaluate supplied text or inspect real learner data.

## 2 · Choose evidence after a stop (20 minutes)

Imagine the input changes to branch N. The failing line becomes `target = groups[branch]`. Draw module → report → add and mark the frame owning the missing key lookup. Contrast this exception with the original silent failure.

- Inside a handler, `pdb.post_mortem(exc.__traceback__)` opens the saved Python traceback. In an interactive CPython 3.12 session after an unhandled error, `pdb.pm()` uses `sys.last_traceback` when available. That legacy attribute is deprecated in 3.12. Prefer the explicit traceback when you have it. A post-mortem session cannot resume the failed computation.
- A native crash may leave no usable Python exception. A platform core dump can contain native frames and private process memory. In this course, record the symptom and refer to an authorized specialist. Do not obtain a dump.
- Two synthetic records say `thread T1 / report / add` and `thread T2 / wait`. A third says `task Q suspended at await fetch() on T1`. A running thread stack alone misses suspended work. `Task.get_stack()` can show a suspended coroutine’s frame, with only one frame returned for a suspended coroutine in this version. Correlate by task, branch, time and state before inferring order.

**Try it.** Specify one observation to distinguish a blocked worker from a suspended coroutine. Explain why seeing two branches on the same thread proves little about which task owns a list.

## 3 · Count calls, then measure (30 minutes)

A CPython trace hook receives a frame, event and event-specific argument. It can return a local trace function for future events in that frame. This example records only selected calls in the current thread. It deliberately stores no frames.

```python
import sys

def total(rows):
    return sum(rows)

events = []
def observe(frame, event, arg):
    if event == "call" and frame.f_code is total.__code__:
        events.append((frame.f_code.co_name, len(frame.f_locals["rows"])))
    return None

previous = sys.gettrace()
try:
    sys.settrace(observe)
    total([2, 5])
    total([4])
finally:
    sys.settrace(previous)
print(events)
```

Predict the order. Which events disappear because the hook returns None? To trace another thread you need appropriate registration there. Run this only in a standalone practice interpreter.

Now study a separate workload. Deterministic profiling records call and return activity. Here we supply a process CPU clock explicitly. Output times vary. Compare call counts before drawing timing conclusions.

```python
import cProfile
import pstats
import time
import io

def total(rows):
    return sum(rows)

def repeated(rows):
    return [total(rows) for _ in rows]

profile = cProfile.Profile(timer=time.process_time)
result = profile.runcall(repeated, [2, 5, 4])
stream = io.StringIO()
stats = pstats.Stats(profile, stream=stream).sort_stats("cumulative")
stats.print_stats("total")
print(result)
print(stream.getvalue().strip().splitlines()[-1].split()[0])
```

Inspect the full table by replacing the last line with `print(stream.getvalue())`. The final row of this filtered report gives the count for total. Self time excludes subcalls. Cumulative time includes them. In a synthetic call graph, repeated costs 40 ms including 36 ms under total, which includes 30 ms under sum. Calculate the self times for the two Python functions assuming no other children. Explain why adding all three durations double-counts work.

For plain integers in a stable list, compute the sum once and reuse it. Predict the effect of doubling input length on additions before and after that change. Retest output including the empty case. Compare several unprofiled runs under the same conditions before claiming a speedup.

## 4 · Retention or turnover? (15 minutes)

```python
import tracemalloc

held = []
tracemalloc.start(5)
try:
    before = tracemalloc.take_snapshot()
    held.extend(bytearray(4096) for _ in range(12))
    after = tracemalloc.take_snapshot()
    changes = after.compare_to(before, "traceback")
    print(any(item.size_diff >= 4096 * 12 for item in changes))
    held.clear()
    released = tracemalloc.take_snapshot()
    print(any(item.size_diff <= -4096 * 12
              for item in released.compare_to(after, "traceback")))
finally:
    tracemalloc.stop()
```

Expect a large positive change followed by a negative one for the retained buffers. Inspect `item.traceback` to find the allocation path. The list holding the objects can live elsewhere. Repeated growth after equivalent cleanup calls warrants investigating ownership and cache bounds. Two snapshots can miss temporary allocations entirely.

A fictional allocation flame graph is summarized below. Width represents **total allocated bytes** across the interval. Read the parent as including its children. Horizontal order has no timing meaning.

```text
report     [====================] 100 MiB
children   [format..........][db]  80 + 20 MiB
still live   format 1 MiB     db 18 MiB
```

Which path deserves attention for temporary allocations? Which would you inspect first for retained objects? What additional snapshots could distinguish a bounded cache from a leak?

## 5 · Transfer (15 minutes)

A separate job initializes `batches = {"red": [], "blue": []}`. On retry it executes `batches["blue"] = batches["red"]` and then appends to blue. Red changes silently. The report builder also recomputes an unchanged subtotal for every row.

Write a corrected initialization for the first case and a retry fix for the second. Assume retry should start blue with an independent snapshot of red’s integer values. Include your logpoint predictions, one conditional stop, a before-and-after assertion for each case, the CPU calculation and a retention experiment. Explain what would invalidate your optimization. Then compare with the answer notes.

See the [Pack 24 readings](../week_24/README.md), [trace hooks](https://docs.python.org/3.12/library/sys.html#sys.settrace) and [task stacks](https://docs.python.org/3.12/library/asyncio-task.html#asyncio.Task.get_stack). Return to the [workshops](README.md).
