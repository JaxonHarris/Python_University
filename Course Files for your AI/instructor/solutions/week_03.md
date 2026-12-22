# HW-004
## Decide, count and print in each branch
Labels: common
Each branch does everything for its case: it counts the request and prints the line. The index moves on once, after the `if`, so no branch can forget it.
```python
employee_roster = {
    "Alice": "Morning",
    "Bob": "Night",
    "Charlie": "Evening",
    "Diana": "Morning",
}
shift_requests = ["Alice", "UnknownUser", "Bob", "Frank", "Diana"]

index = 0
assigned = 0
skipped = 0

while index < len(shift_requests):
    name = shift_requests[index]
    shift = employee_roster.get(name, "unlisted")
    if shift == "unlisted":
        skipped = skipped + 1
        print("SKIPPED:", name)
    else:
        assigned = assigned + 1
        print("ASSIGNED:", name, "->", shift)
    index = index + 1

print("Assigned:", assigned)
print("Skipped:", skipped)
```
## Move on first, then use continue
The index moves on right after the name is read. That makes `continue` safe: a missing name jumps to the next request, and the loop cannot get stuck. The normal case then needs no `else`.
```python
employee_roster = {
    "Alice": "Morning",
    "Bob": "Night",
    "Charlie": "Evening",
    "Diana": "Morning",
}
shift_requests = ["Alice", "UnknownUser", "Bob", "Frank", "Diana"]

index = 0
assigned = 0
skipped = 0

while index < len(shift_requests):
    name = shift_requests[index]
    index = index + 1
    shift = employee_roster.get(name, "unlisted")
    if shift == "unlisted":
        print("SKIPPED:", name)
        skipped = skipped + 1
        continue
    print("ASSIGNED:", name, "->", shift)
    assigned = assigned + 1

print("Assigned:", assigned)
print("Skipped:", skipped)
```
## Collect the lines, count at the end
The loop only builds two lists. The totals are then the lengths of those lists, so there are no counters to forget. This is handy when you need the names again later.
```python
employee_roster = {
    "Alice": "Morning",
    "Bob": "Night",
    "Charlie": "Evening",
    "Diana": "Morning",
}
shift_requests = ["Alice", "UnknownUser", "Bob", "Frank", "Diana"]

index = 0
assigned_names = []
skipped_names = []

while index < len(shift_requests):
    name = shift_requests[index]
    shift = employee_roster.get(name, "unlisted")
    if shift != "unlisted":
        assigned_names.append(name)
        line = "ASSIGNED: " + name + " -> " + shift
    else:
        skipped_names.append(name)
        line = "SKIPPED: " + name
    print(line)
    index = index + 1

print("Assigned:", len(assigned_names))
print("Skipped:", len(skipped_names))
```

# LAB-03 · Parts 2-3
## Deal with the special rows first
Labels: common
Warnings and critical alerts are handled at the top, and each one leaves the pass early. Only `ok` rows reach the last line of the loop. Programmers call these early exits guard clauses.
```python
for entry in log:
    level, user = entry.split()
    scanned = scanned + 1
    if level == "warn":
        skipped = skipped + 1
        continue
    if level == "crit":
        print("STOP:", user)
        break
    print(user, privileges.get(user, "no access"))

print("Scanned:", scanned)
print("Skipped:", skipped)
```
## One chain with three branches
The three rules stand side by side in one `if` / `elif` / `else` chain, so you can compare them with the instructions line by line. The two halves of an entry are read by position instead of being unpacked into two names.
```python
for entry in log:
    scanned = scanned + 1
    parts = entry.split()
    if parts[0] == "warn":
        skipped = skipped + 1
        continue
    elif parts[0] == "crit":
        print("STOP:", parts[1])
        break
    else:
        role = privileges.get(parts[1], "no access")
        print(parts[1], role)

print("Scanned:", scanned)
print("Skipped:", skipped)
```
## Count what you print
Every entry you reach is either skipped or printed. So this version counts the printed lines and adds the two numbers at the end. It gives the same totals without counting at the top of the loop.
```python
printed = 0
for entry in log:
    level, user = entry.split()
    if level == "warn":
        skipped = skipped + 1
        continue
    printed = printed + 1
    if level == "crit":
        print("STOP:", user)
        break
    print(user, privileges.get(user, "no access"))

scanned = printed + skipped
print("Scanned:", scanned)
print("Skipped:", skipped)
```
