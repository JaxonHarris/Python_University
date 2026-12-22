# HW-030
## Loop forever and return on None
Labels: common
`while True` keeps the generator waiting for the next value. `None` ends it with `return`, which hands the number of deliveries to `yield from`. The `finally` block runs on every way out: after `None`, after `close` and after an error.
```python
def batch(events):
    deliveries, copies = 0, 0
    try:
        while True:
            size = yield deliveries, copies
            if size is None:
                return deliveries
            deliveries += 1
            copies += size
    finally:
        events.append("closed")
```
## Put the end into the condition
The first `yield` stands before the loop, so the condition can say when the work is over. You read `while size is not None` and know the rule at once. The price is a second `yield` line that must stay the same as the first.
```python
def batch(events):
    deliveries, copies = 0, 0
    try:
        size = yield deliveries, copies
        while size is not None:
            deliveries += 1
            copies += size
            size = yield deliveries, copies
        return deliveries
    finally:
        events.append("closed")
```
## Collect the sizes in a list
One list replaces both counters: its length is the number of deliveries and its sum is the number of copies. The two can never disagree. But the list grows with each delivery and is added up again every time. Keep the counters for a batch that runs all day.
```python
def batch(events):
    sizes = []
    try:
        while True:
            size = yield len(sizes), sum(sizes)
            if size is None:
                break
            sizes.append(size)
        return len(sizes)
    finally:
        events.append("closed")
```

# LAB-27
## Group and add as you go
Labels: common
`chain.from_iterable` turns the batches into one stream, and `groupby` cuts it where the branch changes. Each group is added up before the loop moves on. That matters, because `groupby` throws the old group away when you ask for the next one.
```python
def runs(batches):
    records = chain.from_iterable(batches)
    for branch, group in groupby(records, key=itemgetter(0)):
        yield branch, sum(count for _, count in group)


def make_labeler(builds):
    @lru_cache(maxsize=2)
    def label(branch, revision):
        builds.append((branch, revision))
        return f"{branch}@{revision}"

    return label


def report(batches, revision, label):
    return [(label(branch, revision), total) for branch, total in runs(batches)]
```
## Spell out every step
The sums and the report are built with plain loops, and a `lambda` says which part of a record is the branch. The cache is added in the last line of `make_labeler`. That is all the `@` line does: it calls `lru_cache` and hands it your function. This version is longer, but easy to follow with a debugger.
```python
def runs(batches):
    records = chain.from_iterable(batches)
    for branch, group in groupby(records, key=lambda record: record[0]):
        total = 0
        for record in group:
            total += record[1]
        yield branch, total


def make_labeler(builds):
    def label(branch, revision):
        builds.append((branch, revision))
        return branch + "@" + revision

    return lru_cache(maxsize=2)(label)


def report(batches, revision, label):
    lines = []
    for branch, total in runs(batches):
        lines.append((label(branch, revision), total))
    return lines
```
## Build it from ready-made tools
`runs` returns a generator expression instead of using `yield`, and `map` picks the counts. `partial` fixes the first argument of `write_label`, so the cached function only takes a branch and a revision. This is short, but the reader has to know all of these tools.
```python
from functools import lru_cache, partial


def runs(batches):
    groups = groupby(chain.from_iterable(batches), key=itemgetter(0))
    return ((branch, sum(map(itemgetter(1), group))) for branch, group in groups)


def write_label(builds, branch, revision):
    builds.append((branch, revision))
    return "{}@{}".format(branch, revision)


def make_labeler(builds):
    return lru_cache(maxsize=2)(partial(write_label, builds))


def report(batches, revision, label):
    return [(label(branch, revision), total) for branch, total in runs(batches)]
```
