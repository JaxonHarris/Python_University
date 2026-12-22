# HW-018
## A counter in the closure
Labels: common
`number` lives in `make_roll`, and `nonlocal` lets the inner function change it. Every call of `make_roll` creates a new `number`, so two rolls never disturb each other. The number goes up only after the check, so a blank code uses no ticket.
```python
def make_roll(prefix):
    number = 0

    def issue(code):
        nonlocal number
        clean = code.strip()
        if not clean:
            raise ValueError("the code is blank")
        number += 1
        return prefix, number, clean

    return issue


def issue_all(issue, codes):
    return [issue(code) for code in codes]
```
## Keep the issued codes
The closure remembers a list of the codes it has issued. The ticket number is simply the length of that list. There is no `nonlocal`, because the name `issued` always points at the same list: only its contents change. You could later show which codes went out.
```python
def make_roll(prefix):
    issued = []

    def issue(code):
        clean = code.strip()
        if clean == "":
            raise ValueError("the code is blank")
        issued.append(clean)
        return prefix, len(issued), clean

    return issue


def issue_all(issue, codes):
    results = []
    for code in codes:
        results.append(issue(code))
    return results
```
## Store the next number
This one remembers the number of the **next** ticket, like a roll of paper tickets in a machine. The result is built first, then the roll moves on. The good case comes first, and the error is the last line.
```python
def make_roll(prefix):
    next_number = 1

    def issue(code):
        nonlocal next_number
        clean = code.strip()
        if clean:
            ticket = (prefix, next_number, clean)
            next_number += 1
            return ticket
        raise ValueError("the code is blank")

    return issue


def issue_all(issue, codes):
    tickets = []
    for code in codes:
        ticket = issue(code)
        tickets.append(ticket)
    return tickets
```

# LAB-15
## Three layers with @wraps
Labels: common
A decorator factory has three layers: the outer function takes the setting, the middle one takes the function, and the inner one takes the call. `*args` and `**kwargs` pass every argument on. `@wraps(fn)` keeps the name and the docstring.
```python
def tag(mark):
    def decorate(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            return mark + "[" + fn(*args, **kwargs) + "]"
        return wrapper
    return decorate


def record(events):
    def decorate(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            events.append(("try", fn.__name__))
            result = fn(*args, **kwargs)
            events.append(("ok", result))
            return result
        return wrapper
    return decorate
```
## Do the work of @wraps by hand
These three lines are the most important part of what `@wraps(fn)` does: copy the name, copy the docstring and remember the original function. Real programs use `@wraps`, but writing it out once shows that there is no magic in it.
```python
def tag(mark):
    def decorate(fn):
        def wrapper(*args, **kwargs):
            text = fn(*args, **kwargs)
            return f"{mark}[{text}]"
        wrapper.__name__ = fn.__name__
        wrapper.__doc__ = fn.__doc__
        wrapper.__wrapped__ = fn
        return wrapper
    return decorate


def record(events):
    def decorate(fn):
        def wrapper(*args, **kwargs):
            events.append(("try", fn.__name__))
            result = fn(*args, **kwargs)
            events.append(("ok", result))
            return result
        wrapper.__name__ = fn.__name__
        wrapper.__doc__ = fn.__doc__
        wrapper.__wrapped__ = fn
        return wrapper
    return decorate
```
## Work out fixed things once
What never changes is prepared before the first call: the opening text in `tag` and the function's name in `record`. The last line shows another way to use `wraps`: `@wraps(fn)` above a function means the same as calling `wraps(fn)(wrapper)`.
```python
def tag(mark):
    opening = mark + "["

    def decorate(fn):
        def wrapper(*args, **kwargs):
            return opening + fn(*args, **kwargs) + "]"
        return wraps(fn)(wrapper)
    return decorate


def record(events):
    def decorate(fn):
        attempt = ("try", fn.__name__)

        def wrapper(*args, **kwargs):
            events.append(attempt)
            result = fn(*args, **kwargs)
            events.append(("ok", result))
            return result
        return wraps(fn)(wrapper)
    return decorate
```
