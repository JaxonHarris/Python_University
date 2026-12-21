---
format: deep
prereq: Lesson 115 (injecting a controlled failure), Lesson 103 (counting the right requests) and Lesson 112 (detecting a change in outcomes).
recall-answer: `sign` returned **`unknown`** with a call count of **1**: the timeout gave no evidence about free space, and there was no hidden retry. When the `with` block ended, `patch.object` **restored** the original reader, so a later call reported `space` again.
recall-check: ["unknown", "restor|original|space|back|undo|removed"]
---
**What you'll be able to do after this lesson**

- Explain why a candidate and a control must be compared on the same requests.
- Check that the expected, control and candidate mappings cover exactly the same IDs.
- Use independent expected results to catch a defect both readers share.
- Apply a per-request latency limit, and show why a total can hide a regression.
- Use dictionary key views as sets to find missing, unexpected and mismatched IDs.

**Recall · 2 minutes** In Lesson 115, what did `sign` return during the injected timeout, and what was the reader's call count? What happened to the patched method when the `with` block ended?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: compare the same work

A new reader answers successful lookups faster but produces twice as many timeouts. Recall from Lesson 103 why excluding failures changes the denominator: if you average only the successful lookups, every timeout disappears from the measure, and the candidate looks faster than visitors actually found it. A timeout is a failed request, and it stays in the comparison.

Today you will compare matched requests, request by request, and decide whether a candidate deserves a wider trial.

## 1 · Limit exposure

A **canary release** offers a change to a small group before widening exposure. The existing version is the **control**. A **candidate** is the proposed replacement. Here we rehearse the decision offline by replaying identical synthetic requests against both versions. No visitors or live readers participate.

Before comparing rates, check the request IDs and the independent expected results. The decision then follows a fixed priority:

- If evidence is missing, such as an ID one side never answered, **hold** for investigation.
- If the candidate disagrees with a known answer, **stop**.
- With complete, correct replies, inspect latency against a stated limit.

Choose the criteria **before** examining results, so the data cannot talk you into a convenient rule.

For the ID check, `mapping.keys()` returns a **key view**. Key views behave like sets: `==` ignores order, and `-` and `&` produce ordinary sets. Values views are different: they don't compare as sets, so `a.values() == b.values()` is `False` even for two equal dictionaries.

**Predict.**

```quiz
What does `{"B": 1, "A": 2}.keys() == {"A": 0, "B": 0}.keys()` return?
- `False`, because the keys are in a different order
- `False`, because the values differ
* `True`: key views compare like sets, so order and values don't matter
```

```quiz
The candidate timed out on 4 of 20 matched requests, and its 16 successful replies were fast. What should the comparison do with the 4 timeouts?
* Count them as failed requests: dropping them shrinks the denominator and flatters the candidate
- Drop them, because a timeout has no useful duration
- Record them as 0 ms, so the average still covers 20 requests
```

## 2 · Find a shared defect

Each mapping gives a branch label per synthetic snapshot. Predict what comparing the readers directly would miss.

```python
expected = {"A": "full", "B": "space", "C": "space"}
control = {"B": "full", "A": "full", "C": "space"}
candidate = {"A": "full", "B": "full", "C": "space"}
print(control.keys() == candidate.keys() == expected.keys())
print(control == candidate)
print(sorted(k for k in expected if candidate[k] != expected[k]))
```

All ID sets match: the chained comparison means `control.keys() == candidate.keys()` **and** `candidate.keys() == expected.keys()`, and the different insertion order of `control` doesn't matter. Dictionary equality ignores order too, so the readers agree on every label, including the wrong result at B. Only the separately calculated answer reveals the shared defect, and the last line prints `['B']`.

A candidate that agrees with a flawed control can still harm visitors. Agreement with the old version shows that nothing changed; it does not show that anything is right.

**Predict.**

```quiz
What does `print(control == candidate)` show, and what does it miss?
- `False`, because `control` lists its keys in a different order
* `True`; it misses that both readers are wrong about B
- `True`, which shows the candidate is correct
```

```quiz
If `candidate` were missing the key `"C"`, what would the first `print` show?
- `True`, because the two shared keys still match
- A `KeyError` for `"C"`
* `False`: the ID sets differ, so the evidence is incomplete and the decision is hold
```

## 3 · Define a latency guard

Imagine every label has now been corrected. For paired durations of 80 and 100 milliseconds on the control, compare 90 and 90 on the candidate. The total is unchanged: 180 on each side. Meridian's rule says each request must stay within five milliseconds of its **own** previous duration on the slow side.

