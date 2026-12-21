---
format: deep
prereq: Lesson 143 (testing a staffing assumption), Lesson 142 (comparing costs over one horizon) and Lesson 141 (checking evidence before a decision).
recall-answer: Three quarters of 80 offers is 60 cases, which need 40 + 5 × 60 = 340 minutes, so the headroom is **-40**. The negative sign means a **shortfall**: the plan needs 40 more staff minutes than the desk has available that week.
recall-check: ["40", "short|deficit|negative|minus|-\\s*40|over|exceed|not enough"]
---
**What you'll be able to do after this lesson**

- Lead a brief with the action you want and its scope.
- Separate observations from assumptions, and costs from staff minutes.
- Turn a signed headroom into a plain sentence with `f`-strings.
- Apply a decision order in which a failed mandatory control always comes first.
- Write a follow-up that names an owner, the evidence, a threshold and a review point.

**Recall · 2 minutes** In Lesson 143, the desk had 300 minutes, 40 fixed minutes and five minutes per case. With three quarters of 80 offers accepted, what was the headroom, and what does its sign mean?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: the director has one minute

You now have two findings that pull in different directions. Lesson 142 showed that the trial could save 100 resource units over four weeks. Lesson 143 showed that the desk may run short by 40 minutes in a busy week. Neither finding decides the question, and neither do you: as in Lesson 141, only the **director** can authorize the trial.

The director has about one minute for your note. Today you'll turn conflicting evidence into a short recommendation with a measurable next step, and check that the arithmetic in it matches the numbers behind it.

## 1 · Organize around a decision

A decision brief is built backward from what the reader must do:

- **Lead with the action** you want the director to take, and its scope.
- Give the strongest reason **for** it and the strongest reason **against** it.
- Mark which numbers are **observations** and which depend on **assumptions**.
- List **mandatory controls** separately. A saving can't compensate for a failed required review.
- Offer a **reversible alternative**, a pause trigger and the person who will check the evidence before anyone reconsiders.

Meridian can keep its current menu while the desk lead rehearses a smaller trial. That option costs little to undo. The director should be able to challenge any number in the note without rebuilding a spreadsheet, so each figure needs its period, its workload and its unit.

**Predict.**

```quiz
A candidate saves 200 resource units but needs 30 extra staff minutes. Can the brief call the net gain 170?
- Yes: subtract the minutes from the units
* No: units and staff minutes are different quantities, with no stated conversion
- Yes, if the minutes come from a busy week
```

```quiz
What should the first sentence of the brief contain?
- The full cost table for both options
- A summary of how the model was built
* The action you want the director to take, and its scope
```

## 2 · Translate a result

A number like `-40` is easy to misread in a hurry. This helper turns a staffing result into a sentence. It formats the staffing finding only: the control review and the cost comparison stay separate. Predict both printed lines.

```python
def staffing_note(available, needed):
    gap = available - needed
    if gap < 0:
        return f"Short by {-gap} staff minutes this week."
    return f"{gap} staff minutes remain this week."

print(staffing_note(300, 340))
print(staffing_note(300, 300))
```

The first line is `Short by 40 staff minutes this week.` The helper reports the shortfall as a positive magnitude, using `-gap`, so the reader never has to parse "remaining minus 40." The second line is `0 staff minutes remain this week.`

Zero is a policy question, not a math question. A director who requires spare capacity may pause even at equality, because zero headroom leaves no margin for unexpected work. If your rule treats equality as acceptable, name that policy explicitly in the note.

**Predict.**

```quiz
What does `staffing_note(300, 250)` return?
* `50 staff minutes remain this week.`
- `Short by 50 staff minutes this week.`
- `-50 staff minutes remain this week.`
```

```quiz
Without the `-` in `{-gap}`, what would `staffing_note(300, 340)` return?
- `Short by 40 staff minutes this week.`
* `Short by -40 staff minutes this week.`
- `-40 staff minutes remain this week.`
```

## 3 · Diagnose: read the decision aloud

Read this fictional briefing aloud, as if to the director:

"Keep the current menu for now. At 100 lookups per week, the proposed four-week trial could save 100 units. If three quarters of 80 weekly offers are accepted, the desk would be short by 40 minutes that week. Ask the desk lead to test a smaller workload and bring a revised staffing plan to Friday's review."

