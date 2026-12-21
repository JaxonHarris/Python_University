---
format: deep
prereq: Lesson 145 (tracing a claim to its evidence), Lesson 141 (mandatory checks on the proposed version) and Lesson 144 (writing a decision brief).
recall-answer: The empty list for C2 establishes **only that E3 is listed** in the index. It does **not** show that E3 supports the claim: nobody has yet checked whether it covers the right week, uses a comparable volume or reflects actual observations rather than an estimate.
recall-check: ["exist|listed|located|found|present|index|there", "not|n't|only|relevan|support|cover|week|volume|estimate|check"]
---
**What you'll be able to do after this lesson**

- Tell a proposal on hold apart from an active trial that needs containment.
- Keep only the evidence that matches the current version when you reconcile mandatory checks.
- Use set operations to list gaps and failures separately.
- Name the evidence needed before anyone recommends restoring the previous reader.
- Check that a fallback such as a static menu still lets visitors reach the desk.

**Recall · 2 minutes** In Lesson 145, the reference check printed `C2 []`. What does that empty list establish about E3, and what does it not establish?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a change on review day

On the morning of the review, the proposed configuration moves from version **B** to version **C**. The desk challenge test, which checks that a visitor can appeal an automatic route to staff, still says **pass**, but that pass was observed on B.

Recall the policy from Lesson 141: a mandatory check counts only when it was observed on the version being proposed. A result from another version is history, not current evidence. Today you'll decide which evidence is usable, and distinguish a proposal on hold from an active incident. These decisions are rehearsed on paper with fictional records.

## 1 · Ask whether anyone is exposed

The same missing or failed check calls for different actions depending on whether visitors are already using the candidate.

- **Before a trial starts**, nobody is exposed. A missing mandatory test can be addressed by holding the proposal and keeping the existing menu. There is no candidate traffic to roll back.
- **During a trial**, a confirmed wrong-branch reply can require immediate **containment**: identify the affected path, pause expansion and bring in the responsible lead.

Restoring the earlier code is one possible response, not an automatic one. The candidate has been writing its own records, such as receipts. First check that the **previous reader** can interpret records created by the candidate. A reader that misreads them could repeat completed work or show a visitor the wrong page. If compatibility is unverified, propose an independent static menu and staffed review while the owner investigates. A human lead decides; your role is to recommend.

**Predict.**

```quiz
An unstarted proposal is missing one mandatory check, and no failure is known. Which response fits?
- Roll back the candidate immediately
* Hold the proposal, keep the existing menu and request the missing evidence
- Start the trial and run the check during it
```

```quiz
Why check the previous reader against the candidate's records before recommending restoration?
- Older code always runs faster than newer code
- The candidate's records are deleted when the old reader starts
* The old reader may misinterpret records the candidate wrote, and repeat or corrupt completed work
```

## 2 · Reconcile versions

In this example, every mandatory check must have an observation on C. Predict which gaps remain and whether any current check failed.

```python
mandatory = {"scope", "appeal", "fallback"}
evidence = {"scope": ("C", "pass"), "appeal": ("B", "pass"),
            "fallback": ("C", "fail")}
current = {k: v for k, (rev, v) in evidence.items() if rev == "C"}
gaps = mandatory - current.keys()
failed = {k for k in mandatory & current.keys() if current[k] == "fail"}
print(sorted(gaps), sorted(failed))
```

The comprehension unpacks each `(version, result)` tuple and keeps only C observations, so the B pass for `appeal` is dropped. `mandatory - current.keys()` is the set of checks with no current observation, and `mandatory & current.keys()` is the set that has one. The line prints `['appeal'] ['fallback']`.

The appeal check needs a new observation on C. The current fallback check **failed**, and that failure blocks reliance on the old reader. Record both findings. Repeating the appeal check alone would leave a known recovery problem in place.

**Predict.**

```quiz
Why is `appeal` reported as a gap even though its record says "pass"?
* The pass was observed on B, and only C observations count for C
- A pass is never enough for a mandatory check
- `appeal` is missing from `mandatory`
```

```quiz
A teammate reruns only the appeal check on C, and it passes. What remains?
- Nothing: every gap is closed
* The fallback failure: the old reader still can't be relied on
- The appeal gap, because one rerun isn't enough
```

## 3 · Challenge the runbook

