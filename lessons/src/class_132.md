---
format: deep
prereq: Lesson 131 (precision, recall and their denominators), Lesson 130 (the confusion matrix) and Lesson 126 (abstaining with a desk offer).
recall-answer: Over the three **automatic** decisions, recall is **2/3**: two of the three hours questions the router decided were routed H. Over **all four** true H cases, including the desk offer, it is **2/4**, one half. The two fractions describe different populations, so a report must say which one it uses.
recall-check: ["2/3|2 of 3|two of three|two out of three|2 out of 3|0?\\.6|two.thirds", "2/4|2 of 4|two of four|two out of four|2 out of 4|1/2|half|0?\\.5"]
---
**What you'll be able to do after this lesson**

- Compute automatic coverage, and count desk offers separately from wrong pages.
- Compare two policies on identical, aligned inputs.
- Turn stated cost weights into a total, and keep the counts beside it.
- Find the weight at which the cheaper policy changes.
- Explain why invented fixtures cannot justify adopting a real classifier.

**Recall · 2 minutes** In Lesson 131, four true H cases gave two H, one L and one DESK. What was recall over the automatic decisions only, and what was it over all four hours questions?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: fewer referrals at what cost?

A candidate router handles more questions automatically, so fewer visitors are sent to the desk. It also sometimes sends a visitor to the wrong page. Recall from Lesson 131 which cases an automatic-only matrix leaves out: the desk offers.

The director must choose between the baseline and the candidate. Today you'll measure **coverage**, compare the two policies on identical inputs, and test whether a cost assumption changes the recommendation. Remember that the candidate's outputs are invented for the classroom: we have no evidence about any deployed model.

## 1 · Set the assumptions first

**Coverage** is automatic decisions divided by all eligible cases. For this exercise, eligible questions have true labels H or L, and predictions may also be DESK. Count a desk offer **separately**, even if nobody accepts it.

Assign one classroom cost unit per desk offer and a variable cost per wrong page. Correct routes add zero. These weights express **priorities** for comparison, not measured money. Real staffing costs would depend on how many visitors accept the offer and how long each takes to handle. Keep the counts visible so the director can challenge the weights.

**Predict.**

```quiz
A router makes six automatic choices in eight eligible cases. What is its coverage?
- 6/6, because coverage counts only automatic choices
* 6/8, three quarters
- 2/8, the share sent to the desk
```

```quiz
Why keep desk offers separate from wrong automatic routes?
- Because a desk offer is always free
- Because desk offers can't be counted
* The service declined to choose, and referral work and wrong answers can carry different costs
```

## 2 · Compare two fixed policies

All three lists below use the same case order. Predict which policy has higher coverage and which is cheaper when a wrong page costs four units.

```python
truth = ["H", "L", "H", "L"]
base = ["H", "DESK", "DESK", "L"]
trial = ["H", "H", "H", "L"]
for routes in (base, trial):
    assert len(truth) == len(routes)
    offers = routes.count("DESK")
    wrong = sum(p != "DESK" and p != t for t, p in zip(truth, routes))
    print(1 - offers / len(truth), wrong, 4 * wrong + offers)
```

Each printed line shows coverage, wrong pages and total cost. `wrong` adds up Booleans: `True` counts as 1, and a case counts only when the route is automatic **and** differs from the truth.

The baseline prints `0.5 0 2`: it covers half the questions, with two offers and no wrong pages, for a cost of two. The candidate prints `1.0 1 4`: it covers all four, but sends one location question to the hours page, for a cost of four. At **one** unit per wrong page, the candidate would cost one and the baseline two. The ranking reverses, so the cost choice is part of the recommendation, not a detail.

**Predict.**

```quiz
At a wrong-page cost of four, which policy is cheaper?
* The baseline: 2 units against 4
- The candidate: it covers every case
- They tie
```

```quiz
At a wrong-page cost of one, what are the two totals?
- Baseline 1, candidate 2
- Both 2
* Baseline 2, candidate 1
```

## 3 · Diagnose: check the alignment

Ordinary `zip` stops at the **shorter** input, with no error. If `routes` lost its last case, the comparison would silently score three cases while the coverage line still divided by four. The `assert` documents an assumption in this fixed example. For unfamiliar inputs, reject mismatched lengths explicitly before scoring; `zip(..., strict=True)` raises `ValueError` when the lengths differ.

