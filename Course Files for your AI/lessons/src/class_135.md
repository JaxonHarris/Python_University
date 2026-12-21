---
format: deep
prereq: Lesson 134 (stress-testing a small sample), Lesson 133 (comparing outcomes by channel) and Lesson 131 (checking the denominators).
recall-answer: One changed decision moves a group of 20 by `100/20` = **5 percentage points**. The group is **not** flagged as sparse, because the local rule flags fewer than twenty and 20 is not fewer than twenty.
recall-check: ["\\b5\\b|five", "not|\\bno\\b|isn|enough|meet|reach|pass|ok|fine"]
---
**What you'll be able to do after this lesson**

- Fix the population, the window length and the decision rule before looking at results.
- Compare adjacent windows with a bounded `deque` and exact `Fraction` arithmetic.
- Explain how a change in channel mix can move a pooled rate while every channel's rate stays the same.
- Write a response rule with distinct outcomes for review, stable, sparse and missing evidence.
- Separate a monitoring signal from a claim about why it happened.

**Recall · 2 minutes** In Lesson 134, a group of 20 requests gains one referral while its total stays fixed. How many percentage points does its referral rate move, and does the desk lead's rule flag it as sparse?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: an alert with two explanations

Desk offers at Meridian increased this week. Did the router change, or did a larger share of requests arrive through the kiosk? Lesson 133 showed that a pooled rate weights each channel by its number of requests, and Lesson 134 showed how far small groups can swing.

Today you'll compare adjacent windows, see how traffic mix alone can move a pooled rate, and write an investigation plan for a change in referral rate. A signal tells you **where to look**. It doesn't tell you why.

## 1 · Define the signal

Fix the population, the interval length and the decision rule **before** looking at results. Meridian's example rule:

- compare completed weeks in the **same channel**,
- flag a referral increase of **at least ten percentage points** when both windows contain at least twenty eligible requests,
- flag missing or sparse evidence **separately**.

These are operational triggers for review, not verdicts about the router.

A shift in inputs or outputs over time is sometimes called **drift**. A rising referral rate can reflect different questions, a new menu or a bug in event collection. To assess whether **correctness** changed, obtain independently labeled outcomes. Predicted labels by themselves cannot supply those answers.

**Predict.**

```quiz
A channel rises from one offer in twenty to three in twenty. Does the example rule trigger review?
- No: the rise is only two offers
* Yes: both windows have twenty requests and the rise is exactly ten points
- No: twenty requests is sparse
```

```quiz
DESK offers rose this week. What would show whether routing accuracy fell?
- The DESK count itself
- A second week of predicted labels
* Independently labeled outcomes for matched cases
```

## 2 · Keep the last two windows

The following fictional weeks for one interface are consecutive and complete. Each pair holds offers and total requests. Predict which comparison reaches the threshold exactly.

```python
from collections import deque
from fractions import Fraction

recent = deque(maxlen=2)
for offers, total in [(2, 20), (4, 20), (9, 40)]:
    recent.append(Fraction(offers, total))
    if len(recent) == 2:
        delta = recent[1] - recent[0]
        print(100 * delta, delta >= Fraction(1, 10))
```

A `deque` with `maxlen=2` holds at most two entries. After the first append it holds one rate, so nothing prints. The second append fills it, and the first increase, from `1/10` to `1/5`, is exactly `10` points, so the comparison prints `True`. The third append discards the oldest entry. The second increase is `5/2`, two and a half points, so it prints `False`.

`Fraction` matters at the boundary: `Fraction(1, 5) - Fraction(1, 10)` equals `Fraction(1, 10)` exactly, so `>=` gives a clean answer.

The bounded deque can't detect a **missing week** by itself. It holds whatever was appended last. Check period labels and collection completeness before constructing adjacent pairs.

**Predict.**

```quiz
After the third append, what does `recent` hold?
* The rates for the second and third weeks
- All three rates
- Only the third week's rate
```

```quiz
Suppose a week's records were lost and the next week was appended instead. What does the deque do?
- It raises an error
* Nothing special
- It leaves a gap
? It compares whichever two weeks were appended last.
```

