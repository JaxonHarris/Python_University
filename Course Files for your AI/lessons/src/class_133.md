---
format: deep
prereq: Lesson 132 (comparing costs and coverage), Lesson 131 (checking the denominators) and Lesson 130 (building a confusion matrix).
recall-answer: Coverage counts how often the router made an **automatic** choice, not how often that choice was **right**. The candidate in Lesson 132 covered all four questions but sent one visitor to the **wrong page**, so you also need the true labels to count wrong routes.
recall-check: ["wrong|incorrect|correct|right|accura|error|mistake|label|truth"]
---
**What you'll be able to do after this lesson**

- Define a subgroup by a stated characteristic, and say what that characteristic does and does not tell you.
- Group eligible requests by channel with `defaultdict`, and compute coverage per channel.
- Explain why a pooled rate and an equal average of channel rates can disagree.
- Keep counts beside every rate, and mark an error fraction with no automatic choices as undefined.
- Propose a test that separates an interface difference from a difference in the questions asked.

**Recall · 2 minutes** In Lesson 132, the candidate policy covered all four fictional questions. Why doesn't that coverage alone show that every visitor reached the right page?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: one number for two channels

The FAQ router at Meridian Library makes an automatic choice in nine cases out of ten. That headline sounds healthy, but Lesson 132 showed that coverage says nothing about whether a route was correct. There's a second question hiding inside the same number: did every channel get that level of service, or did one channel carry the referrals?

Requests reach the router through two fictional interfaces, the **web** form and the library **kiosk**. Today you'll break the headline down by channel and check whether a combined result hides a service gap.

## 1 · Define a useful comparison

A **subgroup** is a subset of requests selected by a stated characteristic. Meridian compares two interfaces, web and kiosk. Both offer the same three results:

- `H`, a route to the hours page,
- `L`, a route to the location page,
- `DESK`, an offer of staff assistance, which is not an automatic route.

The channel describes **how a request arrived**. It supplies no evidence about a visitor's identity, and these synthetic observations contain no visitors or personal attributes at all.

For each channel, count three things: all **eligible** requests, **automatic** routes and **wrong** automatic routes. Then:

- **coverage** is automatic divided by eligible,
- the **error fraction** among automatic choices is wrong automatic divided by automatic.

Keep the counts beside the rates. A channel with no automatic choices has no denominator for the error fraction, so that fraction is **undefined**, not zero.

**Predict.**

```quiz
A channel has two eligible requests and one of them is offered DESK. What is its coverage?
* One out of two
- Two out of two
- Zero, because DESK is a failure
```

```quiz
What does the channel label tell you about the person who asked?
- Which visitors need more help
* Nothing
- Whether the visitor was a regular user
? It only records which interface the request came through.
```

## 2 · Reconstruct the headline

Predict the coverage of each channel. Which channel received the only desk offer? Each row represents one eligible request.

```python
from collections import defaultdict

rows = [("web", "H")] * 8 + [("kiosk", "L"), ("kiosk", "DESK")]
groups = defaultdict(list)
for channel, result in rows:
    groups[channel].append(result)
for channel, results in sorted(groups.items()):
    automatic = sum(r != "DESK" for r in results)
    print(channel, automatic, len(results), automatic / len(results))
```

`defaultdict(list)` starts an empty list the first time a channel appears, so the loop never needs to check whether a key exists. `sorted` puts `kiosk` before `web`. The sum counts `True` as one for each result that isn't `DESK`.

The kiosk gets one automatic choice in two cases, `0.5`. The web gets eight in eight, `1.0`. Pool the counts and you recover nine in ten. Averaging the two coverage fractions **equally** gives 75 percent instead: that gives both interfaces the same weight even though the web carried four times as much traffic. Neither calculation reveals whether the automatic choices were correct, because these rows carry no reference labels.

**Predict.**

```quiz
What is the equal average of the two channel coverages, 1/2 and 8/8?
- 90 percent
- 50 percent
* 75 percent
```

```quiz
Why is the pooled coverage, 9/10, closer to the web's rate than the kiosk's?
* The web supplies eight of the ten requests
- The kiosk's rate is rounded down
- Pooling always favors the higher rate
? It carries more weight in the pooled count.
```

## 3 · Look for a competing explanation

