---
format: deep
prereq: Lesson 080 (`groupby` and one-pass iterators), Lesson 079 (generators), plus earlier work with decorators and the measurement habits from Pack 24.
recall-answer: Without sorting, the keys A, B, A give **three** groups, because `groupby` only joins **adjacent** equal keys, but only **two** distinct branches. `print(list(rows))` showed `[]` because `rows` was a one-pass `starmap` **iterator** that `groupby` had already **consumed**.
recall-check: ["three|\\b3\\b", "consum|exhaust|used up|one.pass|once|already read|empty"]
---
**What you'll be able to do after this lesson**

- Explain memoization, and the difference between `functools.cache` and `lru_cache(maxsize=...)`.
- Trace a small LRU cache request by request: hit or miss, and which key is evicted.
- Read `cache_info()` and use `cache_clear()`.
- Choose a cache key that includes everything the result depends on, such as a catalog revision.
- Decide which results are unsafe to cache: actions, iterators and mutable objects.

**Recall · 2 minutes** In Lesson 080, how many groups does `groupby` produce for the consecutive keys A, B, A without sorting? Why did the final `print(list(rows))` show `[]`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: the same label, again and again

The desk builds display labels such as `Branch A` for the same few branches, hundreds of times a shift. Building a label is pure work: the same branch code always gives the same text, as long as the catalog doesn't change. Why not keep each result and hand it back next time?

Yesterday an iterator stopped producing results after one pass. Could keeping that iterator in a cache make it reusable? Today you'll predict cache hits and evictions, and then decide which results are safe to share between callers.

## 1 · Define the cache key

**Memoization** keeps a function's result so that a later call with the **same arguments** can reuse it without running the body. `functools` gives you two decorators for it:

- `@cache` keeps every result. It has **no entry limit**, so it grows as long as new arguments arrive.
- `@lru_cache(maxsize=2)` keeps a bounded number of entries. When it is full and a new key arrives, it **evicts the least recently used** entry. Reading a cached value counts as a use, so a hit makes that entry the newest.

The arguments form the **key**, so they must be **hashable**. Calling a cached function with a list raises `TypeError: unhashable type: 'list'`. A tuple of strings is a possible replacement, but only if the content and the order of the sequence fully define the calculation.

A **hit** skips the function body entirely. That's the point for pure calculations, and a bug for functions whose job is to **do** something every time, such as printing a receipt or recording a checkout: the second call would silently do nothing.

**Predict.**

```quiz
A function decorated with `@lru_cache(maxsize=2)` is called as `label(["A", "B"])`. What happens?
- The list is converted to a tuple and cached
- The call works but is never cached
* `TypeError`
? A list is unhashable, so it can't be part of the key.
```

```quiz
`record_checkout(code)` writes one line to the desk log and is decorated with `@cache`. It is called twice with `"M7"`. How many log lines appear?
* One: the second call is a hit, so the body doesn't run
- Two, one per call
- None: cached functions never run
```

## 2 · Follow two available slots

Use a table with three columns: the request, hit or miss, and the keys from oldest to newest after the request. The `print` inside the function marks actual computations for this demonstration only. Predict which labels appear twice in the computation log.

```python
from functools import lru_cache
@lru_cache(maxsize=2)
def label(code):
    print("build", code)
    return f"Branch {code}"
for code in ("A", "B", "A", "C", "B"):
    label(code)
info = label.cache_info()
print(info.hits, info.misses, info.currsize)
label.cache_clear()
print(label.cache_info().currsize)
```

| Request | Result | Keys, oldest to newest |
|---|---|---|
| A | miss, `build A` | A |
| B | miss, `build B` | A, B |
| A | **hit** | B, A |
| C | miss, `build C`; B evicted | A, C |
| B | miss, `build B` | C, B |

The second A is a hit, and that reading makes B the least recently used key. So C displaces B, not A, and the last B must be built again. The log shows `build A`, `build B`, `build C`, `build B`, and the report line is `1 4 2`: one hit, four misses, two entries. `cache_clear()` drops the cache's references to its results and resets the statistics, so the last line prints `0`.

**Predict.**

```quiz
In the trace above, which key does C evict?
- A, because it was inserted first
* B, because the hit on A made B the least recently used
- Neither: the cache grows to three entries
```

```quiz
A two-entry LRU cache starts empty and receives X, Y, X, Z. Which key leaves, and how many hits occurred?
- X leaves; one hit
- Y leaves; two hits
* Y leaves; one hit
```

## 3 · Make freshness explicit

Suppose a label depends on a changing catalog as well as on a branch code. If only the code is in the key, an earlier result can **survive a rename**: the cache has a hit, and the hit is wrong. Two repairs:

- Pass a meaningful **revision** as an argument, so the new catalog gives a new key.
- **Invalidate** the cache, with `cache_clear()`, when a change is accepted.

A new revision creates a distinct key, but it doesn't force older entries out right away. A growing sequence of revisions still uses space until eviction or clearing.

