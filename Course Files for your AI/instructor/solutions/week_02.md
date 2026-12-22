# HW-003
## Check from the top down
Labels: common
The grade chain starts with the highest score. By the time Python reaches `elif`, it already knows the score is below 90, so one comparison is enough. The other tasks use the shortest condition that says what you mean.
```python
score = 82
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
else:
    print("C")

x = 1
print(1 <= x <= 10)
x = 11
print(1 <= x <= 10)

has_pass = True
has_host = False
print(has_pass or has_host)
has_pass = False
has_host = True
print(has_pass or has_host)
has_host = False
print(has_pass or has_host)

approved = True
locked = False
print(approved and not locked)
locked = True
print(not (approved and not locked))

name = ""
if name:
    print(name[0])
else:
    print("no name")

text = input("Whole number: ")
rejected = 0
while not text.isdigit():
    rejected = rejected + 1
    text = input("Whole number: ")
print(rejected)
print(int(text))
```
## Check from the bottom up
The same decisions in the opposite order. The grade chain starts with the lowest scores, so it uses `<`. T4 asks when printing is blocked: it is not approved, or it is locked. T6 keeps the state of the loop in a True/False variable, `valid`.
```python
score = 82
if score < 80:
    print("C")
elif score < 90:
    print("B")
else:
    print("A")

x = 1
print(x >= 1 and x <= 10)
x = 11
print(x >= 1 and x <= 10)

has_pass = True
has_host = False
print(has_host or has_pass)
has_pass = False
has_host = True
print(has_host or has_pass)
has_host = False
print(has_host or has_pass)

approved = True
locked = False
print(approved and not locked)
locked = True
print(not approved or locked)

name = ""
if name == "":
    print("no name")
else:
    print(name[0])

rejected = 0
valid = False
while not valid:
    text = input("Whole number: ")
    if text.isdigit():
        valid = True
    else:
        rejected = rejected + 1
print(rejected)
print(int(text))
```
## Name each decision
Each condition gets a name before it is used, so the `print` and `if` lines read almost like English. The reading room and the number range are written the other way round: a visitor is refused only without a pass and without a host. T6 counts every try and subtracts the last one, which was accepted.
```python
score = 82
is_a = score >= 90
is_b = 80 <= score < 90
if is_a:
    print("A")
elif is_b:
    print("B")
else:
    print("C")

x = 1
outside = x < 1 or x > 10
print(not outside)
x = 11
outside = x < 1 or x > 10
print(not outside)

has_pass = True
has_host = False
refused = not has_pass and not has_host
print(not refused)
has_pass = False
has_host = True
refused = not has_pass and not has_host
print(not refused)
has_host = False
refused = not has_pass and not has_host
print(not refused)

approved = True
locked = False
allowed = approved and not locked
print(allowed)
locked = True
allowed = approved and not locked
print(not allowed)

name = ""
is_empty = name == ""
if is_empty:
    print("no name")
else:
    print(name[0])

tries = 0
text = ""
while not text.isdigit():
    text = input("Whole number: ")
    tries = tries + 1
print(tries - 1)
print(int(text))
```
## Decide inside one line
Labels: preview L049
`"A" if score >= 90 else "C"` is a value that depends on a condition. It fits where you would write any other value, for example inside `print`. It suits short choices between two values, such as the visitor's name in T5. For the grade with three results, the longer `if` chain is easier to read.
```python
score = 82
grade = "A" if score >= 90 else "B" if score >= 80 else "C"
print(grade)

x = 1
print(1 <= x <= 10)
x = 11
print(1 <= x <= 10)

has_pass = True
has_host = False
print(has_pass or has_host)
has_pass = False
has_host = True
print(has_pass or has_host)
has_host = False
print(has_pass or has_host)

approved = True
locked = False
print(approved and not locked)
locked = True
print(not (approved and not locked))

name = ""
print(name[0] if name else "no name")

text = input("Whole number: ")
rejected = 0
while not text.isdigit():
    rejected += 1
    text = input("Whole number: ")
print(rejected)
print(int(text))
```

# LAB-02 · Parts 2-3
## Ask, then repeat while it is wrong
Labels: common
The first question comes before the loop. The loop runs only for a wrong entry, so its body holds just the message and the next question. `isdigit()` stands first in the condition: if it is False, Python skips the part with `int()`, which would crash on `abc`.
```python
text = input("Age (0-120): ")
while not (text.isdigit() and 0 <= int(text) <= 120):
    print("Enter an age from 0 through 120")
    text = input("Age (0-120): ")
age = int(text)

if age < 13:
    print("Family")
elif age < 18:
    print("Teen")
else:
    print("Adult")
```
## A True/False switch
`valid` starts as False and turns True only for a good entry. There is one `input()` line instead of two. The chain names both ends of the two lower bands, exactly as the rule table does.
```python
valid = False
while not valid:
    text = input("Age (0-120): ")
    if text.isdigit() and int(text) <= 120:
        valid = True
    else:
        print("Enter an age from 0 through 120")
age = int(text)

if 0 <= age <= 12:
    print("Family")
elif 13 <= age <= 17:
    print("Teen")
else:
    print("Adult")
```
## Start with an impossible age
`age` starts at -1, which is outside the range, so the loop always runs at least once. It changes only when the entry is made of digits. The chain works from the oldest band down.
```python
age = -1
while age < 0 or age > 120:
    text = input("Age (0-120): ")
    if text.isdigit():
        age = int(text)
    if age < 0 or age > 120:
        print("Enter an age from 0 through 120")

if age >= 18:
    print("Adult")
elif age >= 13:
    print("Teen")
else:
    print("Family")
```
