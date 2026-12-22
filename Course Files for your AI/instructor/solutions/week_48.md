# HW-051
## Check all numbers in a loop
Labels: common
All four numbers have the same basic rule, so one loop checks them. The extra rule for `minutes` follows in its own line. After that, the calculation is short. The spare time may be negative, and it is not cut off at 0, because the manager must see the shortage.
```python
def headroom(available, fixed, accepted, minutes):
    for number in (available, fixed, accepted, minutes):
        if type(number) is not int or number < 0:
            raise ValueError("need whole numbers from 0 up")
    if minutes == 0:
        raise ValueError("a case must take at least one minute")
    needed = fixed + accepted * minutes
    return needed, available - needed
```
## Say which number is wrong
`check` gets the name of the value and its smallest allowed number. The rule for `minutes` is then nothing special: it just starts at 1. The error names the value, which saves time when a form has many fields.
```python
def check(name, value, smallest):
    if type(value) is not int or value < smallest:
        raise ValueError(f"{name} must be a whole number from {smallest} up")


def headroom(available, fixed, accepted, minutes):
    check("available", available, 0)
    check("fixed", fixed, 0)
    check("accepted", accepted, 0)
    check("minutes", minutes, 1)
    needed = fixed + accepted * minutes
    return needed, available - needed
```
## Subtract as on a bank statement
This version starts with the available minutes and takes away one item after the other. The needed time comes last, as the difference. If there were more items, such as breaks and training, each would be one more line. The type is checked before `min` compares the numbers.
```python
def headroom(available, fixed, accepted, minutes):
    numbers = [available, fixed, accepted, minutes]
    if any(type(number) is not int for number in numbers):
        raise ValueError("need whole numbers")
    if min(numbers) < 0 or minutes == 0:
        raise ValueError("need numbers from 0 up and at least one minute per case")
    spare = available
    spare -= fixed
    spare -= accepted * minutes
    return available - spare, spare
```

# LAB-48
## Use one formula for the whole period
Labels: common
The setup is paid once, the monitoring once a week and the rate once for each request. `len` counts the weeks, and this includes weeks without requests. In `advise`, the margins are worked out before the decision, because they are part of every answer, even of a "stop".
```python
def total(volumes, option):
    if not volumes:
        raise ValueError("the period needs at least one week")
    setup, weekly, rate = option
    return setup + weekly * len(volumes) + rate * sum(volumes)


def advise(control, scenarios):
    margins = [available - fixed - accepted * minutes
               for available, fixed, accepted, minutes in scenarios]
    if control == "fail":
        status = "stop"
    elif control == "missing" or not margins or min(margins) < 0:
        status = "hold"
    else:
        status = "review"
    return status, margins
```
## Add up week by week
The loop follows the calendar and adds the cost of each week. That makes it easy to print the running total and to see in which week one option gets cheaper than the other. In `advise`, each reason has its own `if` and leaves at once.
```python
def total(volumes, option):
    if not volumes:
        raise ValueError("the period needs at least one week")
    setup, weekly, rate = option
    cost = setup
    for requests in volumes:
        cost += weekly + rate * requests
    return cost


def margin(scenario):
    available, fixed, accepted, minutes = scenario
    return available - (fixed + accepted * minutes)


def advise(control, scenarios):
    margins = [margin(scenario) for scenario in scenarios]
    if control == "fail":
        return "stop", margins
    if control == "missing" or len(margins) == 0:
        return "hold", margins
    if any(spare < 0 for spare in margins):
        return "hold", margins
    return "review", margins
```
## Say what must be true for a review
Here the good case is described once: the controls pass, there is a scenario, and every margin is 0 or more. Everything else is a "hold", so a new kind of problem can never become a "review" by accident. `all` alone would accept an empty list. That is why `margins` is checked too.
```python
def total(volumes, option):
    if len(volumes) == 0:
        raise ValueError("the period needs at least one week")
    setup, weekly, rate = option
    return setup + sum(weekly + rate * requests for requests in volumes)


def advise(control, scenarios):
    margins = []
    for available, fixed, accepted, minutes in scenarios:
        needed = fixed + accepted * minutes
        margins.append(available - needed)
    if control == "fail":
        return "stop", margins
    ready = control == "pass" and margins and all(spare >= 0 for spare in margins)
    return "review" if ready else "hold", margins
```
