# HW-034
## Reject bad input, then pick a label
Labels: common
The two checks at the top stop everything that is not a sensible pair of numbers. The rest can trust its values and reads like the instructions. The order matters: a room with 0 seats and 0 bookings is `closed`, so this question must come before `full`.
```python
def room(seats, booked):
    if type(seats) is not int or type(booked) is not int:
        raise ValueError("seats and bookings must be whole numbers")
    if not 0 <= booked <= seats:
        raise ValueError("the bookings must fit into the room")
    if seats == 0:
        return "closed"
    if booked == seats:
        return "full"
    return "space"
```
## Count the free seats
The number of free seats answers almost everything. Below 0 is a mistake, above 0 means `space`, and exactly 0 is `full` or `closed`. The loop checks both numbers with the same rule. You would like this version if the sign should show the number of free seats one day.
```python
def room(seats, booked):
    for count in (seats, booked):
        if type(count) is not int or count < 0:
            raise ValueError("counts must be whole numbers from 0 up")
    free = seats - booked
    if free < 0:
        raise ValueError("more bookings than seats")
    if free > 0:
        return "space"
    return "full" if seats else "closed"
```
## Take the first rule that fits
Each line holds a condition and its label, and `next` picks the first line whose condition is true. The last line is always true, so there is always an answer. A table like this helps when the list of labels gets long. For three labels, `if` is easier to read.
```python
def is_count(value):
    return type(value) is int and value >= 0


def room(seats, booked):
    if not is_count(seats) or not is_count(booked) or booked > seats:
        raise ValueError("need whole numbers with bookings up to seats")
    labels = [
        (seats == 0, "closed"),
        (booked == seats, "full"),
        (True, "space"),
    ]
    return next(label for fits, label in labels if fits)
```

# LAB-31
## Use else after a good read
Labels: common
Only the risky line stands inside `try`. The `else` part runs when the read worked. This way, a `TimeoutError` can come only from `read`, and never from your own rule by mistake. `classify` stays a pure rule without any reading.
```python
def classify(row):
    free = row.get("free")
    if type(free) is not int or free < 0:
        return "unknown"
    if free == 0:
        return "full"
    return "space"


def display(code, read):
    try:
        row = read(code)
    except TimeoutError:
        state = "unknown"
    else:
        state = classify(row)
    return {"branch": code, "state": state}
```
## Turn a timeout into an empty row
A row without a `free` field is already `unknown`. So a timeout can simply become an empty row, and `classify` decides in every case. The word `unknown` then exists in one place only. The drawback: later you cannot tell a timeout from a bad row.
```python
def classify(row):
    free = row.get("free")
    if type(free) is int and free >= 0:
        return "space" if free else "full"
    return "unknown"


def display(code, read):
    try:
        row = read(code)
    except TimeoutError:
        row = {}
    return {"branch": code, "state": classify(row)}
```
## Start with unknown
Both functions begin with the careful answer and change it only when they know more. If you forget a case, the sign says `unknown` and not something wrong. That is a good habit for displays that people rely on.
```python
def classify(row):
    state = "unknown"
    free = row.get("free")
    if type(free) is int:
        if free > 0:
            state = "space"
        elif free == 0:
            state = "full"
    return state


def display(code, read):
    answer = {"branch": code, "state": "unknown"}
    try:
        row = read(code)
    except TimeoutError:
        return answer
    answer["state"] = classify(row)
    return answer
```
