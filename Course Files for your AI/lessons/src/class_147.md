---
format: deep
prereq: Lesson 146 (challenging a change of version), Lesson 145 (tracing a claim to its evidence) and Lesson 144 (writing a decision brief).
recall-answer: On C, **appeal** was a gap: its only pass was observed on B. **Fallback** had a current observation, and it failed. Rerunning the appeal check alone would close the gap but leave the known recovery problem, so the old reader still couldn't be relied on.
recall-check: ["appeal", "fallback"]
---
**What you'll be able to do after this lesson**

- Put the decision first in a briefing, and keep reproducible details in an evidence appendix.
- Use `enumerate` to number checklist items and report the ones left blank.
- Explain why a complete checklist doesn't prove a recommendation is defensible.
- Separate historical facts about one version from claims about a new one that still need evidence.
- Keep a decision log that preserves earlier decisions and the reason for each revision.

**Recall · 2 minutes** In Lesson 146, which mandatory check was a gap on C, and which one failed? Why wasn't rerunning the gap enough?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: your final classroom review

This is the last lesson of the weekday sequence. In the rehearsal, the director listens to your staffing brief from Lesson 144 and asks one question: **"What evidence would change your mind?"** Before you read on, write down the most consequential assumption in that brief.

Today you'll defend a recommendation, revise it when the evidence changes and leave a clear record for a second reviewer. Everything is still a fictional rehearsal: no live system changes, and the director, not you, makes the decision.

## 1 · Prepare a decision someone else can inspect

Build the briefing in this order:

- the requested action, and the alternative,
- one measured result, with its denominator and version,
- the consequence for visitors,
- the remaining uncertainty and the owner of the next check,
- a condition that would **reverse** your recommendation.

A technically accurate report can still be hard to use if the decision is buried in test output. Put the result the director needs first. Keep reproducible details, such as evidence IDs, case counts and versions, in a separate **evidence appendix** that a reviewer can follow.

Be careful with promises. A fallback that worked in rehearsal was checked under the conditions you tested. Don't promise that it will work under every future condition; say what was checked and when it should be checked again.

**Predict.**

```quiz
Which opening line best serves the director?
- "We ran 20 version C examples across two interfaces and logged each route."
- "The results are mixed, so more analysis may be needed."
* "Hold the kiosk trial and keep the current menu: two of 20 version C examples were routed wrongly."
```

```quiz
Which statement about the fallback belongs in the briefing?
* "In rehearsal, the static menu opened without the reader and reached the desk option; the desk lead rechecks it before any trial."
- "The static menu will work under any future condition."
- "The fallback is safe, so no owner is needed."
```

## 2 · Inspect a rehearsal brief

The checklist below only examines whether each section has text. Predict which items will be flagged. Then decide what kind of review is needed once the list is clear.

```python
brief = {"decision": "Hold the kiosk trial.",
         "evidence": "Two wrong routes in 20 version C examples.",
         "alternative": "Keep the current menu.",
         "owner": "Desk lead", "recheck": " "}
sections = ["decision", "evidence", "alternative", "owner", "recheck"]
for number, name in enumerate(sections, start=1):
    if not brief.get(name, "").strip():
        print(number, name)
```

`enumerate(sections, start=1)` pairs each name with a number starting at 1, so the numbers match how a person counts the items. `brief.get(name, "")` treats a missing section like an empty one, and `.strip()` removes spaces, so a field holding only `" "` counts as blank. Only one line prints: `5 recheck`.

The fifth item needs real content. A useful replacement might require the desk lead to rerun the two failed examples and a fresh kiosk sample before the next review. But a filled field can still be vague or wrong. "Check things again" would pass this checklist. Another person must judge whether each answer addresses the actual risk.

**Predict.**

```quiz
What would the loop print if `"owner"` were deleted from `brief` instead?
- Nothing new: `get` raises no error, so the owner is skipped
* `4 owner` and then `5 recheck`
- A `KeyError` for `"owner"`
```

```quiz
The checklist prints nothing for a new brief. Does that prove the recommendation is defensible?
- Yes: every section has an answer
- Yes, as long as the owner signs it
* No: nonempty text can still be vague or inaccurate, so a reviewer must inspect the evidence and reasoning
```

## 3 · Take a challenge

New evidence arrives. Both known failing examples now pass on version **D**. No fresh cases were reviewed, and D's export includes an **unexpected field**.

Sort the claims before you say anything:

