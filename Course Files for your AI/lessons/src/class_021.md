---
format: deep
prereq: Lesson 020 (binary search with inclusive bounds), Lesson 019 (linear search and the probe count) and Lesson 007 (`while` loops).
recall-answer: `mid` has already been checked and ruled out, so `mid + 1` removes it and the range **shrinks** on every pass. With `low = mid`, once only two candidates remain `mid` equals `low`, so the bounds never change and the loop never ends.
recall-check: ["never|forever|infinite|stuck|shrink|smaller|already|ruled out|same|again|repeat"]
---
**What you'll be able to do after this lesson**

- Count probes the same way for both searches, and never count a position the search didn't reach.
- Find a search's **worst case** on purpose, instead of trusting one lucky run.
- Model binary search's worst miss by **repeated halving**, and check the model against real counts.
- Read **O(1)**, **O(log n)** and **O(n)** as statements about growth, and say what they leave out.
- Advise a branch which search to use, counting the cost of preparing the data.

**Recall · 2 minutes** In Lesson 020, why must a too-small probe set `low = mid + 1` rather than `low = mid`?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: compare the work

Recall the two searches. On a catalog of seven increasing IDs, where would you put a target so a linear search finds it on its first probe? Where would you put it to give binary search the same advantage?

Each search has a lucky spot: the front of the list for linear search, the middle for binary search. Neither lucky run says much about how the search behaves in general. By the end of this lesson you'll measure probes on inputs chosen on purpose, tell a **worst case** apart from one run, and explain growth to someone deciding how to organize a catalog.

## 1 · Decide what you measure

Let **n** be the number of IDs. One **probe** reads one list position that the search chose. Count that read once, even if the program compares the value twice, first for equality and then for order. Never count a position the search didn't reach. An empty list costs zero probes in either search.

For an absent target, a linear scan has to check all n entries. Binary search on a sorted list discards about half of the remaining candidates after every failed probe. Follow the remaining sizes along the rightmost path for 15 entries, seeking an ID above the largest: 15, 7, 3, 1, 0. That's **four** probes; the zero at the end means there is no next probe.

**Predict.**

```quiz
A linear search looks for an ID that isn't in a list of 50 IDs. How many probes does it make?
- 49
- 6
* 50, one for every position
```

```quiz
Binary search seeks an ID above the largest of 31 sorted IDs. The remaining sizes go 31, 15, 7, 3, 1, 0. How many probes?
* 5
- 6
- 31
```

## 2 · Model a difficult miss

```python
for n in [7, 15, 31]:
    remaining = n
    probes = 0
    while remaining > 0:
        remaining = remaining // 2
        probes += 1
    print(n, probes)
```

Read this as a **model**, not a search. `remaining` is the size of the larger half that's left after each failed probe, for a miss above the largest ID with the lower-middle rule. The program prints each size with its probe count: 7 with 3, 15 with 4 and 31 with 5. The first column is also the probe count for a **linear** miss. The model never looks at an ID; it only counts halvings.

Each of these sizes is one less than a power of two, so every halving lands exactly. Try 8 on paper: the candidates go 8, 4, 2, 1, 0, so a fourth probe becomes necessary as soon as the catalog grows past seven. Don't assume one example covers every target; Section 4 checks the model against real searches.

**Predict.**

```quiz
If the list of sizes also held 63, what extra line would the model print?
- `63 5`
* `63 6`
- `63 32`
```

```quiz
What would the model print for a size of `1`?
- `1 0`
- Nothing; the loop doesn't run
* `1 1`
```

## 3 · Name the growth

**Big O** is a short way to say how the work grows as the input grows, in the worst case. O(n) means "grows in step with n": twice the input, about twice the work. O(log n) means "grows very slowly": doubling the input adds only one more step. We'll use the simplest label that fits each worst case.

- Linear search takes **O(n)** probes: double the number of entries, and its worst-case work doubles.
- Binary search takes **O(log n)** probes, where log base two counts repeated halvings. Doubling a non-empty catalog adds just **one** probe to its worst case: 1,000 sorted IDs need at most 10, and 2,000 need at most 11.
- **O(1)** means a constant amount of work that doesn't grow with n. Reading `ids[mid]` is O(1), however large the catalog is.

A single fast result can't establish the worst case. Binary search might hit on its first probe in a catalog of a million IDs. That's its **best** case, and it says nothing about the target you'll look up next. Probe counts also leave things out: the time to build, sort or check the list, and the cost of each Python operation. No time in seconds follows directly from a Big O label.

**Predict.**

```quiz
A sorted catalog grows from 1,000 to 2,000 IDs. What happens to binary search's worst-case probe count?
* It goes up by one, from 10 to 11
- It doubles, from 10 to 20
- It stays at 10
```

