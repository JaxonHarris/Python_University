---
format: deep
prereq: Lesson 142 (comparing costs over one horizon), Lesson 141 (checking evidence before a decision) and Lesson 140 (connecting risks to controls).
recall-answer: The candidate was first strictly cheaper in **week 4**: it saves 100 units a week against a 300-unit setup, so the options **tie at week 3**. The 20-unit monitoring charge doesn't move that week, because **both** options pay it, so it **cancels** from the difference.
recall-check: ["4|four", "cancel|both|same|equal|shared"]
---
**What you'll be able to do after this lesson**

- Turn offers into expected accepted cases with an acceptance fraction.
- Compute staff minutes needed and the signed headroom that remains.
- Find the boundary where spare minutes become a shortfall.
- Build a sensitivity table that changes one assumption at a time.
- Explain why weekly headroom can't promise short waits during a rush.

**Recall · 2 minutes** In Lesson 142, at 100 lookups a week, in which week was the candidate first strictly cheaper than the baseline? Why didn't the 20-unit weekly monitoring charge change that week?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a referral is an offer

The candidate FAQ design saves resource units, but it also changes the desk's work. The proposed router **offers** desk help 80 times in a week. That number alone can't predict the queue: an offer is not a case. Some visitors accept the referral and walk over, and others find their answer and leave.

The desk lead wants to know whether the staff can absorb the accepted cases, and which assumption would change that answer. Today you'll estimate accepted cases, calculate spare staff minutes and identify the assumption that reverses a capacity decision. Everything stays in **staff minutes**, a separate column from Lesson 142's resource units.

## 1 · Keep units attached

Build the estimate one unit at a time:

- The **acceptance fraction** is the share of offers that visitors take up. Offers times the fraction gives expected accepted cases.
- Expected cases times the average **handling minutes** per case gives case minutes.
- Add **fixed review time** for training, escalation checks or reporting. That total is the minutes needed.
- Subtract the minutes needed from the minutes staff have **available** after their other duties.

That signed difference is the **headroom**. A positive number means spare minutes in this plan. Zero means every available minute is committed. A negative number measures a shortfall. A weekly total still can't establish that help is available during an opening-hour rush: it adds minutes across the whole week and hides when they are needed.

**Predict.**

```quiz
The desk makes 60 offers and one third are accepted. How many cases enter the workload estimate?
* 20: offers times the acceptance fraction
- 60: every offer is a case
- 180: offers divided by the fraction
```

```quiz
What does a headroom of exactly zero mean?
- The plan has room for a few extra cases
* Every available minute is committed, with no margin for unexpected work
- The desk is short by one case
```

## 2 · Change just one assumption

The desk has 300 minutes available for the pilot. Set aside 40 minutes for review, and allow five minutes per accepted case. Predict both rows if acceptance rises from one half to three quarters, then check them against the explanation.

```python
from fractions import Fraction

for share in (Fraction(1, 2), Fraction(3, 4)):
    accepted = 80 * share
    needed = 40 + 5 * accepted
    print(accepted, needed, 300 - needed)
```

At half uptake, 40 cases need 200 minutes plus the fixed 40, so the first row is `40 240 60`: 60 spare minutes. At three quarters, 60 cases plus overhead need 340 minutes, so the second row is `60 340 -40`, a shortage of 40. One assumption changed, and the decision flipped from "fits" to "short."

`Fraction` keeps the arithmetic exact. `80 * Fraction(1, 2)` is the fraction 40, which prints as `40`, with no rounding error of the kind a float like `0.1` can carry. Neither fraction is a forecast based on live visitors: both are planning assumptions, and the note should say so.

**Predict.**

```quiz
What does `80 * Fraction(2, 3)` print?
- `53`
- `53.333333333333336`
* `160/3`
```

```quiz
Thirty cases take six minutes each, plus 20 fixed minutes, with 190 minutes available. What is the headroom?
* -10 minutes
- 10 minutes spare
- 170 minutes spare
? The plan needs 200.
```

## 3 · Diagnose: find the boundary