- **Historical facts about C** stay true: two of 20 version C examples were routed wrongly. A later version doesn't change what C did.
- **Claims about D** need more evidence. Passing the two known examples shows that the change fixed those cases. It doesn't show that the change generalizes, so a fresh, independent sample is needed.
- **The unexpected field** belongs to the privacy owner, who checks export fields. Nobody should widen the trial until that owner explains it.

**Predict.**

```quiz
Why aren't the two corrected examples enough to recommend D?
* The change may only fix the known examples
- Two examples are always too few for any claim
- D must be tested on version C's records first
? Fresh, independent cases test whether it generalizes.
```

```quiz
What happens to the statement "two of 20 version C examples were routed wrongly" now that D exists?
- It should be deleted, because C is no longer proposed
* It stays in the record as a historical fact about C
- It should be rewritten to describe D
```

## 4 · Worked example: a decision log

When a recommendation changes, keep the earlier entry and add a new one with its reason. This log stores each decision with a reason and a reversal condition, then prints the history with `enumerate`. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: a decision log that keeps earlier decisions
log = []

def revise(decision, reason, reverse_if):
    log.append({"decision": decision, "reason": reason,
                "reverse_if": reverse_if})

revise("Hold the kiosk trial.",
       "Two wrong routes in 20 version C examples.",
       "Fresh kiosk cases pass on a corrected version.")
revise("Keep holding; review version D.",
       "Both known examples pass on D, but no fresh cases yet.",
       "A fresh kiosk sample passes and the export field is explained.")
for number, entry in enumerate(log, start=1):
    print(f"{number}. {entry['decision']} Because: {entry['reason']}")
print("Reverse when:", log[-1]["reverse_if"])
print(len(log), log[0]["decision"])
```

```output
1. Hold the kiosk trial. Because: Two wrong routes in 20 version C examples.
2. Keep holding; review version D. Because: Both known examples pass on D, but no fresh cases yet.
Reverse when: A fresh kiosk sample passes and the export field is explained.
2 Hold the kiosk trial.
```

`revise` appends; it never overwrites. The first decision is still `log[0]` after the revision, so a second reviewer can see what was known at each stage and why the recommendation moved. `log[-1]` is always the current decision, and its reversal condition answers the director's question directly. Notice that the second entry is still a hold: the new evidence changed the reason, not yet the action.

Now add a third entry for the day a fresh kiosk sample passes on D. Predict the last line before you run it.

## 5 · A defensible decision on one card

**Predict.**

```quiz
A later report changes the recommendation. Why keep the earlier decision in the log?
- So the director can choose whichever decision they prefer
- Because deleting entries from a list raises an error
* It records what was known at each stage and explains the reason for the revision
```

| Part of the record | What it gives a second reviewer |
|---|---|
| Decision first | the action the director is asked to take |
| Measured result | a count, a denominator and a version |
| Evidence appendix | IDs and inputs to reproduce the count |
| Owner and recheck | who checks what next, and when |
| Reversal condition | the fact that would change the decision |
| Decision log | earlier decisions, kept, with reasons |

The rule for the day: **lead with the decision, say what would reverse it and keep every earlier decision with its reason. A complete checklist is where review starts, not where it ends.**

**Independent practice** Write a helper that lists blank or missing sections by name without returning their content. Test it with a complete mapping and with one where the evidence field holds only whitespace. Then give a 60-second briefing aloud, or write a short transcript, and invite a challenge about capacity, privacy or rollback. Revise one sentence in response, and keep the reason for the change in your log.

## 6 · Exit ticket

In three sentences: **Write the decision you can defend today, a fact that would reverse it and the first step a reviewer could take to reproduce your evidence.** Save your answer to `submissions/lesson_147_exit.txt`, and keep it with your capstone preparation.

## 7 · Before next class

**Reading** (free, official, about 5 minutes): the entry for [`enumerate`](https://docs.python.org/3.12/library/functions.html#enumerate) in the Python 3.12 built-in functions. Read what the `start` argument changes, and the equivalent generator shown in the entry. Pairs with Sections 2 and 4.

**Coming up:** HW-052, evidence references, is due **{date:homework-HW-052}, 11:59 p.m. CT**. The Pack 49 lab, a Meridian decision rehearsal, and the Pack 49 quiz are on **{date:lab-Week-49}**. This is the last weekday lesson of the course. After the lab and quiz, begin the [Stage 5 capstone: should Meridian pilot an AI router?](../stage_05/project.md), allowing eight 45–60 minute blocks, then take the [internal cumulative final](../stage_05/final.html) on Packs 1–49.

Python 3.12 · Enumerating a sequence | https://docs.python.org/3.12/library/functions.html#enumerate