The first request went from 80 to 90, an increase of 10, so it violates the rule. The second went from 100 to 90, which is faster and fine. Checking only the total would miss that regression, because one request's slowdown is hidden by another's speed-up, and the visitor on the slow request still waited longer.

**Predict.**

```quiz
With a five-millisecond limit, which pair violates the rule?
* The first: 80 ms became 90 ms, an increase of 10
- The second: it changed by 10 ms too
- Neither, because both totals are 180 ms
```

```quiz
A paired candidate takes 106 ms where the control took 100 ms. With a five-millisecond limit, should the trial widen?
- Yes: 6 percent is a small slowdown
* No: the increase is 6 ms, which exceeds the limit
- Yes, if the candidate is faster on average
```

## 4 · Worked example: an evidence check with key views

`evidence` returns three sorted lists: missing IDs, unexpected IDs and mismatched IDs. It computes mismatches only over the shared keys, so a missing ID can't raise a `KeyError`. The last two lines apply the latency rule from Section 3. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: missing, unexpected and mismatched IDs, then latency
def evidence(expected, observed):
    missing = expected.keys() - observed.keys()
    unexpected = observed.keys() - expected.keys()
    shared = expected.keys() & observed.keys()
    wrong = {k for k in shared if observed[k] != expected[k]}
    return sorted(missing), sorted(unexpected), sorted(wrong)

expected = {"A": "full", "B": "space", "C": "space"}
print(evidence(expected, {"C": "space", "B": "space", "A": "full"}))
print(evidence(expected, {"A": "full", "B": "full", "D": "space"}))
print(evidence({}, {}))

before = {"A": 80, "B": 100}
after = {"A": 90, "B": 90}
print(sum(before.values()), sum(after.values()))
print(sorted(k for k in before if after[k] - before[k] > 5))
```

```output
([], [], [])
(['C'], ['D'], ['B'])
([], [], [])
180 180
['A']
```

Reordered IDs pass, because key views compare as sets. The second observation has one problem of each kind: C was never answered, D was never requested and B has the wrong label. The third line is the trap: two empty mappings produce three empty lists, which **looks** like a clean result but compares nothing. That is why a separate minimum sample rule must decide whether there is enough evidence at all. The last two lines show equal totals hiding the slowdown on A.

Now change `after["B"]` to `106`, and predict both latency lines before you run it.

## 5 · Matched comparisons on one card

**Predict.**

```quiz
`evidence({}, {})` returns three empty lists. What should the release decision be?
- Widen: no problems were found
- Stop: an empty result means the candidate failed
* Hold: nothing was compared, so a minimum sample rule must fail
```

| Check | Code or rule | Why |
|---|---|---|
| same requests | `control.keys() == candidate.keys() == expected.keys()` | a rate over different requests is not a matched comparison |
| correctness | compare each reply with an independent expected label | both readers can share a defect |
| failures | keep timeouts as failed requests | dropping them changes the denominator |
| latency | each request within five milliseconds of its own control time | a total can hide one slow request |
| sample | a minimum number of compared IDs | an empty comparison proves nothing |

The rule for the day: **choose the criteria first, match the IDs, check against independent answers, then judge each pair. Missing evidence means hold, and a wrong answer means stop.**

**Independent practice** Extend `evidence` into a function that also takes a minimum sample size and returns `"hold"` when there are missing IDs or too few shared IDs, `"stop"` for any mismatch and `"ok"` otherwise. Try reordered IDs, absent observations and two empty mappings. Then add a separate latency check over `(label, milliseconds)` pairs that returns the IDs slower than the control by more than five milliseconds.

## 6 · Exit ticket

In two or three sentences: **Give one reason to stop a trial and one reason to collect more evidence. Explain why passing a small replay cannot establish future reliability.** Save your answer to `submissions/lesson_116_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Dictionary view objects](https://docs.python.org/3.12/library/stdtypes.html#dictionary-view-objects) in the built-in types reference. Find the sentence saying keys views are set-like, and the example that uses `&` and `^` on them. Pairs with Sections 1 and 4.

**Coming up:** HW-042, the timeout rehearsal, is due **{date:homework-HW-042}, 11:59 p.m. CT**. On {date:class-L117}, finish the pack with [Lesson 117: rehearse a reader rollback](class_117.html).

Python 3.12 · Dictionary views | https://docs.python.org/3.12/library/stdtypes.html#dictionary-view-objects
