# W6 · What survives a function call?

**0–4 min · Recall.** How does a sort key differ from the value returned by a sort key? Today you will pass functions as values, trace a lazy calculation and identify the variable a closure reads.

**4–12 min · Build a rule for each branch.**

```python
def at_least(minimum):
    def qualifies(count):
        return count >= minimum
    return qualifies

small = at_least(2)
large = at_least(5)
print(small(3), large(3))
counts = [1, 2, 5]
scaled = map(lambda n: n * 2, filter(small, counts))
print(list(scaled))
print(list(scaled))
```

Returning qualifies hands the caller a function. Calling qualifies would instead ask for a decision immediately. Each call to at_least creates a separate enclosing binding for minimum. The functions remember those bindings after the outer calls finish. The first line prints True and False.

The filter iterator keeps counts for which small returns a truthy result. The map iterator applies the one-expression lambda to each surviving value. The first list consumes the chain, producing 4 and 10. The second list is empty. Contrast this with a list comprehension, which builds the list immediately.

**12–19 min · Catch a late lookup.**

```python
checks = [lambda n: n >= limit for limit in [1, 3, 5]]
print([check(3) for check in checks])
fixed = [lambda n, bound=limit: n >= bound for limit in [1, 3, 5]]
print([check(3) for check in fixed])
```

All three original functions consult the same final binding, 5. The second set captures a different default value at each function definition, yielding True, True, False. The named factory above can express the same intent without exposing a second optional argument.

**19–28 min · Independent practice.** Build a factory that returns a function adding a branch-specific handling fee. Create fees of 1 and 3. Apply each to the same valid counts using map. Filter out negatives before adding. Compare the result against a list comprehension on `[-2, 0, 4]`. Show why changing the order of filter and map can admit an invalid input.

**28–30 min · Exit.** Describe the difference between sharing an enclosing variable and storing a default argument. What would you change if the results must be visited twice?

Read [Lambda Expressions](https://docs.python.org/3/tutorial/controlflow.html#lambda-expressions), [map](https://docs.python.org/3/library/functions.html#map) and [filter](https://docs.python.org/3/library/functions.html#filter). [Workshops](README.md)
