---
format: deep
prereq: Lesson 137 (trace a contested decision), Lesson 131 (check the denominators) and Lesson 130 (build a confusion matrix).
recall-answer: It returns **`('invalid', 'queued')`**. The case is still queued, so `("queued", "explain")` is not in the table: the **assignment and the decision are missing**, and `follow` reports the last valid state, `queued`.
recall-check: ["invalid", "queued"]
---
**What you'll be able to do after this lesson**

- Count each case once, by its latest status, with `Counter`.
- Compute a correction fraction and state its denominator: the cases with a decision.
- Keep pending and escalated cases visible as unresolved work instead of dropping them.
- Explain why challenged cases are a self-selected sample, not all lookups.
- Plan a test for a proposed rule on examples held aside from the ones that inspired it.

**Recall · 2 minutes** In Lesson 137, what did `follow(["request", "explain"])` return, and which steps were missing?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: three corrections in four reviews

A manager claims the router is wrong three quarters of the time, because reviewers changed three of the four challenged decisions. Recall from Lessons 136 and 137 which visitors enter the review queue: only those who saw the review option and chose to request it.

Today you'll calculate a correction fraction, identify the population it describes and design a follow-up test that could support, or undercut, the manager's claim.

## 1 · Count the cases that reached a decision

Count each case **once**, using its latest status:

- A **corrected** case changed destination.
- A **confirmed** case kept its destination.
- **Pending** and **escalated** cases remain unresolved in this report.

Dividing corrections by completed decisions describes the reviewed cases with outcomes. It does **not** describe all lookups. A visitor who notices a wrong route might challenge it. Someone else may abandon the page, or find the review option difficult to use. Those differences affect who appears in the review data, so even a large review queue can miss systematic problems.

**Predict.**

```quiz
Two corrections, three confirmations and five unresolved cases are reported. What fraction of decisions changed?
* Two fifths: only five cases have a decision
- Two tenths: two out of all ten cases
- Two thirds: two corrections for three confirmations
```

```quiz
Why might reviewed cases differ from the general request population?
- They are chosen at random by the router
* Visitors choose whether to challenge, and some never reach the review option
- Reviewers only look at correct routes
```

## 2 · Inspect the denominator

Predict all three printed values: the decided count, the unresolved count and the correction fraction. What would change if the escalated case later became a confirmation?

```python
from collections import Counter

latest = ["corrected", "confirmed", "pending",
          "corrected", "escalated", "corrected"]
counts = Counter(latest)
decided = counts["confirmed"] + counts["corrected"]
fraction = counts["corrected"] / decided if decided else None
print(decided, len(latest) - decided, fraction)
```

It prints `4 2 0.75`. Four cases have decisions and two remain unresolved. The fraction is 0.75 **among the four with decisions**, not among six cases and not among all lookups. A later confirmation of the escalated case would make it three fifths.

The conditional expression guards the division. With no decisions, the fraction would be undefined, so the code returns `None` instead of raising `ZeroDivisionError`. A queue full of pending cases still needs attention: `None` is not good news.

**Predict.**

```quiz
If the escalated case later becomes a confirmation, what does the line print?
- `4 2 0.75`
- `5 1 0.75`
* `5 1 0.6`
```

```quiz
What does `Counter(latest)["withdrawn"]` return for this list?
* `0`
- `None`
- A `KeyError`
```

## 3 · Translate a correction into a test

Several fictional corrections involve the phrase "branch directions" being routed to hours, H, instead of location, L. Write a **synthetic** example that reproduces the mismatch, so that you test the rule without copying any visitor's words. Ask the content owner to verify the expected page.

Then test a proposed rule in three places: on the example, on nearby phrases with different meanings, such as "branch hours", and on independent cases **held aside** for evaluation. Cases used to design a change tend to favor it. Only examples the rule has never seen can check whether the improvement extends further.

**Predict.**

```quiz
Why test an adjusted rule on examples kept aside?
- Because the corrected examples might be deleted
* Cases used to design the change may favor it
- To make the test run faster
? Independent examples check whether it extends further.
```

```quiz
Who should confirm that "branch directions" belongs on L?
- The router, by re-running itself
- The visitor who challenged the route
* The content owner of those pages
```

## 4 · Worked example: the same corrections, different denominators

`correction_rate` returns the decided count, the unresolved count and an exact `Fraction`. It runs on today's statuses, on the same cases after the escalation is confirmed, and on a queue with no decisions. Predict all three lines, then press **Show example output**.

```runbox
# Worked example: the same corrections, different denominators
from collections import Counter
from fractions import Fraction

def correction_rate(latest):
    counts = Counter(latest)
    decided = counts["confirmed"] + counts["corrected"]
    fraction = Fraction(counts["corrected"], decided) if decided else None
    return decided, len(latest) - decided, fraction

today = ["corrected", "confirmed", "pending",
         "corrected", "escalated", "corrected"]
later = ["corrected", "confirmed", "pending",
         "corrected", "confirmed", "corrected"]
queue = ["pending", "pending", "escalated"]
for name, latest in [("today", today), ("later", later), ("queue", queue)]:
    decided, open_cases, fraction = correction_rate(latest)
    print(name, decided, open_cases, fraction)
```

```output
today 4 2 3/4
later 5 1 3/5
queue 0 3 None
```

The number of corrections never changes: three in both `today` and `later`. Only the denominator grows, so the fraction falls from 3/4 to 3/5. The queue with no decisions reports `None` and three open cases, which is the work the lead needs to see. None of these numbers says how often the router is wrong across all lookups, because unchallenged requests never appear in the list.

Now add `"corrected"` to `queue` and predict its line before you run it.

## 5 · Learning from reviews on one card

**Predict.**

```quiz
What is the honest way to report "three of four"?
* Reviewers corrected 3 of the 4 challenged cases with a decision
- The router is wrong 75 percent of the time
- The router is right 25 percent of the time
? 2 more are unresolved.
```

| Quantity | Today's example | What it describes |
|---|---|---|
| decided | 4 | confirmed plus corrected |
| unresolved | 2 | pending plus escalated, still owned by someone |
| correction fraction | 3/4 | corrections among decided challenged cases only |
| all lookups | unknown | needs a sample of unchallenged cases |
| held-aside cases | separate set | checks a proposed rule fairly |

The rule for the day: **report a correction fraction with its denominator and its unresolved cases, and never read challenged cases as all requests.**

**Independent practice** Write a helper that accepts a mapping from case token to latest status and returns the decided, corrected and unresolved counts. Test an empty mapping and an all-pending mapping. Add a comment with a plan for evaluating a sample of unchallenged synthetic questions, and explain why using the corrected examples both to design and to evaluate a change would overstate the evidence.

## 6 · Exit ticket

In two or three sentences: **Write an update for the lead that reports the observed fraction with its denominator, names the unresolved work and identifies who should test a proposed change.** Save your answer to `submissions/lesson_138_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Counter objects](https://docs.python.org/3.12/library/collections.html#collections.Counter) in the `collections` documentation. Check what a `Counter` returns for a missing key. Pairs with Sections 2 and 4.

**Coming up:** HW-049, a review disposition function, is due **{date:homework-HW-049}, 11:59 p.m. CT**. The Pack 46 lab, a Meridian review history with transitions and counts, and the Pack 46 quiz are on **{date:lab-Week-46}**. Pack 47 starts on {date:class-L139} with [Lesson 139: define the governed system](../week_47/class_139.html).

Python 3.12 · Counter objects | https://docs.python.org/3.12/library/collections.html#collections.Counter