```quiz
Binary search finds an ID on its first probe in a catalog of a million IDs. What does that show?
- That binary search is O(1)
* Only a best case
- That a linear search would have needed a million probes
? Its worst case there is still 20 probes.
```

## 4 · Worked example: measure the worst miss

Here are both searches from this pack, run on catalogs of increasing size. Each catalog holds the IDs 1 to n, and the target is n + 1: a miss above the largest ID, the worst case for both searches. Predict every line, then press **Show example output**.

```runbox
# Worked example: measure the worst miss for both searches
def first_scan(ids, target):
    probes = 0
    for i in range(len(ids)):
        probes += 1
        if ids[i] == target:
            return i, probes
    return -1, probes

def locate(ids, target):
    low = 0
    high = len(ids) - 1
    probes = 0
    while low <= high:
        mid = (low + high) // 2
        value = ids[mid]
        probes += 1
        if value == target:
            return mid, probes
        if value < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, probes

print("n linear binary")
for n in [0, 1, 2, 7, 8, 15, 16, 1000, 2000]:
    ids = []
    for i in range(n):
        ids.append(i + 1)
    where, linear = first_scan(ids, n + 1)
    where, binary = locate(ids, n + 1)
    print(n, linear, binary)
```

```output
n linear binary
0 0 0
1 1 1
2 2 2
7 7 3
8 8 4
15 15 4
16 16 5
1000 1000 10
2000 2000 11
```

Read the columns. The linear count always equals n. The binary count matches the model from Section 2, and it grows by one each time n doubles: 7 to 8 adds a probe, 15 to 16 adds another, and 1,000 to 2,000 adds one more. An empty catalog costs nothing in either search.

Now save the code, change both targets from `n + 1` to `1`, the smallest ID, and predict the two columns before you run it. Which search is the lucky one now?

## 5 · Advise the branch

Compare two situations. A volunteer needs **one** lookup in a short, unsorted donation list. A clerk makes **hundreds** of lookups against a catalog that arrives sorted and is checked once. Which search fits each? Count the cost of preparing the data, and ask whether the original positions matter.

For the volunteer, linear search wins. Sorting has to look at every entry at least once, so it can't beat a single scan, and it moves the entries, so their original positions would be lost. For the clerk, the check is paid once, and every lookup after that is O(log n): binary search wins by a wide margin.

**Predict.**

```quiz
A volunteer needs one lookup in a short, unsorted donation list, and the position in that list matters. Which search fits?
- Binary search, after sorting the list
- Binary search on the unsorted list
* Linear search
? Sorting first can't beat one scan, and it moves the entries.
```

```quiz
A clerk makes hundreds of lookups against a catalog that arrives sorted and is checked once. Which search fits?
* Binary search: each lookup is O(log n) after the one-time check
- Linear search, because it works on any order
- Either one; their counts are the same
```

| Term | Read it as | In this pack |
|---|---|---|
| O(1) | the work doesn't grow with n | reading `ids[mid]` |
| O(log n) | about one more step each time n doubles | binary search, worst case |
| O(n) | the work grows in step with n | linear search, worst case |
| best case | the luckiest input | the first probe hits |
| worst case | the input that forces the most work | a miss above the largest ID |

The rule for the day: **judge a search by a worst case you chose on purpose, and remember what the count leaves out.**

**Independent practice** Draw a table with columns for target, linear probes and binary probes, using the Lesson 020 catalog `4, 8, 12, 16, 20, 24, 28`. Fill it in for the first, middle and last IDs, then for 32, a missing ID beyond the end. Compare your trace with the step-through view on the [interactive search desk](search.html). Which row makes linear search look better than binary search, and does that row change which one you'd recommend for many lookups?

## 6 · Exit ticket

In two sentences: **Explain why a search can use fewer probes overall yet lose to a linear scan on a particular request. State one cost your probe table does not measure.** Save your answer to `submissions/lesson_021_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): **Performance Notes** in the `bisect` documentation at [docs.python.org/3/library/bisect.html](https://docs.python.org/3/library/bisect.html#performance-notes). Notice which step is O(log n) and which is O(n) when a value is inserted into a sorted list. Pairs with Sections 3 and 5.

**Coming up:** HW-010 is due **{date:homework-HW-010}, 11:59 p.m. CT**. The Pack 7 lab, a catalog lookup study like Section 4, and the Pack 7 quiz are on **{date:lab-Week-7}**. Pack 8 starts on {date:class-L022} with [Lesson 022: sorting without losing the log](../week_08/class_022.html).

Python Standard Library · bisect Performance Notes | https://docs.python.org/3/library/bisect.html#performance-notes
