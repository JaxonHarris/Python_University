Different working solutions for homework and labs. The dashboard shows them after the student
submits, beside the student's own code.

Format: "# item", then for each solution "## title", an optional line of labels, a short note
and one Python block. Labels, separated by commas: "common" marks the style most Python
programmers write, "preview L043" marks code that uses something taught later, in that lesson.
A lab solution holds only the part the student builds, named in "# item · Part 2". Every solution
is run by checks/test_solutions.py. Rebuild with tools/build_dashboard.py.

# HW-001
## One step per line
Each line does one job and every value gets its own name. It is the longest version, and the easiest to read and fix.
```python
name = input("What is your name? ")
age_text = input("How old are you? ")
age = int(age_text)
future_age = age + 5
print("Hello, " + name + ". In 5 years you will be " + str(future_age) + ".")
```
## Convert right away
Labels: common
`int()` wraps around `input()`, so the age is a number from the start. Python works from the inside out: first the question, then the conversion. The adding happens inside `str(...)`.
```python
name = input("What is your name? ")
age = int(input("How old are you? "))
print("Hello, " + name + ". In 5 years you will be " + str(age + 5) + ".")
```
## Build the sentences first
Each sentence is built and named before anything is printed. That keeps the last line short, and you can print one sentence alone to check its spaces and full stops.
```python
name = input("What is your name? ")
age = int(input("How old are you? "))
greeting = "Hello, " + name + "."
future = "In 5 years you will be " + str(age + 5) + "."
print(greeting + " " + future)
```

# LAB-01 · Part 2
## One formula for each unit
Labels: common
Each branch turns the rule into one line. A comma in `print()` adds the space between the number and the unit for you.
```python
choice = input("Output unit (c, k or f): ")
if choice not in ("c", "k", "f"):
    print("Unknown choice")
else:
    try:
        celsius = float(input("Celsius reading: "))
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
## Fahrenheit in two steps
The Fahrenheit rule has two steps, so this version gives each step its own line. If the answer is wrong, you can print `scaled` to see which step went wrong. The last line glues text with `+`, so the number needs `str()` and you add the space yourself.
```python
choice = input("Output unit (c, k or f): ")
if choice not in ("c", "k", "f"):
    print("Unknown choice")
else:
    try:
        celsius = float(input("Celsius reading: "))
    except ValueError:
        print("Not a number")
    else:
        if choice == "c":
            result = celsius
        elif choice == "k":
            result = celsius + 273.15
        else:
            scaled = celsius * 9 / 5
            result = scaled + 32
        print(str(result) + " " + choice)
```
## Print inside each branch
Here each branch does its own math and prints its own line, so there is no `result` variable. It also uses `1.8`, which is the same as 9 / 5. The cost is three `print` lines: to change how the answer looks, you would have to edit all three.
```python
choice = input("Output unit (c, k or f): ")
if choice not in ("c", "k", "f"):
    print("Unknown choice")
else:
    try:
        celsius = float(input("Celsius reading: "))
    except ValueError:
        print("Not a number")
    else:
        if choice == "c":
            print(celsius, "c")
        elif choice == "k":
            print(celsius + 273.15, "k")
        else:
            print(celsius * 1.8 + 32, "f")
```
