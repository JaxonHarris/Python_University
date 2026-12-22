# Week 4 instructor guide

Private. Use the original synthetic examples and inspect submitted work without running it. Grade equivalent implementations by behavior.

## HW-007 · 40 points

The three original devices stay in order. Prefix only pump 9 with `OFFLINE: ` and finish with `total offline: 1`. Changing that pump to online removes the flag and changes the total to zero.

### Reference implementation

```python
def process_line(line):
    device, sector, status = line.strip().split(", ")
    prefix = ""
    if status == "offline":
        prefix = "OFFLINE: "
    return prefix + line.strip() + "\n"


def count_offline(lines):
    total = 0
    for line in lines:
        if line.strip().split(", ")[2] == "offline":
            total += 1
    return total


def build_report(lines):
    parts = []
    for line in lines:
        parts.append(process_line(line))
    parts.append("total offline: " + str(count_offline(lines)) + "\n")
    return "".join(parts)


with open("roster.txt") as source:
    rows = []
    for row in source:
        rows.append(row)
text = build_report(rows)
with open("roster_report.txt", "w") as output:
    output.write(text)
```

### Rubric

Award ten points per row.

| Skill | First 5 | Second 5 |
|---|---|---|
| Read | Safe input with a context manager | Ordered raw lines from disk |
| Transform | Correct status field and flag | Returns cleaned lines with one newline |
| Compose | Computes an integer count | Calls both helpers and returns a single report with summary |
| Write | Separate output with automatic close | Replaces prior report and reflects changed statuses |

## Lab · 60 points

Retain all five rows. Flag pump 11 and pump 8, then finish with these lines.

```text
total offline: 2
sector 7: 1
sector 2: 2
sector 5: 1
sector 9: 1
```

Changing pump 8 to online drops the total to one. Sector counts do not change. The first appearance of sector 7 before sector 2 distinguishes arrival order from numeric order.

### Reference implementation

The program of HW-007 with the sector counts added to `build_report`. Both use the same filenames in separate working folders.

```python
def process_line(line):
    device, sector, status = line.strip().split(", ")
    prefix = ""
    if status == "offline":
        prefix = "OFFLINE: "
    return prefix + line.strip() + "\n"


def count_offline(lines):
    total = 0
    for line in lines:
        if line.strip().split(", ")[2] == "offline":
            total += 1
    return total


def build_report(lines):
    parts = []
    for line in lines:
        parts.append(process_line(line))
    parts.append("total offline: " + str(count_offline(lines)) + "\n")
    counts = {}
    order = []
    for line in lines:
        sector = line.strip().split(", ")[1]
        if sector not in counts:
            order.append(sector)
            counts[sector] = 0
        counts[sector] += 1
    for sector in order:
        parts.append(sector + ": " + str(counts[sector]) + "\n")
    return "".join(parts)


with open("roster.txt") as source:
    rows = []
    for row in source:
        rows.append(row)
text = build_report(rows)
with open("roster_report.txt", "w") as output:
    output.write(text)
```

### Rubric

Award ten points per row.

| Skill | First 5 | Second 5 |
|---|---|---|
| Read | Safe input with a context manager | Ordered raw lines from disk |
| Transform | Correct status field and flag | Returns cleaned lines with one newline |
| Compose | Computes an integer count | Calls both helpers and returns a single report with summary |
| Write | Separate output with automatic close | Replaces prior report and reflects changed statuses |
| Aggregate | Counts online and offline devices | Combines repeated sectors dynamically |
| Order | First-seen order | One line per sector after total with correct format |

## Quiz key

Ten points each. Split credit evenly over requested parts. On traces reserve two points for reasoning. Accept equivalent code.

1. `"north\n"`, `"south\n"`, `""`. The third read reaches EOF.
2. `gate 2` then `meter 6`, on separate lines. Only the final field equal to offline passes.
3. The context closes at the dedent before print. No separate close is required.
4. Daily uses `"w"` to truncate. History uses `"a"` to retain earlier entries and add at the end.
5. `"gate 12\npump 5"`. Opening for writing discards the old line. Only the second write includes a newline.
6. `report.write(device + "\n")` inside the loop.
7. Start then Checking sector 6 on separate lines. The definition binds the name. The call supplies `"sector 6"` to parameter `sector`.
8. valve 3 then None on separate lines. The original function prints and falls through. Replace its body with `return device.strip()`.
9. sector_name returns `"sector 2"` first. heading returns `"[SECTOR 2]"`. The outer print shows [SECTOR 2].
10. Use the final two with blocks and intervening call above. Award 3 for reading safely, 2 for collecting raw lines, 2 for passing them once to build_report and 3 for replacing the separate report with the returned string.

## Recovery

Apply POLICIES.md to raw skill scores before late deductions. Group quiz Q1–3 for reading, Q4–6 for writing, Q7–9 for functions and Q10 for integration. Below 85% on any skill, explain the missed step, practice with different data, then reassess the same skill with a fresh example.

For reading, trace two reads of a single line without a trailing newline. For writing, mark every explicit newline and compare two successive runs. For functions, label each returned value before following the next call. For integration, trace input, returned string and output separately. For sectors, use the sequence B, A, B and track order independently of count.