Equal lengths are not enough, though. Two lists of the same length can still hold records in different orders, so case 3 of the truth might be scored against case 3 of some other ordering. Matching by **case ID** fixes that: store each policy as a mapping from ID to route, and look each truth ID up. Before you build such a mapping, reject **duplicate IDs**, because a dictionary keeps only the last value for a repeated key and would silently drop a case.

**Predict.**

```quiz
`truth` has four labels and `routes` has three. What does ordinary `zip(truth, routes)` do?
- Raises `ValueError`
- Pads the shorter list with `None`
* Stops after three pairs, without any error
```

```quiz
Why must duplicate case IDs be rejected before records go into a dictionary?
- Dictionaries can't store string keys twice in a row
* A repeated key keeps only its last value, so one case silently disappears
- Duplicates make `zip` raise an error
```

## 4 · Worked example: find the decision boundary

This version counts offers and wrong pages in one loop, checks alignment with `strict=True`, and tries every integer wrong-page cost from zero through five. Predict all eight lines, then press **Show example output**.

```runbox
# Worked example: where does the cheaper policy change?
truth = ["H", "L", "H", "L"]
base = ["H", "DESK", "DESK", "L"]
trial = ["H", "H", "H", "L"]

def cost(routes, weight):
    offers = 0
    wrong = 0
    for t, p in zip(truth, routes, strict=True):
        if p == "DESK":
            offers += 1
        elif p != t:
            wrong += 1
    return weight * wrong + offers

for weight in range(6):
    b, t = cost(base, weight), cost(trial, weight)
    cheaper = "base" if b < t else "trial" if t < b else "tie"
    print(weight, b, t, cheaper)

print(list(zip(truth, ["H", "H"])))
try:
    cost(["H", "H"], 4)
except ValueError as error:
    print("rejected:", error)
```

```output
0 2 0 trial
1 2 1 trial
2 2 2 tie
3 2 3 base
4 2 4 base
5 2 5 base
[('H', 'H'), ('L', 'H')]
rejected: zip() argument 2 is shorter than argument 1
```

The baseline always costs two, because its two offers don't depend on the weight. The candidate costs exactly the weight, because it has one wrong page. Below a weight of two the candidate is cheaper, at two they tie, and above two the baseline wins. That boundary is what the director should see: the recommendation depends on how much a wrong page is assumed to cost. The last two lines show ordinary `zip` quietly dropping cases, and `strict=True` refusing the short list.

Now change the desk cost from one unit to two (`2 * offers`). Predict the new boundary before you run it.

## 5 · Coverage and cost on one card

**Predict.**

```quiz
The cheaper policy changes when the wrong-page weight doubles. What should the director see?
- Only the ranking under the larger weight, since it is more cautious
- Only the cheaper total, to keep the briefing short
* Both rankings, the counts and the weight assumptions behind them
```

| Quantity | How to compute it | What to remember |
|---|---|---|
| coverage | automatic decisions / all eligible cases | DESK lowers it |
| desk offers | count of DESK routes | kept apart from wrong pages |
| wrong pages | automatic routes that differ from the truth | DESK is never "wrong" |
| total cost | weight × wrong + desk cost × offers | weights are priorities, not measurements |
| alignment | equal lengths, or better, matched case IDs | reject duplicates first |

The rule for the day: **compare policies on the same aligned cases, keep offers and wrong pages as separate counts, and show how the ranking moves when the weights move.**

**Independent practice** Extend the worked example with a third policy that refers every case to the desk. Report its automatic coverage, and say whether its automatic accuracy can be measured. Rerun the weight loop with all three policies and record the cheaper one at each weight. Finally, list one measurement you would need to turn a desk offer into an estimate of staff time.

## 6 · Exit ticket

In two or three sentences: **Describe one priority that favors the baseline and one that favors the candidate. State why these four fictional predictions cannot justify adopting a real classifier.** Save your answer to `submissions/lesson_132_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`zip`](https://docs.python.org/3.12/library/functions.html#zip) in the built-in functions. Read the three ways it can treat inputs of different lengths, and find the example where `strict=True` raises `ValueError`. Pairs with Sections 3 and 4.

**Coming up:** HW-047, precision and recall, is due **{date:homework-HW-047}, 11:59 p.m. CT**. The Pack 44 lab, a Meridian classifier comparison matched by case ID under two cost assumptions, and the Pack 44 quiz are on **{date:lab-Week-44}**. Before the lab, be ready to explain why referrals are counted separately from wrong automatic answers. Pack 45 starts on {date:class-L133} with [Lesson 133: compare outcomes by channel](../week_45/class_133.html).

Python 3.12 · zip | https://docs.python.org/3.12/library/functions.html#zip
