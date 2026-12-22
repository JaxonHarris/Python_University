# HW-048
## Sort out one channel after the other
Labels: common
For each channel, the rows get fewer in two steps: first the rows of this channel, then only the automatic ones. The three numbers are the lengths of these lists and the number of wrong pairs. The outer loop names both channels, so a channel without rows still gets its zeros.
```python
def outcomes(rows):
    result = {}
    for channel in ("web", "kiosk"):
        pairs = [(truth, guess) for name, truth, guess in rows if name == channel]
        automatic = [(truth, guess) for truth, guess in pairs if guess != "DESK"]
        wrong = sum(truth != guess for truth, guess in automatic)
        result[channel] = (len(pairs), len(automatic), wrong)
    return result
```
## Count everything in one pass
Each channel has a list with three counters, and every row raises one, two or three of them. The rows are read only once, so this also works for a stream that cannot be read again. A tuple cannot be changed. That is why the counters are lists first and become tuples at the end.
```python
def outcomes(rows):
    counters = {"web": [0, 0, 0], "kiosk": [0, 0, 0]}
    for channel, truth, guess in rows:
        counter = counters[channel]
        counter[0] += 1
        if guess != "DESK":
            counter[1] += 1
            if guess != truth:
                counter[2] += 1
    return {channel: tuple(counter) for channel, counter in counters.items()}
```
## Give each row a kind and count the kinds
`kind` says in one word what happened to a request. A `Counter` counts pairs of channel and kind. The three numbers are then small sums. You can print the `Counter` to see where the requests went, and a pair that never came counts as 0.
```python
from collections import Counter


def kind(truth, guess):
    if guess == "DESK":
        return "desk"
    return "right" if guess == truth else "wrong"


def outcomes(rows):
    seen = Counter((channel, kind(truth, guess)) for channel, truth, guess in rows)
    result = {}
    for channel in ("web", "kiosk"):
        wrong = seen[channel, "wrong"]
        automatic = seen[channel, "right"] + wrong
        result[channel] = (automatic + seen[channel, "desk"], automatic, wrong)
    return result
```
## Give the three numbers names
Labels: preview L136
A `namedtuple` is a tuple whose places have names. The result is still equal to `(4, 3, 2)`, but a reader can write `result["web"].automatic` and does not have to remember what the second number means. That prevents many mix-ups in reports.
```python
from collections import namedtuple

Outcome = namedtuple("Outcome", ["total", "automatic", "wrong_automatic"])


def outcomes(rows):
    result = {}
    for channel in ("web", "kiosk"):
        pairs = [(truth, guess) for name, truth, guess in rows if name == channel]
        automatic = [(truth, guess) for truth, guess in pairs if guess != "DESK"]
        wrong = sum(truth != guess for truth, guess in automatic)
        result[channel] = Outcome(len(pairs), len(automatic), wrong)
    return result
```

# LAB-45
## Handle missing data first
Labels: common
A missing channel gets `(0, 0)`, so a missing key and an empty week follow the same path. `continue` ends the work for this channel before anything is divided by zero. After that, the labels are checked in the order of their importance: too little data first, then the increase.
```python
def monitor(before, after):
    result = {}
    for channel in ("web", "kiosk"):
        offers_before, total_before = before.get(channel, (0, 0))
        offers_after, total_after = after.get(channel, (0, 0))
        if total_before == 0 or total_after == 0:
            result[channel] = ("missing", None)
            continue
        delta = Fraction(offers_after, total_after) - Fraction(offers_before, total_before)
        if min(total_before, total_after) < 20:
            label = "sparse"
        elif delta >= Fraction(1, 10):
            label = "review"
        else:
            label = "stable"
        result[channel] = (label, delta)
    return result
```
## Compare one channel in its own function
`compare` gets two pairs of numbers and returns the finding. Each case leaves with its own `return`, so the code has no `else` and no `continue`. `monitor` only decides which channels are compared. A third channel would be one more word in the tuple.
```python
def compare(earlier, later):
    offers_before, total_before = earlier
    offers_after, total_after = later
    if total_before == 0 or total_after == 0:
        return "missing", None
    delta = Fraction(offers_after, total_after) - Fraction(offers_before, total_before)
    if total_before < 20 or total_after < 20:
        return "sparse", delta
    if delta >= Fraction(1, 10):
        return "review", delta
    return "stable", delta


def monitor(before, after):
    nothing = (0, 0)
    return {channel: compare(before.get(channel, nothing), after.get(channel, nothing))
            for channel in ("web", "kiosk")}
```
## Work out each rate separately
`rate` gives the exact share for one week, or `None` if there is nothing to measure. The main function compares two rates and no longer sees how they were made. The label stands in one line with two conditions. If you find that hard to read, use the longer form with `if` and `elif`.
```python
def rate(week, channel):
    offers, total = week.get(channel, (0, 0))
    return Fraction(offers, total) if total else None


def monitor(before, after):
    result = {}
    for channel in ("web", "kiosk"):
        old, new = rate(before, channel), rate(after, channel)
        if old is None or new is None:
            result[channel] = ("missing", None)
        else:
            sparse = before[channel][1] < 20 or after[channel][1] < 20
            rising = new - old >= Fraction(1, 10)
            label = "sparse" if sparse else "review" if rising else "stable"
            result[channel] = (label, new - old)
    return result
```