Some results are unsafe to share at all. Caching a **generator** keeps the same iterator object, so the first caller can exhaust it and the next caller gets nothing. A cached **mutable list** is shared too: one caller's `append` changes what every later caller sees. For a small reusable collection, cache an immutable value such as a tuple, and create a fresh iterator for each reader.

**Predict.**

```quiz
A cached function returns a generator. The first caller runs `list(...)` on it. What does a second caller with the same argument get from `list(...)`?
* `[]`: the hit returns the same, already exhausted iterator
- The same full list, because the result is cached
- A fresh generator, because generators are never cached
```

```quiz
A branch keeps ID `A` but is renamed in a new catalog revision. Which cache key prevents a stale label?
- `(code,)`, with the cache made larger
* `(code, revision)`
- `(code,)`, with `@cache` instead of `@lru_cache`
? The new revision is a different key.
```

## 4 · Worked example: capacity, freshness and a cached iterator

The first part runs the same A, B, A, C, B requests with capacity 1, 2 and no limit. Then a fictional catalog renames branch A, a cached iterator is read twice, and a list is passed as an argument. Predict every line, then press **Show example output**.

```runbox
# Worked example: capacity, freshness and a cached iterator
from functools import lru_cache

def trace(maxsize):
    @lru_cache(maxsize=maxsize)
    def label(code):
        return f"Branch {code}"
    for code in ("A", "B", "A", "C", "B"):
        label(code)
    info = label.cache_info()
    print(maxsize, "-> hits", info.hits, "misses", info.misses, "size", info.currsize)

for size in (1, 2, None):
    trace(size)

names = {"A": "Annex"}
@lru_cache(maxsize=4)
def stale(code):
    return names[code]
@lru_cache(maxsize=4)
def fresh(code, revision):
    return names[code]

print(stale("A"), fresh("A", 1))
names["A"] = "Atrium"
print(stale("A"), fresh("A", 2), fresh.cache_info().currsize)

@lru_cache
def codes(branch):
    return iter(["A1", "A2"])
print(list(codes("A")), list(codes("A")))
try:
    stale(["A"])
except TypeError as err:
    print("TypeError:", err)
```

```output
1 -> hits 0 misses 5 size 1
2 -> hits 1 misses 4 size 2
None -> hits 2 misses 3 size 3
Annex Annex
Annex Atrium 2
['A1', 'A2'] []
TypeError: unhashable type: 'list'
```

With one slot, every request replaces the previous key, so nothing is ever a hit. With no limit (`maxsize=None` behaves like `@cache`), the repeated A and B are both hits, but the cache keeps all three keys. After the rename, `stale("A")` is a hit that returns the **old** name, while `fresh("A", 2)` is a new key and reads the catalog again; the old revision's entry is still there, so the size is 2. The cached iterator is empty for its second reader. The list argument fails before the body runs.

Now change `maxsize` in `stale` to `0` and predict the second `stale("A")` before you run it.

## 5 · Caching on one card

**Predict.**

```quiz
When is a hit from a cached `label(code)` still wrong?
- When the cache is full
- When `cache_info()` reports more misses than hits
* When the label also depends on something outside the key, such as a catalog revision
```

| Tool or idea | What it does | Watch out for |
|---|---|---|
| `@cache` | keeps every result | no entry limit |
| `@lru_cache(maxsize=n)` | keeps `n` entries, evicts the least recently used | a hit refreshes the entry |
| `cache_info()` | hits, misses, maxsize, currsize | `maxsize` counts entries, not bytes |
| `cache_clear()` | empties the cache and resets the counts | call it on an accepted change |
| the key | every argument, hashed | lists are unhashable; hidden inputs go stale |

The rule for the day: **cache only pure results that are safe to share, and put everything the result depends on into the key, or clear the cache when it changes.**

**Independent practice** Trace A, B, A, C, B on paper with capacity one and again with no limit, and compare the number of builds with the worked example. Add a catalog revision argument and test two revisions for the same branch. Decide whether updating one branch should invalidate every entry. Finally, for a real decision, compare the repeated work saved with the lookup cost and the objects kept alive: an entry limit is a count, not a byte budget. Using the measurement skills from Pack 24, propose a representative benchmark and a memory check.

## 6 · Exit ticket

In two or three sentences: **Give one example of a stale result despite a cache hit. State which input or invalidation event the design missed, then name a test that exposes it.** Save your answer to `submissions/lesson_081_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [`functools.lru_cache`](https://docs.python.org/3.12/library/functools.html#functools.lru_cache) in the standard library documentation. Read how `maxsize` and `typed` work, what `cache_info()` reports, and the advice about functions with side effects or mutable results. Pairs with Sections 1 and 3.

**Coming up:** HW-030, the batch checkpoint generator, is due **{date:homework-HW-030}, 11:59 p.m. CT**. The Pack 27 lab, Meridian delivery runs, and the Pack 27 quiz are on **{date:lab-Week-27}**. Pack 28 starts on {date:class-L082} with [Lesson 082: validate a record before storage](../week_28/class_082.html).

Python 3.12 · functools.lru_cache | https://docs.python.org/3.12/library/functools.html#functools.lru_cache