The kiosk's lower coverage has more than one possible cause. Perhaps the kiosk presents a **shorter menu** than the web, so the router has less to work with. Or perhaps kiosk users ask more **unsupported questions**, ones that no page answers.

Two kinds of test separate those stories:

- A **paired test** sends the same fictional phrases through both interfaces. If coverage still differs, the interface itself is the difference.
- A **usual-mix sample** reflects the questions each channel actually receives. It tells you what each channel's users experience, but it can't say why.

Decide which question each test answers before you run either one. And remember that two kiosk requests are very little evidence: Lesson 134 measures exactly how little.

**Predict.**

```quiz
The same twenty fictional phrases are sent through both interfaces, and the kiosk still offers DESK more often. What does that suggest?
- Kiosk users ask harder questions
* The interface itself changes how the router responds
- Nothing, because the phrases were invented
```

## 4 · Worked example: one headline, three stories

The function below reports coverage for both expected channels, then the pooled count. Scenario B uses different rows but the same headline. Scenario C has no kiosk rows at all. Predict all nine lines, then press **Show example output**.

```runbox
# Worked example: one headline, three channel stories
from collections import defaultdict

def report(label, rows):
    groups = defaultdict(list)
    for channel, result in rows:
        groups[channel].append(result)
    pooled = 0
    for channel in ("kiosk", "web"):
        results = groups[channel]
        automatic = sum(r != "DESK" for r in results)
        pooled += automatic
        shown = f"{automatic}/{len(results)}" if results else "no requests"
        print(label, channel, shown)
    print(label, "pooled", f"{pooled}/{len(rows)}")

report("A", [("web", "H")] * 8 + [("kiosk", "L"), ("kiosk", "DESK")])
report("B", [("web", "H")] * 5 + [("web", "DESK")] + [("kiosk", "L")] * 4)
report("C", [("web", "H")] * 3)
```

```output
A kiosk 1/2
A web 8/8
A pooled 9/10
B kiosk 4/4
B web 5/6
B pooled 9/10
C kiosk no requests
C web 3/3
C pooled 3/3
```

Scenarios A and B share the headline `9/10`, yet the gap sits in the kiosk in A and in the web in B. The pooled number alone could never tell them apart. The loop walks a **fixed list** of expected channels instead of `groups`, so a channel with no rows still appears in the report. Looking up a missing key in a `defaultdict` creates an empty list, and the function prints `no requests` rather than a misleading `0/0` or a crash from dividing by zero.

Now move the single `DESK` in scenario B from the web to the kiosk. Predict the three B lines before you run it.

## 5 · Channel comparisons on one card

**Predict.**

```quiz
A channel has zero automatic choices and zero recorded wrong pages. What is its error fraction among automatic choices?
- Zero
- One
* Undefined
? There are no automatic choices to divide by.
```

| Measure | Numerator | Denominator |
|---|---|---|
| coverage | automatic routes | eligible requests |
| error fraction | wrong automatic routes | automatic routes |
| pooled coverage | all automatic routes | all eligible requests |
| equal average | sum of channel rates | number of channels |

The rule for the day: **report each channel's counts beside its rates, list every expected channel even when it is empty, and never read a channel label as a fact about a visitor.**

**Independent practice** Write a function that takes triples of channel, reference and prediction, and counts wrong page decisions by channel. Exclude desk offers from wrong-page counts. Include a test where one channel receives only referrals, and decide how to display an expected channel with no rows. Then explain in one sentence why the error fraction for the referral-only channel can't be zero.

## 6 · Exit ticket

In two or three sentences: **Describe one conclusion supported by the observed channel counts, and one claim about visitors that would go beyond the evidence.** Save your answer to `submissions/lesson_133_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [defaultdict](https://docs.python.org/3.12/library/collections.html#collections.defaultdict) in the `collections` module. Read how `default_factory` supplies a value for a missing key, and work through the grouping example that uses `list`. Pairs with Sections 2 and 4.

**Coming up:** HW-048, channel outcomes, is due **{date:homework-HW-048}, 11:59 p.m. CT**; its `outcomes` function builds on today's practice. On {date:class-L134}, continue with [Lesson 134: stress-test a small sample](class_134.html).

Python 3.12 · Grouping with defaultdict | https://docs.python.org/3.12/library/collections.html#collections.defaultdict
