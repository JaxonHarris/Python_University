# HW-041
## Count the pairs with a Counter
Labels: common
A `Counter` counts whole tuples, so one line prepares every number you need. Asking for a pair that never came gives 0 and no error. That is why the version without any traffic needs no special case. `10 * bad >= total` asks for 10 percent without a division.
```python
def counts(rows):
    seen = Counter(rows)
    result = {}
    for version in ("old", "new"):
        bad = seen[version, "timeout"] + seen[version, "rejected"]
        total = bad + seen[version, "ok"]
        result[version] = (bad, total, total >= 20 and 10 * bad >= total)
    return result
```
## Pick the outcomes of one version
First the outcomes of one version go into a list, then a small function judges that list. `judge` knows nothing about versions, so it is easy to test. The rows are read once for each version, which does not matter for two versions.
```python
def judge(outcomes):
    total = len(outcomes)
    bad = total - outcomes.count("ok")
    return bad, total, total >= 20 and 10 * bad >= total


def counts(rows):
    result = {}
    for version in ("old", "new"):
        result[version] = judge([outcome for name, outcome in rows if name == version])
    return result
```
## Count in two plain dictionaries
Both dictionaries start with a 0 for each version, so no version can be missing in the answer. The loop asks only one question: was it `ok` or not? A new kind of failure would be counted as bad without a change. In the first version you would have to add it.
```python
def counts(rows):
    totals = {"old": 0, "new": 0}
    failures = {"old": 0, "new": 0}
    for version, outcome in rows:
        totals[version] += 1
        if outcome != "ok":
            failures[version] += 1
    result = {}
    for version, total in totals.items():
        bad = failures[version]
        result[version] = (bad, total, total >= 20 and 10 * bad >= total)
    return result
```

# LAB-38
## Filter, then sort by minute and sequence
Labels: common
The comprehension keeps the events of one token, and `key` says what to sort by. In `recovered`, the loop checks one window after the other and leaves at the first problem. `change + 5 * index` gives the start that each window should have. Percent is compared by multiplying, so no rounding can creep in.
```python
def timeline(events, token):
    matching = [event for event in events if event[2] == token]
    return sorted(matching, key=lambda event: (event[0], event[1]))


def recovered(change, windows):
    if len(windows) != 2:
        return False
    for index, (start, entries, outcomes, bad) in enumerate(windows):
        if start != change + 5 * index or entries != outcomes:
            return False
        if entries < 50 or 100 * bad > 2 * entries:
            return False
    return True
```
## Say what a healthy window is
Tuples are compared from left to right: first the minute, then the sequence. So `sorted` needs no key here. Because every sequence number is different, it never has to compare the texts. `is_healthy` holds the rule for one window, and `recovered` asks it twice.
```python
def timeline(events, token):
    return [event for event in sorted(events) if event[2] == token]


def is_healthy(window, expected_start):
    start, entries, outcomes, bad = window
    if start != expected_start or entries != outcomes:
        return False
    return entries >= 50 and bad * 50 <= entries


def recovered(change, windows):
    if len(windows) != 2:
        return False
    first, second = windows
    return is_healthy(first, change) and is_healthy(second, change + 5)
```
## Compare the start times as a list
One comparison checks both start times, their order and the number of windows. If there are three windows or only one, the lists differ. After that, `all` asks the same question about every window. `itemgetter(0, 1)` is a ready-made key for "minute, then sequence".
```python
from operator import itemgetter


def timeline(events, token):
    found = []
    for event in events:
        if event[2] == token:
            found.append(event)
    found.sort(key=itemgetter(0, 1))
    return found


def recovered(change, windows):
    if [window[0] for window in windows] != [change, change + 5]:
        return False
    return all(entries == outcomes and entries >= 50 and 100 * bad <= 2 * entries
               for _, entries, outcomes, bad in windows)
```
