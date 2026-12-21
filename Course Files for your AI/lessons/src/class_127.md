---
format: deep
prereq: Lesson 126 (abstain and offer the desk), Lesson 123 (set intersection) and Lesson 119 (set operations).
recall-answer: `decide(["open", "renew"])` returns **`DESK`**. `renew` is an **unsupported** tag, and `decide` checks for unknown tags first, so the recognized `open` can't hide work the router doesn't support.
recall-check: ["desk", "unsupport|unknown|not support|not recogni|renew|isn.t in|not in"]
---
**What you'll be able to do after this lesson**

- Explain the difference between retrieving a record and using it as evidence.
- Use labeled tags such as `branch=Bay` so different kinds of information can't collide.
- Compare an any-overlap rule with a full-coverage rule using `intersection` and `<=`.
- Explain why an empty request matches every record, and reject it first.
- Build a sorted candidate list that doesn't depend on catalog order.

**Recall · 2 minutes** In Lesson 126, a visitor selects the tags `open` and `renew`. `open` is a recognized tag. What does `decide` return, and why?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: right topic, wrong branch

A visitor asks when Bay closes. The menu from the last pack already routes that question to the hours topic. The first article the search turns up is titled **Hill hours**. It's about closing times, so the topic is right, but it describes the wrong branch.

What has the router established so far, and what still needs checking? The router knows the visitor wants a closing time. It doesn't yet know which record, if any, states Bay's closing time. Today you'll retrieve believable sources and learn to separate a **partial overlap** from **full coverage** of the request.

## 1 · Retrieval is not answering

**Retrieval** finds records worth inspecting. A later decision checks whether a record actually supports the requested fact. Keep those two steps apart:

- **Retrieval** answers "which records might be relevant?"
- **Eligibility** answers "may this record be shown as evidence for this request?" Pack 43 adds approval and date checks in Lesson 128.

In a retrieval-augmented generation system, a model may compose a response from retrieved material, and its output would still need checking. Our baseline doesn't generate anything: it returns an existing approved fact directly, so you can inspect every decision it makes.

Represent a request as a **branch** and a precise **topic**. A record may be useful for one branch only. Use labeled tags such as `branch=Bay` and `topic=closing`, so two different kinds of information can't accidentally match the same bare word. A bare tag `Bay` could mean the branch, a room or a street name.

**Predict.**

```quiz
A search returns the Hill hours article for a question about Bay. What has retrieval established?
- That the article answers the visitor's question
- That the article is approved for public use
* That the article is worth inspecting, nothing more
- That Bay and Hill share a closing time
```

```quiz
Why write `branch=Bay` instead of the bare word `Bay`?
* The label keeps a branch name from matching some other kind of information that uses the same word
- Sets can only hold strings that contain `=`
- It makes the set smaller
```

## 2 · Compare two selection rules

Predict the number of shared tags for each source. Then decide which source contains every required tag. Assume the request contains both required fields.

```python
wanted = {"branch=Bay", "topic=closing"}
catalog = {
    "S1": {"branch=Hill", "topic=closing"},
    "S2": {"branch=Bay", "topic=location"},
    "S3": {"branch=Bay", "topic=closing", "public"},
}
for source, tags in catalog.items():
    overlap = wanted.intersection(tags)
    print(source, len(overlap), wanted <= tags)
```

`wanted.intersection(tags)` keeps the tags that appear in both sets, so its length counts the overlap. `wanted <= tags` asks a stricter question: is **every** wanted tag in this record?

S1 shares the topic, and S2 shares the branch. S3 shares both, so it prints `S3 2 True`. Every record passes a rule that only requires **some** overlap, which is why that rule is dangerous: it would accept the Hill article for a Bay question. Only S3 covers the full request. That makes S3 a **candidate**. It still needs the approval and date checks from Lesson 128 before it can support a public answer. The extra `public` tag on S3 doesn't matter to the subset test, because `<=` only checks that the wanted tags are present.

**Predict.**

```quiz
Which rule would accept S1, the Hill closing record, for a Bay request?
- `wanted <= tags`
* `len(wanted.intersection(tags)) > 0`
- Neither rule
```

```quiz
What does the loop print for S2?
- `S2 2 True`
* `S2 1 False`
- `S2 1 True`
- `S2 0 False`
```

## 3 · Diagnose a missing requirement

