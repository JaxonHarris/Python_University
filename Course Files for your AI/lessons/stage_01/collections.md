# Workshop 6 · Choose a collection for the job

[Garden desk workshops](garden.md) · Python 3.12 · 30 minutes

## 0–3 minutes · Recall

Which list operation checks whether a value is present?

## 3–11 minutes · Read the rule

A tuple keeps positions but does not let you replace, add or remove items. Use `()` for an empty tuple and `("east",)` for one item. The comma matters. `("east")` is just a string. Index and slice as for lists. A tuple can contain a mutable list, and changing that list does not replace its slot. Use a tuple for a fixed coordinate and a list for a changing queue.

A set keeps distinct hashable values such as strings. Use `set()` for an empty set. `{}` creates a dictionary. Sets have no positional index or promised traversal order. Use `add`, `in` and `not in`. `remove` raises KeyError if absent, while `discard` tolerates absence.

A dictionary maps unique hashable keys to values. Assigning a new key adds an entry and assigning an existing key replaces its value. Membership tests keys. `del counts[key]` removes a pair. Loop over `counts.keys()` or the dictionary itself for keys, `counts.values()` for values or `counts.items()` for pairs in insertion order.

## 11–18 minutes · Predict, check and change

Trace this example on paper, then click **Try this code** to run it.

```python
plot = ("north", (4, 7))
print(plot[-1][0], plot[:1])
tools = {"hoe", "rake", "hoe"}
tools.add("fork")
tools.discard("rake")
print(sorted(tools))
counts = {}
for tool in ["hoe", "hoe", "fork"]:
    if tool not in counts:
        counts[tool] = 0
    counts[tool] += 1
for tool, number in counts.items():
    print(tool, number)
```

Compare your trace with this output.

```text
4 ('north',)
['fork', 'hoe']
hoe 2
fork 1
```

The coordinate is inside the last slot. A one-element slice is still a tuple. Sorting tool names makes the display repeatable. The set loses duplicates while the dictionary accumulates them. Add another fork to the list and predict which outputs change.

## 18–28 minutes · Independent checks

**G3.2.1** Write empty and single-item tuples. For `p = (("E", 2), [3])` predict `p[0][-1]` and `p[:1]`. Contrast appending to the list with assigning a new second slot.

**G3.3.1** Start from an empty set, add mint twice and sage once, remove sage and check for mint and absent thyme. Why avoid asking for the first herb?

**G3.4.1** Start with an empty mapping, add A at two and B at four, update A to three and remove B. Predict the keys, values and pairs seen by loops. How would you test for B safely?

## 28–30 minutes · Teach back

Defend a collection choice for a membership check. Record one change you tested and its effect. [Return to the workshop map](garden.md).