Instead of guessing shares, find the exact edge. Subtract the overhead from the available time: 300 minus 40 leaves 260 minutes for cases. Divide by five, and 52 whole cases fit. As a share of the 80 offers, that's `Fraction(52, 80)`, which is 13/20. One more accepted case, the 53rd, needs 305 minutes and leaves a deficit of 5.

Handling time matters as much as uptake. If the average case takes six minutes instead of five, every accepted case costs one more minute. At half uptake that adds 40 minutes, and the 60 spare minutes shrink to 20. A common mistake is to change both numbers at once, then fail to say which one reversed the decision. Change one assumption, record the result, then change the next.

**Predict.**

```quiz
With 260 minutes for cases and six minutes per case, how many whole cases fit?
- 52
* 43
- 44
```

```quiz
A colleague counts all 80 offers as cases at five minutes each. What headroom does that plan report?
- 60
- 0
* -140
```

## 4 · Worked example: a sensitivity table

A **sensitivity table** shows how the answer moves as each assumption changes. This loop tries acceptance shares of one quarter, one half and three quarters, with handling times of five and seven minutes, and prints the inputs and the signed headroom for each row. Then it reports the boundary from Section 3. Predict all eight lines, then press **Show example output**.

```runbox
# Worked example: a sensitivity table with exact fractions
from fractions import Fraction

offers, available, fixed = 80, 300, 40
for share in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
    for minutes in (5, 7):
        accepted = offers * share
        needed = fixed + minutes * accepted
        print(share, minutes, accepted, needed, available - needed)

fits = (available - fixed) // 5
print("whole cases at 5 min:", fits, Fraction(fits, offers))
print("one more case:", available - (fixed + 5 * (fits + 1)))
```

```output
1/4 5 20 140 160
1/4 7 20 180 120
1/2 5 40 240 60
1/2 7 40 320 -20
3/4 5 60 340 -40
3/4 7 60 460 -160
whole cases at 5 min: 52 13/20
one more case: -5
```

Only the quarter-uptake rows fit at both handling times. At half uptake, seven-minute cases already leave the desk 20 minutes short, so the plan depends on handling time as well as uptake. Every number here is exact, because these shares of 80 happen to be whole numbers. With a share like 2/3, the expected workload is `160/3` cases. If you plan in whole appointments, round deliberately and write down which way you rounded before using the result.

Now add `Fraction(13, 20)` to the shares and predict its two rows before you run it.

## 5 · Staffing headroom on one card

**Predict.**

```quiz
The weekly headroom is positive. Why could visitors still wait?
* Because demand can arrive in bursts when fewer staff are on duty, and a weekly sum hides timing
- Because `Fraction` rounds the minutes down
- Because positive headroom means the plan is over capacity
```

| Quantity | How to get it | Unit |
|---|---|---|
| accepted cases | offers times the acceptance fraction | cases |
| minutes needed | fixed time plus cases times handling minutes | staff minutes |
| headroom | available minus needed | staff minutes, signed |
| boundary | (available minus fixed) divided by minutes per case | whole cases |

The rule for the day: **an offer is not a case, and a weekly total is not a wait time. Keep the sign on headroom, and change one assumption at a time.**

**Independent practice** Write a loop over acceptance shares of one quarter, one half and three quarters, and handling times of five and seven minutes. Print the inputs and the signed headroom for each row, using exact fractions for expected workloads. Then add one row for a share that doesn't give a whole number of cases, and document in a comment how you would round it if the desk books whole appointments.

## 6 · Exit ticket

In two or three sentences: **Explain the difference between expected minutes and guaranteed wait time. Give the desk lead one observation that could improve the next estimate.** Save your answer to `submissions/lesson_143_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Fraction objects](https://docs.python.org/3.12/library/fractions.html#fractions.Fraction) in the `fractions` module. Find the constructor forms that take two integers and a string such as `"3/4"`, and the note on what happens when you build a `Fraction` from a float. Pairs with Sections 2 and 4.

**Coming up:** HW-051, staffing headroom, is due **{date:homework-HW-051}, 11:59 p.m. CT**; its `headroom` function builds on today's arithmetic and keeps a deficit visible. On {date:class-L144}, finish the pack with [Lesson 144: write a decision brief](class_144.html).

Python 3.12 · Fraction objects | https://docs.python.org/3.12/library/fractions.html#fractions.Fraction
