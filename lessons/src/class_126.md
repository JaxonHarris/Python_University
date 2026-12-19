---
format: deep
prereq: Lesson 125 (normalizing phrases and conflict checks), Lesson 124 (defining the routing boundary) and Lesson 015 (sets).
recall-answer: Both phrases normalize to the same key, so the table ends with **one** entry, `"opening hours": "L"`. The second assignment silently **replaced** `H`, which hides the conflict between the two approved phrases. The builder should raise `ValueError` instead so an owner resolves it.
recall-check: ["one|single|1|\\bL\\b|replac|overwr|last|later", "conflict|hid|silent|valueerror|disagree|lost|two (different )?pages"]
---
**What you'll be able to do after this lesson**

- Define abstention and list the three situations in which the router offers the desk.
- Use set difference to find unsupported tags before any partial match is trusted.
- Use a set of destinations to tell repeated or agreeing choices from conflicting ones.
- Write a fallback message that offers the desk without claiming anyone was contacted.
- Explain why zero automatic errors is an incomplete measure of a router.

**Recall · 2 minutes** In Lesson 125, two approved phrases, `"Opening Hours"` for `H` and `"opening  hours"` for `L`, were stored with plain assignment after normalization. What did the table end up holding, and why is that a problem?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: two plausible answers

A visitor selects both **opening times** and **directions**. Which page should win? Any choice the router makes would be a guess, and Lesson 124 showed what guessing does to visitors.

Lesson 125 refused to let one table entry quietly overwrite another. Today you'll apply the same honesty to a single request: implement **abstention**, measure the referral workload it creates and describe the next step to the visitor accurately.

## 1 · Make uncertainty visible

**Abstention** means declining to choose an automatic destination. The router offers the desk when:

- there are no supported topics at all, such as an empty selection;
- the input includes an unsupported choice, even alongside a known one;
- more than one distinct destination remains.

Repeating one choice does not create a second destination, and two aliases for the same page agree. That is exactly what a **set** captures: it keeps each destination once. Counting how many words matched cannot tell you the probability that a route is correct, so the rule doesn't pretend to.

This example uses selected menu tags. A free-text question would need a separate interpretation step, with its own tests. And even after a successful match, keep an explicit desk option on the page, so a visitor can correct a mistaken route.

**Predict.**

```quiz
How many distinct destinations does `{routes[t] for t in ["open", "hours"]}` hold when both tags map to `"H"`?
- Two, one for each tag
* One: the set keeps `"H"` once
- Zero, because the tags conflict
```

```quiz
Which selection should be routed automatically?
- `["map", "hours"]`
- `["open", "renew"]`
* `["map", "map"]`
```

## 2 · Compare distinct destinations

Predict the result for two different tags pointing to the same page. Trace an empty input through the length check.

```python
routes = {"open": "H", "hours": "H", "map": "L"}

def decide(tags):
    if set(tags) - routes.keys():
        return "DESK"
    choices = {routes[tag] for tag in tags}
    if len(choices) == 1:
        return next(iter(choices))
    return "DESK"

for tags in [[], ["open", "hours"], ["map", "hours"], ["open", "renew"]]:
    print(decide(tags))
```

An empty selection goes to the desk option: the difference is empty, but so is `choices`, and its length is 0, not 1. `open` and `hours` agree on `H`. A location and hours together need clarification, so the result is `DESK`. The unsupported renewal forces a referral even though `open` is recognized.

The order of the checks matters. `set(tags) - routes.keys()` collects every tag the table doesn't know, and a non-empty set is truthy. Checking for unknown tags **first** prevents a partial match from hiding unsupported work: without it, `["open", "renew"]` could look like a clean hours request.

**Predict.**

```quiz
What is `set(["open", "renew"]) - routes.keys()`?
* `{"renew"}`
- `{"open"}`
- An empty set, because `open` is known
```

```quiz
What does `decide([])` return, and why?
- `"H"`, the first page in the table
- It raises `StopIteration` from `next`
* `"DESK"`, because the set of choices has length 0
```

## 3 · Diagnose a dishonest handoff

`DESK` is still only a label. A fallback message such as "A librarian has been notified and will contact you" would be false: no one was notified, and the visitor might wait for a call that never comes. The message must tell the visitor **how to choose** the desk option, and promise nothing more.

Now think about the people at the desk. If an interface offers 40 referrals in an hour and half are accepted, 20 requests arrive at the desk. Against a capacity of 15 per hour, that is 5 more than the desk can handle, and this assumes no other demand: visitors walking up, phone calls and existing queues all add to it. **Offers** are not the same as **workload**: acceptance rate and time per contact decide the real load.

**Predict.**

```quiz
Which fallback message is honest?
- A staff member has your question and will reply shortly.
* Please choose the library desk option for help with this question.
- Your request has been forwarded to the right department.
```

## 4 · Worked example: explain each abstention

This version returns a reason alongside each result, so a reviewer can see **why** the router abstained. It then works out the desk arithmetic from Section 3. Predict all six lines, then press **Show example output**.

```runbox
# Worked example: a result and a reason for each selection
routes = {"open": "H", "hours": "H", "map": "L"}

def explain(tags):
    unknown = set(tags) - routes.keys()
    if unknown:
        return "DESK", "unsupported " + ",".join(sorted(unknown))
    choices = {routes[tag] for tag in tags}
    if len(choices) != 1:
        return "DESK", f"{len(choices)} destinations"
    return choices.pop(), "one destination"

for tags in [["map", "map"], ["hours", "open", "map"], ["renew", "pay"], [], ["open"]]:
    print(tags, *explain(tags))

offers = 40
arrivals = offers // 2
print("desk arrivals", arrivals, "capacity", 15, "over by", arrivals - 15)
```

```output
['map', 'map'] L one destination
['hours', 'open', 'map'] DESK 2 destinations
['renew', 'pay'] DESK unsupported pay,renew
[] DESK 0 destinations
['open'] H one destination
desk arrivals 20 capacity 15 over by 5
```

The repeated `map` routes automatically, and the empty list reports **0** destinations rather than crashing. `sorted` makes the unsupported reason the same on every run, which keeps the rule deterministic and its tests stable. The reasons name tags, never visitor text, so they are safe to count in a summary. The last line is the warning: a careful router can still overload the desk.

Now add `["open", "renew"]` to the list and predict its line before you run it.

## 5 · Abstention on one card

**Predict.**

```quiz
A router abstains on every case and makes zero automatic errors. What else must be reported?
- Nothing: zero errors means the router is safe and useful
- Only the number of tags in the table
* Its coverage and the number of desk referrals it creates
```

| Situation | Example tags | Result |
|---|---|---|
| nothing supported | `[]` | `DESK` |
| an unsupported tag | `["open", "renew"]` | `DESK` |
| two destinations | `["map", "hours"]` | `DESK` |
| aliases that agree | `["open", "hours"]` | `H` |
| a repeated choice | `["map", "map"]` | `L` |

The rule for the day: **route only when every tag is known and exactly one destination remains; otherwise offer the desk honestly, and report coverage and referrals next to errors.**

**Independent practice** Write a function that takes `(expected, actual)` route pairs and counts automatic choices, incorrect automatic choices and desk offers. Include an example where the expected destination is `DESK` but a page is chosen. Then test a router that always abstains, and explain why its zero automatic errors are an incomplete success metric.

## 6 · Exit ticket

In two or three sentences: **Give one ambiguous selection and one unsupported selection. Write a message for either case that offers a way forward without promising a response.** Save your answer to `submissions/lesson_126_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Set types, set and frozenset](https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset) in the built-in types. Find the operator form of `difference`, and the note on why the method forms accept any iterable while the operators need sets. Pairs with Sections 1 and 2.

**Coming up:** HW-045, normalize a menu choice, is due **{date:homework-HW-045}, 11:59 p.m. CT**. The Pack 42 lab, a Meridian FAQ routing baseline with an evaluation of the rule against always offering the desk, and the Pack 42 quiz are on **{date:lab-Week-42}**. Before the lab, be ready to explain the cost of a confident wrong route and the cost of too many referrals. Pack 43 starts on {date:class-L127} with [Lesson 127: retrieve candidate sources](../week_43/class_127.html).

Python 3.12 · Set operations | https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset
