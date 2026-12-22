# W7 · Which totals survive the stream?

After [L081](../week_27/class_081.html) · Objectives 5.1–5.3 · CPython 3.12 · 100 minutes

Meridian receives book weights from two desks. A supervisor wants an alert after each pair of accepted readings, a record of consecutive branch runs and a separate end-of-day total per branch. Each question needs a different stopping or grouping rule.

Use synthetic inputs. Each Python block stands alone. Before running, draw the values in the order the consumer will see them. On paper, cross out each record as you consume it.

## 1 · Follow a two-reading batch (25 minutes)

```python
class Skip(Exception):
    pass

def pair(log):
    accepted = []
    try:
        while len(accepted) < 2:
            try:
                weight = yield len(accepted)
            except Skip:
                log.append("skipped")
            else:
                accepted.append(weight)
        return sum(accepted)
    finally:
        log.append("pair closed")

def desk(log):
    try:
        total = yield from pair(log)
        return ("batch", total)
    finally:
        log.append("desk closed")

events = []
stream = desk(events)
print(next(stream))
print(stream.send(4))
print(stream.throw(Skip()))
try:
    stream.send(7)
except StopIteration as done:
    print(done.value)
print(events)
```

At the first pause the inner generator yields 0. Sending 4 supplies the missing value of the yield expression. The next pause reports one accepted reading. Throwing Skip routes the exception to the waiting expression. Its handler records the skip and the next count stays at one. The final send completes the pair. The inner return value becomes the result of yield from. The outer return travels to the caller in StopIteration.value. Neither return produces an additional ordinary yielded item.

**Repeat with a fresh stream each time.** Start with next and send 4, then try each ending separately.

1. Call `stream.close()` twice. Predict the cleanup order and the number of log entries.
2. Call `stream.throw(ValueError("bad reading"))` inside a matching handler. Does the outer caller get a batch?
3. Start an entirely new stream and call `send(4)` before next. Identify the missing step.

Closing a suspended generator requests shutdown through GeneratorExit. A generator that yields during that shutdown causes RuntimeError. A second close on an already closed generator is harmless. Other cleanup errors can propagate. In a real pipeline decide who closes an abandoned stream.

## 2 · Preserve order or collect totals? (25 minutes)

```python
from itertools import accumulate, chain, groupby, starmap
from operator import itemgetter

morning = [("E", 2, 3), ("W", 1, 4)]
evening = [("W", 2, 1), ("E", 1, 5)]

def weigh(branch, copies, weight):
    return branch, copies * weight

def runs(rows):
    for branch, group in groupby(rows, key=itemgetter(0)):
        yield branch, sum(weight for _, weight in group)

rows = starmap(weigh, chain(morning, evening))
print(list(runs(rows)))
print(list(rows))
again = starmap(weigh, chain(morning, evening))
print(list(runs(sorted(again, key=itemgetter(0)))))
print(list(accumulate([6, 4, 2, 5])))
```

Chain visits morning and then evening. Starmap unpacks each row into a call. The two West rows touch across the batch boundary. The East rows are separated. Sorting by branch puts all East records together but loses the original sequence of visits. Building the sorted list also forces complete input consumption.

Accumulate emits each running result. Rebuild the iterator and feed the transformed weights to accumulate instead of using the literal list. Why would reusing rows produce no results?

**Shared iterator trap.** On paper, start `g = groupby("EEW")`, then assign `_, east = next(g)` and `_, west = next(g)`. Predict `list(east)` and `list(west)` in that order. The groups share their source. Materialize a group before advancing if you need it later. For a huge unsorted input and a small known set of branches, consider a dictionary of running totals. Compare retained data with sorting and with reporting only adjacent runs.

## 3 · Bind the right value (20 minutes)

```python
from functools import partial, reduce
from operator import add

def scaled(factor):
    return lambda value: factor * value

def multiply(factor, value):
    return factor * value

late = [lambda x: x * factor for factor in (2, 3)]
bound = [scaled(factor) for factor in (2, 3)]
print([fn(5) for fn in late])
print([fn(5) for fn in bound])
double = partial(multiply, 2)
print(scaled(2)(5), double(5))
print(reduce(add, map(double, [2, 3, 4]), 0))
```

The first functions look up a shared loop variable later. The second group closes over a distinct argument from each call. A default argument such as `lambda x, factor=factor: x * factor` can also capture a current value. The curried form takes the arguments in successive calls. Partial application fixes the first argument of an existing function. Map accepts a function and reduce combines results with an initial value.

Rewrite the final expression with a loop. Which version makes it easiest to reject a negative reading with its position? Which gives the clearest result on empty input?

## 4 · Decide what to remember (10 minutes)

```python
from functools import cache, lru_cache

def label(branch, revision):
    return f"{branch}/{revision}"

for wrap in (cache, lru_cache(maxsize=2)):
    lookup = wrap(label)
    for branch in "EWESEW":
        lookup(branch, 1)
    info = lookup.cache_info()
    print(info.hits, info.misses, info.currsize)
    lookup.cache_clear()
```

Write the keys from least to most recently used after each access. The unbounded cache can retain every distinct key. The bounded one limits entry count. Large results can still consume considerable memory. Both hold references to arguments and results. A list as a branch would fail hashing before the function body runs.

The example makes reuse observable. Formatting a short string may be cheaper than managing a cache. Measure representative workloads and check whether repeated calls may safely share one result. Explain the consequence of leaving revision out of a key when labels change.

## 5 · Independent dispatch report (20 minutes)

Implement `summaries(batches)` returning a pair of lists. Each batch supplies triples of branch, copies and integer weight. Inputs are valid, finite and may be single-use iterators. Compute a list of consecutive run totals as branch and weight pairs, preserving runs across batch boundaries. Also return a list of all-day branch totals sorted by branch. Consume the original input once. Keep only the output, current run and one total per branch. Do not sort the input records.

Use batches `[("N", 2, 4), ("S", 1, 2)]`, an empty batch and `[("S", 3, 1), ("N", 1, 6)]`. Test empty input, one branch and a generator of generators. Put together both outputs, your implementation, generator endings, cache trace and a short explanation of where you chose iteration over eager evaluation. Then compare with the answer notes.

Review [Pack 27](../week_27/README.md), [iterator tools](https://docs.python.org/3.12/library/itertools.html) and [function tools](https://docs.python.org/3.12/library/functools.html). Return to the [workshops](README.md).