The service lead proposes a **static menu** that does not depend on the failed reader. It sounds safe, but it is a new path, so it needs its own evidence. Before relying on it, check at least two things:

- that it opens without the reader, so the failed component isn't hiding behind it,
- that visitors can still reach a **desk option** from it, so nobody is left without a way to ask staff.

Then name the signal that would show visitors are receiving useful service again. For example: in a synthetic rehearsal, every case either reaches the expected page or reaches the desk option, with none ending at an error or a wrong branch.

**Predict.**

```quiz
The static menu opens, but its desk link points at the failed reader. What should the rehearsal conclude?
- The static menu is ready, because it opens
- Restore the old reader instead, without checking it
* It is not yet independent
? Visitors could not reach the desk, so it needs a fix and a recheck.
```

```quiz
Which signal best shows visitors are receiving useful service again?
* Synthetic cases reach the expected page or the desk option, with none sent to a wrong branch
- The candidate's error log has stopped growing
- The service lead has approved the static menu
```

## 4 · Worked example: the same evidence, two versions

Here the reconciliation becomes a function of the version. The evidence also holds an unrelated `font` check, which is not mandatory. Predict all three lines, then press **Show example output**.

```runbox
# Worked example: reconciling the same evidence for two versions
mandatory = {"scope", "appeal", "fallback"}
evidence = {"scope": ("C", "pass"), "appeal": ("B", "pass"),
            "fallback": ("C", "fail"), "font": ("C", "pass")}

def status(version):
    current = {k: v for k, (rev, v) in evidence.items()
               if rev == version and k in mandatory}
    gaps = sorted(mandatory - current.keys())
    failed = sorted(k for k, v in current.items() if v == "fail")
    return gaps, failed

for version in ["B", "C"]:
    gaps, failed = status(version)
    print(version, "gaps", gaps, "failed", failed)
evidence["appeal"] = ("C", "pass")
print("C after appeal rerun:", status("C"))
```

```output
B gaps ['fallback', 'scope'] failed []
C gaps ['appeal'] failed ['fallback']
C after appeal rerun: ([], ['fallback'])
```

For B, only the appeal record counts, so two checks are gaps and nothing has failed. That doesn't make B "better": it was simply tested less. For C, the result matches Section 2. The `font` check never appears, because the filter keeps only mandatory checks. After the appeal rerun, every gap is closed, yet the fallback failure is still there. A clean gap list and a clean failure list are two separate conditions.

Now set the fallback record to `("B", "pass")`, and predict the C line before you run it. What would you tell the lead about restoring the old reader?

## 5 · Version checks on one card

**Predict.**

```quiz
An active trial has a confirmed scope failure, and the only fallback pass was observed on B. What should you recommend?
- Restore the old reader, because its fallback test passed
* Contain exposure and escalate: restoration is unverified, so the lead must choose a checked alternative
- Hold the proposal and keep collecting evidence
```

| Situation | Exposure | Recommendation for the human lead |
|---|---|---|
| Proposal, check missing | none | hold and request evidence |
| Proposal, check failed | none | stop the proposal |
| Active trial, fallback passed on current version | visitors | recommend restoring the previous reader |
| Active trial, fallback failed, stale or missing | visitors | contain and escalate; propose a checked alternative |

The rule for the day: **evidence counts only for the version it observed. Ask who is exposed before choosing between holding and containing, and never recommend restoration without a current fallback pass.**

**Independent practice** Make four rows crossing proposed or active status with verified or unverified fallback, and assume a confirmed scope failure in every row. Write a function that recommends a next step for each row. Check that an action affecting active traffic is never proposed for an unstarted trial, and that every result is a recommendation for a human decision, not an action the code takes.

## 6 · Exit ticket

In two or three sentences: **Explain why the same failed test leads to different immediate actions before and during a trial. State the evidence you need before recommending restoration.** Save your answer to `submissions/lesson_146_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Set types: set and frozenset](https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset) in the Python 3.12 standard types. Find the operator forms of difference and intersection, and the note on when the method forms accept any iterable. Pairs with Sections 2 and 4.

**Coming up:** HW-052, evidence references, is due **{date:homework-HW-052}, 11:59 p.m. CT**. On {date:class-L147}, finish the pack and the weekday sequence with [Lesson 147: defend a reversible decision](class_147.html).

Python 3.12 · Set operations | https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset
