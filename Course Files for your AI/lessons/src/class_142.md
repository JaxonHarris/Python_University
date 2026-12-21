---
format: deep
prereq: Lesson 141 (checking evidence before a decision), Lesson 140 (connecting risks to controls) and Lesson 139 (defining the governed system).
recall-answer: The rule gave **stop**, because the export check **failed** for release B; the review result belonged to release A, so it was also an evidence gap. Even when every mandatory check passes, the rule only sends the file to **human review**: the **director** still decides, and can decline because of impact, staffing or uncertainty the tests don't cover.
recall-check: ["stop|fail", "director|human|review|decide|decline"]
---
**What you'll be able to do after this lesson**

- Sort costs into one-time setup, recurring weekly and per-request charges.
- Compare two options over the same period and the same workload.
- Find the first week in which one option becomes strictly cheaper.
- Explain why a cost both options share cancels from their difference.
- Write a reusable total that handles uneven demand and a zero-request week.

**Recall · 2 minutes** In Lesson 141, the export check failed for release B and the review result applied only to release A. What outcome did Meridian's rule give? If every mandatory check had passed for B, who would still make the decision?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: cheaper for how long?

Meridian Library is weighing a new design for its FAQ service. The candidate costs fewer units per lookup than the current service, but it needs a one-time setup review before it can start. In Lesson 141, a passing control check sent the file to the director instead of approving anything. The director will now ask a plain question: is the candidate actually cheaper?

The honest answer is "it depends on how long you look." A large setup charge makes the candidate expensive at first, and the smaller per-lookup cost wins it back slowly. Today you'll compare both options over the same period and the same workload, and find the week where the cheaper option changes.

## 1 · State what the numbers mean

Meridian compares the two designs in invented **resource units**. These are synthetic assumptions for a planning exercise, not a real budget. Each charge has a shape:

- A **one-time setup** cost is counted once, at the start of the period.
- A **recurring** cost applies every week, whether or not anyone uses the service.
- A **per-request** cost scales with volume: twice the lookups, twice the charge.

Keep staff time and visitor impact in their own columns. Resource units, staff minutes and a visitor's wasted trip are different quantities, and you can't add them unless the director supplies a conversion you can defend.

Compare like with like. Use the same workload for both options, and include the existing service as a **baseline**, so the comparison shows what would change under the candidate and what stays the same. A cost that both options pay equally still belongs in each total, but it **cancels** from their difference.

**Predict.**

```quiz
A trial costs 90 units to set up and 10 units per week. What does it cost over four weeks, before any per-request charges?
- 400 units: setup and monitoring both repeat every week
* 130 units: setup once, plus four weekly charges of 10
- 100 units: setup plus one weekly charge
```

```quiz
Both options pay the same 20 units of monitoring every week. What does that charge do to the difference between their totals?
- It doubles the difference
- It flips which option is cheaper
* Nothing: it appears on both sides and cancels
```

## 2 · Compare two horizons

At 100 lookups a week, the baseline costs three units per lookup. The candidate costs two units per lookup, plus a one-time setup of 300. Both need 20 units per week for monitoring. Before you read the output, predict the first week in which the candidate's **cumulative** cost is strictly lower.

```python
for weeks in (1, 3, 4):
    volume = 100 * weeks
    baseline = sum([3 * volume, 20 * weeks])
    candidate = sum([300, 2 * volume, 20 * weeks])
    print(weeks, baseline, candidate, baseline - candidate)
```

The loop prints `1 320 520 -200`, then `3 960 960 0`, then `4 1280 1180 100`. After one week the baseline leads by 200 units. At three weeks the options tie. By four weeks the candidate saves 100 units, under these assumptions.

You can see why without the loop. Each week the candidate saves one unit on each of 100 lookups, so it earns back 100 units a week against a 300-unit setup. That takes exactly three weeks to break even, so week four is the first week it is strictly cheaper. The equal monitoring charge, 20 a week, sits on both sides and never changes the last column.

**Predict.**

```quiz
What does the loop print for week 2, which it skips?
- `2 640 640 0`
* `2 640 740 -100`
- `2 600 700 -100`
```

```quiz
Suppose the setup were 400 units instead of 300. In which week would the candidate first be strictly cheaper?
- Week 4
- Week 3
* Week 5
```

## 3 · Diagnose: two horizon mistakes

A colleague's spreadsheet repeats the setup charge in every week's row. Over four weeks, the candidate then shows `300 * 4 + 800 + 80`, which is 2,080 units against the baseline's 1,280, and the candidate looks hopeless. The setup review happens once, so counting it every week changes the recommendation for the wrong reason.

A second mistake is comparing different workloads. If the candidate's figures came from a quiet month and the baseline's from a busy one, the candidate could look cheaper just because it did less work. Fix the volume first, then compare.

Now test the horizon. Keep four weeks but **halve** the weekly volume to 50 lookups, and recompute both totals. Then keep 100 lookups a week and add 30 units of weekly monitoring to the **candidate only**. Record the exact assumption behind each comparison, and note which change flips the recommendation.

**Predict.**

```quiz
At 50 lookups a week for four weeks, what is `baseline - candidate`?
* -100: the baseline is 680 units and the candidate is 780
- 100: the candidate is still cheaper
- 0: the options tie
```

```quiz
At 100 lookups a week, the candidate alone needs 30 more units of monitoring each week. Which option is cheaper over four weeks?
- The candidate, by 100 units
- They tie at 1,280 units
* The baseline, by 20 units: 1,280 against 1,300
```

## 4 · Worked example: one total for any period

The loop in Section 2 assumed the same volume every week. Real demand is uneven, so this version takes a **list** of weekly request counts. `len(volumes)` counts the weeks for the recurring charge, and `sum(volumes)` adds up the requests. An empty planning period is rejected instead of quietly costing zero. Predict all five lines, then press **Show example output**.

```runbox
# Worked example: one total function, three demand patterns
def total(volumes, setup, weekly, rate):
    if not volumes:
        raise ValueError("planning period is empty")
    return setup + weekly * len(volumes) + rate * sum(volumes)

plans = {
    "steady": [100, 100, 100, 100],
    "uneven": [40, 160, 0, 200],
    "half": [50, 50, 50, 50],
}
for name, volumes in plans.items():
    baseline = total(volumes, 0, 20, 3)
    candidate = total(volumes, 300, 20, 2)
    print(name, sum(volumes), baseline, candidate, baseline - candidate)
print("quiet week", total([0], 0, 20, 3))
try:
    total([], 0, 20, 3)
except ValueError as err:
    print("rejected:", err)
```

```output
steady 400 1280 1180 100
uneven 400 1280 1180 100
half 200 680 780 -100
quiet week 20
rejected: planning period is empty
```

The steady and uneven plans give identical totals, because both add up to 400 requests over four weeks and this cost model only looks at the total volume. The half plan reverses the recommendation: the 300-unit setup is never earned back. A week with zero requests still costs 20 units, because someone still has to monitor the service. The empty list fails loudly, since a comparison over no weeks says nothing.

Now change the uneven plan's last week from 200 to 300, and predict the new difference before you run it.

## 5 · Cost horizons on one card

**Predict.**

```quiz
Why must both options be compared at the same request volume?
- Because `sum` only accepts lists of the same length
* Because a service can look cheaper simply because it handled less work
- Because per-request costs cancel at equal volumes
```

| Charge | How it enters a total | Example today |
|---|---|---|
| one-time setup | once, at the start | candidate review, 300 units |
| recurring weekly | once per week, even with no requests | monitoring, 20 units |
| per request | rate times the number of requests | 3 or 2 units per lookup |
| shared by both options | in each total, but cancels from the difference | equal monitoring |

The rule for the day: **name the period and the workload before you call anything cheaper. Count setup once, and keep units, staff minutes and visitor impact in separate columns.**

**Independent practice** Write a function that accepts a list of weekly request counts, a setup charge, a recurring weekly charge and a per-request rate, and returns the total for a nonempty planning period. Test a week with zero requests, and test uneven demand across weeks against a steady plan with the same total. Explain in a comment why a zero-volume week might still incur monitoring work.

## 6 · Exit ticket

In two or three sentences: **State the comparison period, the workload and the point where the two options tie. Name one consequence that this cost model leaves out.** Save your answer to `submissions/lesson_142_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): the entry for [`sum`](https://docs.python.org/3.12/library/functions.html#sum) in the built-in functions. Read what the optional `start` value does, and what `sum` returns for an empty list. Then decide why today's `total` rejects an empty period instead of relying on that result. Pairs with Sections 2 and 4.

**Coming up:** HW-051, staffing headroom, is due **{date:homework-HW-051}, 11:59 p.m. CT**. On {date:class-L143}, continue with [Lesson 143: test a staffing assumption](class_143.html), where the candidate's savings meet the desk's available minutes.

Python 3.12 · sum | https://docs.python.org/3.12/library/functions.html#sum
