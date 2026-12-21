---
format: deep
prereq: Lesson 144 (writing a decision brief), Lesson 143 (testing a staffing assumption) and your earlier work with sets and dictionaries.
recall-answer: `staffing_note(300, 340)` returns **`Short by 40 staff minutes this week.`**, reporting the shortfall as a positive number. At equality the helper reports 0 minutes remaining, but a director whose policy requires **spare capacity** may still pause, because zero headroom leaves no margin for a busy week. That policy has to be named before equality counts as acceptable.
recall-check: ["short|40", "spare|margin|headroom|buffer|capacity|zero|0|equal|policy|room|left"]
---
**What you'll be able to do after this lesson**

- Write a decision record that links each claim to the observation behind it.
- Label a statement as an observation, a recommendation or an assumption.
- Use dictionary views and set operations to find evidence references that are missing from an index.
- Explain why a reference that exists in the index may still fail to support a claim.
- Narrow an overclaim so that it says no more than the tested cases show.

**Recall · 2 minutes** In Lesson 144, what does `staffing_note(300, 340)` return? When `staffing_note(300, 300)` reports 0 minutes remaining, why might a director still pause?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: where did that claim come from?

Meridian Library is rehearsing a review of its FAQ pilot. A briefing says the proposed router "handles every supported branch correctly." The test it cites includes **Bay** cases only.

In Lesson 129 you saw that placing a source ID beside a sentence does not establish support: checking that a source exists is only the first step in reviewing an answer. The same is true of a briefing: a citation is a pointer, and you still have to follow it and read what it covers. Today you'll trace a claim through a bundle of evidence and rewrite it to fit what was actually tested. Everything here is a fictional rehearsal with synthetic cases; no live system changes.

## 1 · Give a reviewer a path

A **decision record** links a claim to the observation behind it. For each claim, record:

- the claim ID and the mandatory check it depends on,
- the tested configuration (which version) and the observation window,
- the result and the owner of the check,
- a short pointer to the underlying test and its inputs.

A reviewer should be able to reproduce a count from those pointers without reading any private visitor text. Synthetic cases make that possible.

Keep three kinds of statement apart, and label each one:

| Kind | Example |
|---|---|
| Observation | 18 of 20 synthetic kiosk cases reached the expected page under version B. |
| Recommendation | Run more kiosk tests before widening the trial. |
| Assumption | Next month's demand will look like this month's. |

An observation has a denominator, a version and a source. A recommendation is an action someone could take. An assumption is something you expect but have not measured.

**Predict.**

```quiz
"Next month's demand will be about the same as this month's." Which label fits?
- Observation
* Assumption
- Recommendation
```

```quiz
Which detail turns "most kiosk cases worked" into an observation a reviewer can check?
- A stronger adjective, such as "nearly all"
- The name of the person who wrote the briefing
* The count with its denominator and version, such as 18 of 20 under version B
```

## 2 · Check the references

The briefing has two claims, and each claim requires a set of evidence IDs. The index maps the IDs that were actually supplied to a short description. Predict which required references can be located in the index.

```python
needs = {"C1": {"E1", "E2"}, "C2": {"E3"}}
index = {"E1": "Bay test", "E3": "staffing estimate"}
for claim, required in needs.items():
    print(claim, sorted(required - index.keys()))
```

`index.keys()` is a **dictionary view**. A keys view behaves like a set, so `required - index.keys()` gives the required IDs that the index does not hold. `sorted` turns that set into a list in a fixed order, so the output is the same on every run: `C1 ['E2']` and then `C2 []`.

C1 lacks E2. C2's only reference is listed. Notice what that empty list does **not** tell you. Nothing in this lookup establishes whether E3 covers the right week, uses a comparable volume or reflects actual observations rather than an estimate. A complete index makes the next review possible. It is not the review.

**Predict.**

```quiz
What does the loop print for C2?
* `C2 []`
- `C2 ['E3']`
- Nothing: claims with no gaps are skipped
```

```quiz
C2 printed an empty list. What has that check established about E3?
- That E3 supports C2
* Only that E3 is listed in the index
- That E3 covers the right week and volume
? Its contents still need a relevance check.
```

## 3 · Narrow an overclaim

Go back to C1. The only report for it shows **ten correct Bay routes in ten synthetic cases**. "Handles every supported branch correctly" says far more than that.

Write the strongest claim you can defend. For example: "Under version B, the router chose the expected Bay page in 10 of 10 synthetic cases." Include the version if it is known, the branch, the count and the denominator. Then list the extra records you would need to widen it: Hill cases, and cases from a second interface such as the kiosk.

Now suppose someone files a second copy of the same Bay report under a new ID, E4. The index now lists more references, but nothing new was tested. A copy adds a citation, not coverage, so the Hill and kiosk gap stays open.

**Predict.**

```quiz
The only report for C1 covers 10 Bay cases. Which revision fits the evidence?
- "The router handles every supported branch correctly."
- "The router handles every branch, with Bay confirmed."
* "Under version B, 10 of 10 synthetic Bay cases reached the expected page."
```

```quiz
A second copy of the Bay report is filed as E4 and cited for Hill. What changes?
* Nothing about coverage: the copy tests no Hill cases, so the gap stays open
- Hill is now covered, because C1 cites two reports
- Nothing can be said until E4 is opened
```

## 4 · Worked example: found, missing and live views

This version adds a third claim, C3, that cites the Bay copy, and keeps one keys view in a variable called `listed`. Each line reports what was found and what is missing. Then a Hill record arrives. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: found, missing and a live keys view
needs = {"C1": {"E1", "E2"}, "C2": {"E3"}, "C3": {"E1", "E4"}}
index = {"E1": "Bay test, version B", "E3": "staffing estimate",
         "E4": "Bay test, second copy"}
listed = index.keys()
for claim, required in needs.items():
    print(claim, "found", sorted(required & listed),
          "missing", sorted(required - listed))
index["E2"] = "Hill test, version B"
print("C1 after adding E2:", sorted(needs["C1"] - listed))
print(len(listed), "E2" in listed)
```

```output
C1 found ['E1'] missing ['E2']
C2 found ['E3'] missing []
C3 found ['E1', 'E4'] missing []
C1 after adding E2: []
4 True
```

`&` keeps the IDs that are both required and listed, and `-` keeps the ones that are required but absent. C3 shows nothing missing, yet both of its references are the same Bay test. The lookup can't see that; only a reviewer who opens the records can.

The last two lines show that a view is **live**. `listed` was created before E2 was added, but it reflects the dictionary as it is now, so C1's gap closes and the view reports four keys. That is today's reading. A closed gap still means only that E2 is listed: someone must check that the Hill test covers the claimed version.

Now change C2 to require `{"E3", "E5"}`, and predict the C2 line before you run it.

## 5 · Evidence traces on one card

**Predict.**

```quiz
`required - index.keys()` is empty for a claim. What should the reviewer do next?
- Approve the claim
* Open each cited record and check its scope, version and window
- Delete the claim's unused references
```

| Step | Question it answers |
|---|---|
| `required - index.keys()` | Which cited IDs can't be located? |
| `required & index.keys()` | Which cited IDs can be located? |
| Open each record | Does it cover the claimed branch, version and window? |
| Label each statement | Is it an observation, a recommendation or an assumption? |
| Narrow the claim | Does the wording say no more than the tests show? |

The rule for the day: **a listed reference is a pointer, not proof. Every claim should say no more than its observations, with their counts, versions and sources.**

**Independent practice** Write a function `unused(needs, index)` that returns the set of evidence IDs in the index that no claim requires. Test it with an empty claim mapping and with one reference shared by two claims, and check that neither input changes. Then decide: does an unused record point to an irrelevant attachment, or to a claim that someone forgot to write down? Write the question you would ask its owner before removing it from the bundle.

## 6 · Exit ticket

Write three sentences about C1: **one reporting a measured outcome, one stating a limitation and one proposing a check.** Make the source of each number clear. Save your answer to `submissions/lesson_145_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Dictionary view objects](https://docs.python.org/3.12/library/stdtypes.html#dictionary-view-objects) in the Python 3.12 standard types. Find the sentence that explains why a view reflects later changes to its dictionary, and the note on which views are set-like. Pairs with Sections 2 and 4.

**Coming up:** HW-052, evidence references, is due **{date:homework-HW-052}, 11:59 p.m. CT**; its `gaps` function builds on today's set differences. On {date:class-L146}, continue with [Lesson 146: challenge a change of version](class_146.html).

Python 3.12 · Dictionary views | https://docs.python.org/3.12/library/stdtypes.html#dictionary-view-objects