In a scratch copy, remove `"branch=Bay"` from `wanted` and trace the flags again. Now `wanted` is just `{"topic=closing"}`. S1 and S3 both print `True`, and S2 still prints `False` because it is about location. The Hill record has become a "full match" only because the request stopped asking about the branch.

Next, set `wanted = set()`. The **empty set is a subset of every set**, so `wanted <= tags` is `True` for every record, even S2. An empty request matches everything. A valid query must specify its required fields **before** running the subset test.

What should happen when the visitor supplies only a topic? Don't guess the branch. Ask a clarifying question, such as "Which branch would you like hours for?", and keep the desk option available as in Lesson 126.

**Predict.**

```quiz
With `wanted = set()`, how many of the three sources print `True`?
* All three
- None of them
- Only S3
```

```quiz
A visitor asks "when do you close?" without naming a branch. What is the best next step?
- Return the first closing record in the catalog
* Ask which branch they mean, and keep the desk option visible
- Return every branch's closing time
```

## 4 · Worked example: a candidate list

This function rejects blank input, builds the labeled request and returns the sorted IDs of every record that covers it. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: a candidate list that ignores catalog order
def candidates(branch, topic, catalog):
    if not branch.strip() or not topic.strip():
        raise ValueError("branch and topic are both required")
    wanted = {"branch=" + branch, "topic=" + topic}
    return sorted(key for key, tags in catalog.items() if wanted <= tags)

catalog = {
    "S4": {"branch=Bay", "topic=closing"},
    "S1": {"branch=Hill", "topic=closing"},
    "S3": {"branch=Bay", "topic=closing", "public"},
}
flipped = dict(reversed(list(catalog.items())))
print(candidates("Bay", "closing", catalog))
print(candidates("Bay", "closing", flipped))
print(candidates("Lake", "closing", catalog))
print(set() <= {"branch=Hill"})
try:
    candidates(" ", "closing", catalog)
except ValueError as error:
    print("rejected:", error)
```

```output
['S3', 'S4']
['S3', 'S4']
[]
True
rejected: branch and topic are both required
```

Both catalog orders give the same list, because `sorted` puts the IDs in a fixed order. A rule that took **the first match** would return `S4` for one order and `S3` for the other, so a harmless catalog reorder could change a public answer. The unknown branch `Lake` gives an empty list, which is a signal to offer the desk, not an error. The `True` line is the empty-set trap from Section 3, and the blank branch is rejected before any set is built.

Now add an `S5` record tagged `branch=Bay` and `topic=location`, and predict whether the first line changes.

## 5 · Candidates on one card

**Predict.**

```quiz
Two records cover a Bay closing request. What should the candidate step return?
- Whichever record appears first in the catalog
- Only the record with the most tags
* Both IDs, in sorted order, for the later checks
```

| Code | What it tells you |
|---|---|
| `wanted.intersection(tags)` | the tags a record shares with the request |
| `len(wanted.intersection(tags))` | how much overlap there is, not whether it's enough |
| `wanted <= tags` | `True` only when every wanted tag is present |
| `set() <= tags` | always `True`: reject an empty request first |
| `sorted(...)` | a candidate list that ignores catalog order |

The rule for the day: **a candidate must cover every required tag, and covering the tags only earns a closer look. Approval and dates still decide whether it can be used as evidence.**

**Independent practice** Write `candidates(branch, topic, catalog)` on your own. Return a sorted list of IDs covering both labeled tags, and raise `ValueError` for a blank branch or topic. Try an unknown branch and a catalog with a second matching source. Reverse the catalog and confirm the result doesn't change. Explain in one comment why choosing the first match might produce different answers after a catalog reorder.

## 6 · Exit ticket

In two or three sentences: **Give a concrete partial match from today's catalog. Explain the difference between retrieving that record and using it as evidence for a public answer.** Save your answer to `submissions/lesson_127_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [set intersection](https://docs.python.org/3.12/library/stdtypes.html#frozenset.intersection) in the built-in types. Read how `intersection` and `issubset`, written `<=`, compare two sets. Pairs with Sections 2 and 3.

**Coming up:** HW-046, effective source dates, is due **{date:homework-HW-046}, 11:59 p.m. CT**; it builds on next class. On {date:class-L128}, continue with [Lesson 128: check scope and effective dates](class_128.html).

Python 3.12 · Set intersection | https://docs.python.org/3.12/library/stdtypes.html#frozenset.intersection
