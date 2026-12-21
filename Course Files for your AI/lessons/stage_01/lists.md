# Workshop 5 · Keep independent tray counts

[Garden desk workshops](garden.md) · Python 3.12 · 30 minutes

## 0–3 minutes · Recall

What does index −1 select in a nonempty list?

## 3–11 minutes · Read the rule

Lists keep order and can change. Start with `[]` or values such as `["mint", 4]`. Index zero is the first item. `a[start:stop:step]` gives a new list excluding stop. `a[::2]` takes alternate entries and `a[::-1]` reverses traversal. A full slice copies only the outer container.

Use `append` to add one object at the end and `insert(i, x)` to place it before index i. Check `x in a` before `a.index(x)` to find its first position or `a.remove(x)` to remove its first match. Missing values raise ValueError. `del a[i]` removes by position, while `a.pop()` removes and returns the last item. `sorted(a)` produces a new list and `a.sort()` rearranges the existing list and returns None. Sort comparable values.

Read nested indexes from left to right. In `weeks[day][row][cell]` each access selects a smaller component. Repeating one inner list repeats a reference. Construct each row separately for independent edits.

## 11–18 minutes · Predict, check and change

Trace this example on paper, then click **Try this code** to run it.

```python
counts = [3, 1]
counts.insert(1, 4)
counts.append(2)
total = 0
for count in counts:
    total += count
print(len(counts), total, counts[1:4:2])
print(sorted(counts), counts.index(4))
row = [0, 0]
tray = [row, row]
backup = tray[:]
tray[0][1] = 7
print(backup)
```

Compare your trace with this output.

```text
4 10 [4, 2]
[1, 2, 3, 4] 1
[[0, 7], [0, 7]]
```

The insertion shifts one to the right. Sorting a copy leaves four at index one. Both rows and both outer lists still point to the same inner pair. Replace tray with `[[0, 0], [0, 0]]`. Predict which backup cell still changes.

## 18–28 minutes · Independent checks

**G3.1.1** Create an empty list and a mixed list `["bed", 7, 8, 9]`. Read the first and last items and every other item from index one. Copy by slicing and replace the copy’s first item. What remains in the original?

**G3.1.2** Start with [4, 2]. Append 1, insert 3 at zero, locate and remove 4, then sort in place. Loop to count values above one. Report length and whether 4 is absent.

**G3.1.3** Build two independent 2 by 2 trays of zeros as a three-dimensional list. Set the lower-left cell of the second tray to six. Give the indexes and a check for accidental sharing.

## 28–30 minutes · Teach back

Draw the objects behind a shallow copy. Record one change you tested and its effect. [Return to the workshop map](garden.md).