## 3 · Test a traffic change

Suppose kiosk referral rates stay at **40 percent** and web rates at **10 percent**. Start with 20 kiosk requests and 80 web requests. Reverse those volumes for the next period. Calculate the pooled rate for each window, using counts:

- in each window, multiply each channel's volume by its rate,
- add the referrals and divide by all 100 requests.

Explain the change using counts, even though neither channel's rate moved. This is the second explanation from Section 0: the pooled rate can rise because more requests come from the channel with the higher referral rate, with no change in the router at all.

**Predict.**

```quiz
With both channel rates unchanged, kiosk at 40 percent and web at 10 percent, the volumes become 50 and 50. What is the pooled referral rate?
- 50 percent
- 40 percent
* 25 percent
```

## 4 · Worked example: adjacent windows with labels

Each record now carries its **week number**, so the loop can check that a pair is really adjacent before comparing it. Week 12 is missing from the list. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: adjacent windows with period labels
from collections import deque
from fractions import Fraction

weeks = [(10, 2, 20), (11, 4, 20), (13, 9, 40), (14, 3, 20), (15, 4, 12)]
recent = deque(maxlen=2)
for week, offers, total in weeks:
    recent.append((week, Fraction(offers, total), total))
    if len(recent) < 2:
        continue
    (w0, r0, n0), (w1, r1, n1) = recent
    if w1 != w0 + 1:
        print(w0, w1, "gap: check collection")
    elif min(n0, n1) < 20:
        print(w0, w1, "sparse")
    else:
        delta = r1 - r0
        print(w0, w1, 100 * delta, "review" if delta >= Fraction(1, 10) else "stable")
```

```output
10 11 10 review
11 13 gap: check collection
13 14 -15/2 stable
14 15 sparse
```

The checks run in a fixed order: adjacency first, then volume, then the threshold. Weeks 11 and 13 aren't compared at all, because the missing week means they aren't adjacent. Weeks 13 and 14 show a **drop** of seven and a half points, and this one-sided rule calls it `stable`. Week 15 has only 12 requests, so the last pair is flagged as sparse instead of being judged.

Now change week 14 to `(14, 0, 20)`, so every offer disappears. Predict the third line. Would this rule ever ask anyone to look?

## 5 · Monitoring on one card

**Predict.**

```quiz
Why check period labels before comparing the two entries in a full deque?
* The entries might come from weeks that aren't consecutive
- A full deque might hold three entries
- `Fraction` can't compare rates from different weeks
```

| Outcome | When it applies | Next step |
|---|---|---|
| missing | a window has no observations | check event collection |
| sparse | either window has fewer than 20 requests | keep counts, gather more |
| review | rise of at least 10 points with enough data | investigate inputs and labels |
| stable | change below the threshold | keep monitoring |

The rule for the day: **fix the rule before the data, compare only true neighbors, and treat a signal as a reason to investigate, never as proof of a cause.**

**Independent practice** Build a function that compares two complete windows for one channel and returns review, stable or sparse. Use exact arithmetic at the boundary, and add a distinct outcome for no observations. Test a decrease as large as the increase threshold. Would a one-sided alert notice a sudden disappearance of all offers? Suggest an independent check for that risk.

## 6 · Exit ticket

In two or three sentences: **State one follow-up for the data collection owner and one for the service owner. Include the evidence each should inspect before changing the router.** Save your answer to `submissions/lesson_135_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [deque objects](https://docs.python.org/3.12/library/collections.html#collections.deque) in the `collections` module. Read what happens when a bounded deque is full and a new item is appended. Pairs with Sections 2 and 4.

**Coming up:** HW-048, channel outcomes, is due **{date:homework-HW-048}, 11:59 p.m. CT**. The Pack 45 lab, a Meridian monitoring review, and the Pack 45 quiz are on **{date:lab-Week-45}**. Before then, be ready to explain how channel mix can change the combined referral rate. Pack 46 starts on {date:class-L136} with [Lesson 136: give reviewers authority to intervene](../week_46/class_136.html).

Python 3.12 · deque objects | https://docs.python.org/3.12/library/collections.html#collections.deque