Mark the comparison, the assumption, the risk and the next action. Then look for what's missing. The note says nothing about visitor outcomes, such as whether referred visitors got correct answers, and nothing about whether the mandatory controls have passed. Add one sentence that names the missing evidence, without claiming an approval. "The director has approved a trial" would be false: nothing in the evidence grants that.

**Predict.**

```quiz
A mandatory export control fails, but staffing has plenty of headroom. Which action takes priority?
- Review, because capacity is adequate
- Hold until the next busy week
* Stop: spare capacity doesn't repair a failed control
```

```quiz
Which follow-up can someone actually check at the next review?
* "The desk lead reruns the staffing plan at 40 accepted cases and reports by Friday's review
- "Keep an eye on staffing."
- "Revisit the trial when things settle down."
? Pause if forecast workload exceeds 240 minutes.".
```

## 4 · Worked example: a decision rule in order

The decision order matters. A failed mandatory control gives **stop**, whatever the costs or minutes say. Otherwise, incomplete evidence or negative headroom gives **hold**. Only then does the file go to **review**, which is a recommendation for human judgment, not an approval. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: a decision rule and a one-line note
def decide(control, complete, headroom):
    if control == "fail":
        return "stop"
    if not complete or headroom < 0:
        return "hold"
    return "review"

cases = [
    ("cheap, failed export", "fail", True, 60),
    ("busy week", "pass", True, -40),
    ("evidence missing", "pass", False, 60),
    ("exact fit", "pass", True, 0),
]
for label, control, complete, headroom in cases:
    status = decide(control, complete, headroom)
    print(f"{label}: {status} (headroom {headroom} min)")
print(sorted({decide(*row[1:]) for row in cases}))
```

```output
cheap, failed export: stop (headroom 60 min)
busy week: hold (headroom -40 min)
evidence missing: hold (headroom 60 min)
exact fit: review (headroom 0 min)
['hold', 'review', 'stop']
```

The first case has spare minutes, but the failed control decides it. The busy week and the missing evidence both hold, for different reasons, and a good note says which reason applies. The exact fit reaches review only because this rule treats zero as acceptable: that's the policy choice from Section 2, written into code. Every status is a recommendation, and the director can still decline a review.

Now change the first case's headroom to `-10` and predict its status. Then move the `headroom < 0` test above the control check, run it again, and explain why the order matters.

## 5 · Decision briefs on one card

**Predict.**

```quiz
What makes an executive follow-up testable?
- A confident tone and a short sentence
* A named owner, the evidence to collect, a threshold and a review point
- A promise that the trial will save units
```

| Brief element | What it contains | Today's example |
|---|---|---|
| recommendation | action and scope, first | keep the current menu for now |
| comparison | period, workload and unit | 100 units saved over four weeks at 100 lookups a week |
| assumption | what could reverse it | three quarters of 80 offers accepted |
| control status | mandatory checks, listed separately | a failed control means stop |
| next step | owner, evidence, threshold, review point | desk lead, revised staffing plan, Friday's review |

The rule for the day: **lead with the decision, keep units apart and let a failed control outrank every saving. A follow-up is only useful if someone can check it.**

**Independent practice** Write a function that returns `"stop"` for a failed mandatory control, `"hold"` for incomplete evidence or negative headroom, and `"review"` otherwise. Test a cheap candidate with a failed control, and one with zero headroom. Then draft a two-sentence note explaining why the human decision maker might still decline a candidate that reaches review.

## 6 · Exit ticket

In under 45 words: **Give a recommendation, the assumption most likely to reverse it, and an owner with a concrete check.** Save your answer to `submissions/lesson_144_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Formatted string literals](https://docs.python.org/3.12/tutorial/inputoutput.html#formatted-string-literals) in the Python tutorial. Find how an integer after a colon, as in `{gap:5}`, sets a minimum field width, and try one on today's `staffing_note`. Pairs with Sections 2 and 4.

**Coming up:** HW-051, staffing headroom, is due **{date:homework-HW-051}, 11:59 p.m. CT**. The Pack 48 lab, a Meridian trial briefing with cost totals, staffing margins and a director's note, and the Pack 48 quiz are on **{date:lab-Week-48}**. Pack 49 starts on {date:class-L145} with [Lesson 145: trace a claim to its evidence](../week_49/class_145.html).

Python 3.12 · Formatted string literals | https://docs.python.org/3.12/tutorial/inputoutput.html#formatted-string-literals
