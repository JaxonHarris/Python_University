# W4 · Nested data and search exits

**0–4 min · Recall.** Sketch a list of shelves, each containing zero or more book tags. What information disappears when you flatten it? Today you will predict traversal order and distinguish a successful search from normal loop exhaustion.

**4–11 min · Translate from left to right.**

```python
shelves = [["B", "A"], [], ["A", "C"]]
flat = [tag for shelf in shelves for tag in shelf if tag != "B"]
grouped = [[tag.lower() for tag in shelf] for shelf in shelves]
print(flat, grouped)
print(sorted({tag for tag in flat}))
print({tag: len(tag) for tag in flat})
```

Read the two for clauses in the same order you would write nested loops. The flat result is A, A, C. The grouped result retains three shelves, including the empty middle one. The set keeps distinct tags. In the dictionary the second A assigns the same key again. For clarity, prefer an ordinary loop when the transformation also has to record errors.

**11–18 min · Search until found.**

```python
def locate(tags, target):
    for index, tag in enumerate(tags):
        if tag == target:
            break
    else:
        return None
    return index

print(locate(["B", "A"], "B"), locate([], "B"))
print(locate(["C"], "A"))
```

Expect 0 and None, then None. Loop else runs when iteration finishes normally, including a loop with no items. A break skips it. A continue advances to another iteration and can still lead to normal exhaustion. A return leaves the function. In a nested loop break exits just the nearest loop.

**18–23 min · Translate to while.** Start a counter at zero. Test it against the length before indexing. Break on a match and advance after a mismatch. The else suite runs when the loop condition becomes false. A continue before the advance could repeat one mismatch forever. Trace your update on paper first.

**23–28 min · Independent practice.** Rewrite locate with while and keep the same results. Check a match at zero, a duplicate, a missing target and an empty list. Now write a comprehension that returns a list of nonempty shelves, keeping only tags starting with A within each originally nonempty shelf. Explain whether a filtered shelf can be empty.

**28–30 min · Exit.** Why would checking the truth of the returned index misclassify a hit? Give a comparison that distinguishes it from absence.

Read [Nested List Comprehensions](https://docs.python.org/3/tutorial/datastructures.html#nested-list-comprehensions) and [else Clauses on Loops](https://docs.python.org/3/tutorial/controlflow.html#else-clauses-on-loops). [Workshops](README.md)
