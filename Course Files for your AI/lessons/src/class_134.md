---
format: deep
prereq: Lesson 133 (comparing outcomes by channel), Lesson 131 (checking the denominators) and Lesson 132 (comparing costs and coverage).
recall-answer: The two fractions are equal: **2/4 and 50/100 are both one half**, so the kiosk and the web have the same referral rate. But the kiosk rests on only **four** requests and the web on a hundred, so keep the counts beside the rates: the kiosk's rate is far less certain.
recall-check: ["half|1/2|50|same|equal", "4|four|100|hundred|count|denominator|small|few|fewer|less"]
---
**What you'll be able to do after this lesson**

- Calculate how far one changed decision moves a rate when the denominator is fixed.
- Tell percentage points apart from a relative percent change, and label both.
- Use `Fraction` to keep rate arithmetic exact.
- Apply a local sparse-evidence flag without treating the threshold as proof of a good sample.
- Report a small result without promising anything about future requests.

**Recall · 2 minutes** In Lesson 133, how would you compare a kiosk with two referrals in four requests and a web form with fifty referrals in a hundred? What must you report beside the two rates?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: how much can one case matter?

The kiosk recorded two referrals in four requests. The web recorded fifty in a hundred. Both rates are one half, and Lesson 133 taught you to report the counts beside them. Today you'll see why that matters: you'll quantify the effect of changing **just one decision**, and keep that calculation apart from any prediction about future requests.

The Meridian desk lead wants to know which channel's rate is fragile before anyone acts on it. All counts in this pack are synthetic.

## 1 · Hold the denominator fixed

In a group of `n` requests, changing one automatic route to a referral increases the referral fraction by `1/n`. Three conditions keep that statement honest:

- An automatic case must **exist** to change. If every request was already referred, the rate can't rise.
- Changing a referral back to an automatic route moves the same distance **down**, when a referral exists.
- **Adding** a new observation is different: it changes the denominator too.

A move from 50 percent to 75 percent is **25 percentage points**. Relative to the original 50 percent, it is a **50 percent increase**. Both numbers are correct, so label your units. A small denominator lets one case shift the rate a long way.

**Predict.**

```quiz
In a group of 4 requests, how far can one changed decision move the referral rate?
- 4 percentage points
- 1 percentage point
* 25 percentage points
```

```quiz
A referral rate rises from 20 percent to 30 percent. Which description is correct?
* 10 percentage points, which is a 50 percent relative increase
- 10 percent, and nothing else
- 50 percentage points
```

## 2 · Keep the arithmetic exact

`Fraction` represents a ratio of integers exactly, so `Fraction(2, 4)` is stored and printed as `1/2`. Predict both new rates and the differences in percentage points.

```python
from fractions import Fraction

for offers, total in [(2, 4), (50, 100)]:
    before = Fraction(offers, total)
    after = Fraction(offers + 1, total)
    print(before, after, 100 * (after - before))
```

The kiosk moves from one half to three quarters, a change of `25` points. The web moves from one half to `51/100`, a change of `1` point. Multiplying a `Fraction` by 100 gives another `Fraction`, and a whole-number fraction prints without a denominator.

This calculation measures **sensitivity** to a single changed decision. It does not estimate a confidence interval, and it says nothing about the chance that the next visitor will ask for assistance.

**Predict.**

```quiz
What does `print(Fraction(50, 100))` show?
- `50/100`
* `1/2`
- `0.5`
```

```quiz
Does the one-case calculation give a confidence interval for the kiosk's rate?
- Yes: 25 points either side is the interval
- Yes, once the result is written as a `Fraction`
* No: it describes one fixed change, not sampling uncertainty
```

## 3 · Keep sparse evidence visible

The desk lead wants a flag when a comparison contains **fewer than twenty** observations on either side. This is a **local review policy**, not a law of statistics. Crossing twenty doesn't guarantee a representative sample. When the flag fires:

- keep the count in the report,
- note that the evidence is sparse,
- request more observations.

Count what the observations actually contribute, too. If all the rows came from the same test script, repetition may add little new information, however many rows there are.

Don't drop a sparse or empty group from the report. A channel that vanishes looks the same as a channel with no problems.

**Predict.**

```quiz
A comparison has 19 kiosk requests and 120 web requests. Under the desk lead's rule, what happens?
* The comparison is flagged as sparse, and the counts stay in the report
- No flag: the total is well over twenty
- The kiosk group is removed from the report
```

## 4 · Worked example: one decision across four groups

Each group gains one referral while its total stays fixed. The loop prints the starting count, the change in percentage points, the relative change in percent and the sparse flag. Predict all four lines, then press **Show example output**.

```runbox
# Worked example: how far one changed decision moves a rate
from fractions import Fraction

for offers, total in [(2, 4), (1, 5), (10, 20), (50, 100)]:
    before = Fraction(offers, total)
    after = Fraction(offers + 1, total)
    points = 100 * (after - before)
    relative = 100 * (after - before) / before
    flag = "sparse" if total < 20 else "enough"
    print(f"{offers}/{total}", points, relative, flag)
```

```output
2/4 25 50 sparse
1/5 20 100 sparse
10/20 5 10 enough
50/100 1 2 enough
```

The point change is always `100/total`, whatever the starting count. The relative change depends on the starting rate as well: one more referral in `1/5` **doubles** the rate, a 100 percent relative increase, while the point change is only 20. That's why a headline that says "referrals doubled" needs the counts beside it. The group of twenty reaches the local threshold exactly, because the flag uses `total < 20`.

Now add `(0, 5)` to the list and predict what happens. Which line fails, and why does the relative change need a guard?

## 5 · Sensitivity on one card

**Predict.**

```quiz
A channel has 5 referrals in 5 fixed requests. What is the largest referral count after changing at most one outcome?
- 6
* 5
- 4
? No automatic case is left to change.
```

| Quantity | Formula | 2/5 to 3/5 | 50/100 to 51/100 |
|---|---|---|---|
| point change | later rate minus earlier rate, times 100 | 20 points | 1 point |
| relative change | point change over earlier rate, times 100 | 50 percent | 2 percent |
| one-case limit | `100 / n` points, with `n` fixed | 20 points | 1 point |
| sparse flag | `n < 20` on either side | flagged | not flagged |

The rule for the day: **say how far one case can move a rate, label points and percent separately, and keep small groups visible with their counts.**

**Independent practice** Write a helper that returns the smallest and largest possible referral counts after changing at most one outcome, with the total fixed. Try zero of five, five of five and two of five. Handle zero volume separately before computing any rate. Then explain in one sentence why a group with no evidence should stay visible in the report.

## 6 · Exit ticket

In two or three sentences: **One channel has no wrong routes among two automatic choices. Write a sentence reporting that observation without promising the next choice will be correct.** Save your answer to `submissions/lesson_134_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Fraction objects](https://docs.python.org/3.12/library/fractions.html#fractions.Fraction) in the `fractions` module. Read the constructor forms that take two integers, and note how a fraction is normalized to lowest terms. Pairs with Sections 2 and 4.

**Coming up:** HW-048, channel outcomes, is due **{date:homework-HW-048}, 11:59 p.m. CT**; its tests should include the zero-volume case from today's practice. On {date:class-L135}, continue with [Lesson 135: investigate a change over time](class_135.html).

Python 3.12 · Fraction objects | https://docs.python.org/3.12/library/fractions.html#fractions.Fraction
