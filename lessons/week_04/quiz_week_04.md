# Week 4 Quiz — Files and functions

**Saturday, Jan 16, 2027 · After the Week 4 lab**  
**10 questions · 30 minutes · Timed · Closed-book**

Copy this quiz into `submissions/quiz_week_04_answers.md` and leave the original
unchanged. Close your notes, lesson files, lab and browser tabs. Use no internet,
AI or Python interpreter. You may use scratch paper.

Set a 30-minute timer and start it before reading Q1. Answer all ten questions
in your copy. Expand the answer spaces as needed. Trace code by hand and show
your reasoning briefly. Use quoted strings with `\n` to show exact file contents.
Each question stands alone. Stop writing when the timer ends and save your copy.

## Reading files · 8 minutes

### Q1. Three reads

The entire contents of `shift.txt` are `"north\nsouth\n"`. What value does
each variable hold after this block? Explain the third result.

```python
with open("shift.txt") as shift:
    first = shift.readline()
    second = shift.readline()
    third = shift.readline()
```

```text
first  =
second =
third  =
Reason —
```

### Q2. Follow the roster

The file `roster.txt` contains these three lines.

```text
pump 4, sector 8, online
gate 2, sector 3, offline
meter 6, sector 8, offline
```

What appears on the screen, in order? Explain how the program decides which
devices to show.

```python
with open("roster.txt") as roster:
    for line in roster:
        device, sector, status = line.strip().split(", ")
        if status == "offline":
            print(device)
```

```text
Output —

Reason —
```

### Q3. Find the closing point

At which point does Python close the file below? Explain what the indentation
tells you and whether you need to add a call to `log.close()`.

```python
with open("shift.txt") as log:
    entry = log.readline()
    label = entry.strip()
print(label)
```

**Answer** ________________________________________________

## Writing files · 8 minutes

### Q4. Two kinds of report

A supervisor wants a daily report that replaces yesterday's report and a
history file that keeps every previous entry. Both files already exist.
Which mode would you pass to `open()` for each file? Explain each choice.

**Daily report** __________________________________________

**History file** __________________________________________

### Q5. Trace the writes

Before this code runs, `alerts.txt` contains `"old\n"`. Give the exact file
contents after both blocks finish. Explain where each line ends.

```python
with open("alerts.txt", "w") as alerts:
    alerts.write("gate")
    alerts.write(" 12\n")
with open("alerts.txt", "a") as alerts:
    alerts.write("pump 5")
```

**File contents** _________________________________________

**Reason** ________________________________________________

### Q6. Repair a report

The supervisor wants one device per line, including a newline after the last
device. The program below puts both devices on one line. Rewrite only the
`report.write(...)` line to fix it.

```python
devices = ["meter 3", "gate 7"]
with open("devices.txt", "w") as report:
    for device in devices:
        report.write(device)
```

```python
# Your replacement line

```

## Functions and the Meridian pipeline · 14 minutes

### Q7. Definition and call

What prints, in order? Identify the parameter in the definition and the
argument supplied by the call.

```python
def announce(sector):
    print("Checking " + sector)

print("Start")
announce("sector 6")
```

```text
Output —

Parameter —
Argument —
```

### Q8. A missing result

What two lines appear on the screen? Rewrite the body of `clean` so that
`result` holds the cleaned device name and only the final `print` displays it.

```python
def clean(device):
    print(device.strip())

result = clean("  valve 3  ")
print(result)
```

**Original output** _______________________________________

```python
# Your revised function body

```

### Q9. Follow the values

Which function runs first in the final expression? Give the value returned
by each function and the exact text printed.

```python
def sector_name(line):
    device, sector, status = line.strip().split(", ")
    return sector

def heading(name):
    return "[" + name.upper() + "]"

print(heading(sector_name("pump 8, sector 2, online\n")))
```

```text
First call and returned value —
Second call and returned value —
Printed text —
```

### Q10. Connect the pipeline

The Meridian team has already defined three functions.

- `process_line(line)` returns one formatted device line.
- `count_offline(lines)` returns the number of offline devices.
- `build_report(lines)` calls both helpers and returns the complete report as one string.

Write only the code that connects the files to these functions. Read
`roster.txt` into a list of raw lines, call `build_report` once, and replace
the contents of `roster_report.txt` with the returned text. Use a separate
`with` block for each file. Leave the input file unchanged.

```python
# Your code






```
