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
## Fill in the blanks with an f-string
Labels: preview L043
The `f` before the quotes tells Python to replace each `{...}` with its value. You need no `+` and no `str()`, and the spaces are easier to see. Most Python programmers write it this way once they know it.
```python
name = input("What is your name? ")
age = int(input("How old are you? "))
print(f"Hello, {name}. In 5 years you will be {age + 5}.")
```

# HW-002
## Print each answer directly
Labels: common
The calculation goes straight into `print()`. That is short and clear when you need a value only once. The swap still needs its extra name, `temp`, to hold the first value.
```python
miles = 18
hours = 3
print(miles / hours)

price = 7.99
print(price * 4)
print(round(price * 4))

first = "Mira"
last = "Lane"
print(first + " " + last)
print(last + ", " + first)

x = 10
y = 3
print(x / y)
print(x // y)
print(x % y)

a = 1
b = 2
temp = a
a = b
b = temp
print(a, b)

n = 5
n = n + 5
m = n
n = n * 2
print(n, m)  # m still names 10. Only the name n moved on to 20.
```
## Name every result
Each answer is saved under a name before it is printed. The names explain the numbers, and `total` is worked out once and used twice.
```python
miles = 18
hours = 3
speed = miles / hours
print(speed)

price = 7.99
total = price * 4
whole_dollars = round(total)
print(total)
print(whole_dollars)

first = "Mira"
last = "Lane"
normal_order = first + " " + last
last_name_first = last + ", " + first
print(normal_order)
print(last_name_first)

x = 10
y = 3
exact = x / y
whole_times = x // y
left_over = x % y
print(exact)
print(whole_times)
print(left_over)

a = 1
b = 2
old_a = a
a = b
b = old_a
print(a, b)

n = 5
n = n + 5
m = n
n = n * 2
print(n, m)  # m still names 10. Only the name n moved on to 20.
```
## Commas instead of plus signs
A comma in `print()` puts a space between the values, so the names need less gluing. The remainder is worked out by hand here: take the whole groups of 3 away from 10 and see what is left. `x % y` does the same in one step. The swap saves `b` first, which works just as well as saving `a`.
```python
miles = 18
hours = 3
print(miles / hours)

price = 7.99
total = price * 4
print(total)
print(round(total))

first = "Mira"
last = "Lane"
print(first, last)
print(last + ",", first)

x = 10
y = 3
whole_times = x // y
print(x / y)
print(whole_times)
print(x - whole_times * y)

a = 1
b = 2
temp = b
b = a
a = temp
print(a, b)

n = 5
n = n + 5
m = n
n = n * 2
print(n, m)  # m still names 10. Only the name n moved on to 20.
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
Here each branch does its own math and prints its own line, so there is no `result` variable. It also uses `1.8`, which is the same as 9 / 5. A reading of 37 then shows `98.60000000000001`, a tiny rounding difference that is normal. The cost of this version is three `print` lines: to change how the answer looks, you would have to edit all three.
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
