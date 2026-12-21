# Opening practicals · Instructor reference

Withhold until a genuine attempt. Use the pack rubrics for scoring. These examples use the original synthetic inputs and illustrate one implementation. Review submitted work as text only. The first two homework references are in [HW-002](../hw_002/hw_002.py) and [HW-003](../hw_003/hw_003.py). For the Week 4 pipeline use the [combined reference](week_04_keys.md).

## Week 1 lab · Temperature converter

Keep the supplied guard and use arithmetic at the three TODOs. Check the error messages and require the prediction table and reflection even if the numerical results are correct.

```python
choice = input()
if choice not in ("c", "k", "f"):
    print("Unknown choice")
else:
    try:
        celsius = float(input())
    except ValueError:
        print("Not a number")
    else:
        if choice == "c":
            result = celsius
        elif choice == "k":
            result = celsius + 273.15
        else:
            result = celsius * 9 / 5 + 32
        print(result, choice)
```

## Week 2 lab · Screening bands

The starter assumes ordinary keyboard digits and short age entries. Convert only after checking the text. A rejected value never reaches the band selection.

```python
text = input()
while not (text.isdigit() and 0 <= int(text) <= 120):
    print("Enter an age from 0 through 120")
    text = input()
age = int(text)
if age < 13:
    print("Family")
elif age < 18:
    print("Teen")
else:
    print("Adult")
```

## Week 3 homework · Shift requests

Insert this after the supplied roster, requests and zero counters. Advance exactly once on every pass. A missing name must not prevent a later successful lookup.

```python
while index < len(shift_requests):
    name = shift_requests[index]
    shift = employee_roster.get(name, "unlisted")
    if shift == "unlisted":
        skipped += 1
        print("SKIPPED:", name)
    else:
        assigned += 1
        print("ASSIGNED:", name, "->", shift)
    index += 1
print("Assigned:", assigned)
print("Skipped:", skipped)
```

## Week 3 lab · Alert scanner

Use the starter’s fictional privileges, log and zero counters. Count a reached entry before deciding whether to skip or stop.

```python
for entry in log:
    level, user = entry.split()
    scanned += 1
    if level == "warn":
        skipped += 1
        continue
    if level == "crit":
        print("STOP:", user)
        break
    print(user, privileges.get(user, "no access"))
print("Scanned:", scanned)
print("Skipped:", skipped)
```

See [Week 1](week_01_keys.md), [Week 2](week_02_keys.md) and [Week 3](week_03_keys.md) for scoring, expected evidence and recovery prompts.
