---
format: deep
prereq: Lesson 126 (abstain and offer a next step), Lesson 133 (compare outcomes by channel) and Lesson 135 (investigate a change over time).
recall-answer: The pooled referral rate rose from **16 percent** (8 kiosk + 8 web offers out of 100) to **34 percent** (32 + 2 out of 100), even though neither channel's rate moved. The **traffic mix** changed: more requests came through the kiosk, which refers more often, so the pooled rate gives the kiosk more weight.
recall-check: ["16", "34", "kiosk|mix|share|volume|traffic|weight|more requests|channel"]
---
**What you'll be able to do after this lesson**

- Explain why a DESK offer or a waiting period is not, by itself, evidence that anyone reviewed a route.
- Say what a desk reviewer may change, what is reserved for the service lead, and what needs separate testing and approval.
- Record a reviewer's decision as a new named tuple while the original record keeps the first route.
- Redesign a review screen so the reviewer can challenge the router instead of just confirming it.
- Write a case check that keeps a pending decision distinct from a confirmation.

**Recall · 2 minutes** In Lesson 135, kiosk requests were referred to the desk 40 percent of the time and web requests 10 percent of the time. One week had 20 kiosk and 80 web requests, the next had 80 kiosk and 20 web. What were the two pooled referral rates, and why did the pooled rate change?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: who can change the answer?

A visitor asks where the Bay branch is and gets the hours page, H, instead of the location page, L. Beside every route, including automatic ones, Meridian Library shows a DESK option that offers staff assistance. Recall from Lesson 126 what that option actually does: it offers help. It doesn't check or change anything on its own.

Some teams add a five-second pause before an automatic page appears, and call that a review. Would a pause have fixed the Bay visitor's route? Nobody looked at the case during those five seconds, so nothing about the decision changed. Today you'll specify **who** can intervene, **what evidence** they need and **which decision** they can change.

## 1 · Give the reviewer a real choice

A review process needs a visible way to request help. Meridian offers that option beside every route. A visitor can decline it. Accepting review puts a case into a **queue**. A queued case only means that a request is waiting: it doesn't confirm that anyone has examined the issue.

Authority comes in three levels in this exercise:

- A **desk reviewer** can inspect the visitor's selected topic and the current public directory. They may confirm H, redirect to L, or escalate to the service lead when the evidence conflicts.
- The **service lead** resolves escalated cases, such as two public notices that disagree.
- A change to the **routing rules** affects every future visitor, so it requires separate testing and approval. A reviewer changes this case, not the router.

**Predict.**

```quiz
A visitor accepted review two minutes ago and the case is in the queue. What does that establish?
- A reviewer has confirmed the route
- The routing rule will be changed
* A request is waiting
? Nobody has examined the case yet.
```

```quiz
A desk reviewer finds that "where is Bay" should go to L, not H. What may they change?
* This case's final page, from H to L
- The routing rule, so future visitors get L
- Nothing: only the service lead may change a route
```

## 2 · Preserve the first choice

The following fictional decision was supplied by a reviewer. Predict which route remains on the original record after a corrected record is made, and predict both printed lines.

```python
from collections import namedtuple

Review = namedtuple("Review", "case original final reason")
pending = Review("C7", "H", None, None)
checked = pending._replace(final="L", reason="topic_mismatch")
print(pending.original, pending.final)
print(checked.original, checked.final, checked.reason)
```

The first line prints `H None`: the original record still has no final decision. The second prints `H L topic_mismatch`. A named tuple is immutable, so `_replace` doesn't edit `pending`. It **returns a new value** with the fields you name changed and every other field copied. The corrected record keeps H as `original`, adds L as `final` and gives a short reason.

Keeping the first route matters. It lets staff compare the router's choice with the reviewed outcome, and it helps reproduce the original mistake later. The case token `C7` connects the two records without storing anything the visitor typed. One limit stays: this example records a **supplied** judgment. Nothing in the data structure proves that the reviewer had adequate evidence.

**Predict.**

```quiz
After the `_replace` call, what is `pending.final`?
- `"L"`, because `_replace` changed it
* `None`, because `_replace` returned a new record
- An `AttributeError`
```

```quiz
Why is it useful that `checked.original` is still `H`?
- It hides the router's mistake from the visitor
- It makes the record shorter
* It lets staff compare the router's choice with the reviewed outcome and reproduce the mistake
```

## 3 · Test the review design

Suppose the reviewer's screen shows only the router's recommendation and a button marked **Confirm**. List two changes that would let them challenge it. One strong design shows the visitor's selected topic and the independent directory entry **before** revealing the automated choice, so the reviewer forms a view from the evidence first. A second button, **Redirect**, and a third, **Escalate**, give them a real choice.

Now decide what happens if the directory itself is out of date, or two current notices disagree about Bay. The reviewer shouldn't pick one at random. The evidence can't support a single confident answer, so the case goes to the designated lead.

**Predict.**

```quiz
Two current public notices give different addresses for Bay. What should the desk reviewer do?
* Escalate to the service lead
- Confirm the router's page, since it was chosen automatically
- Pick the newer-looking notice and redirect
```

```quiz
Why show the selected topic and directory entry before the router's choice?
- It makes the screen load faster
* The reviewer judges the evidence before seeing a suggestion that could anchor them
- The router's choice is never needed
```

## 4 · Worked example: who may change this case

Here the desk reviewer's allowed actions are written down as a set. `act` returns a new record and a note, and refuses any action outside the set. Predict all six lines, then press **Show example output**.

```runbox
# Worked example: who may change this case
from collections import namedtuple

Review = namedtuple("Review", "case original final reason")
ALLOWED = {"desk": {"confirm", "redirect", "escalate"}}

def act(review, role, action, page=None):
    if action not in ALLOWED.get(role, set()):
        return review, "refused"
    if action == "confirm":
        return review._replace(final=review.original, reason="match"), "ok"
    if action == "redirect":
        return review._replace(final=page, reason="topic_mismatch"), "ok"
    return review._replace(reason="conflict"), "ok"

pending = Review("C7", "H", None, None)
steps = [("desk", "confirm", None), ("desk", "redirect", "L"),
         ("desk", "escalate", None), ("desk", "change_rule", None)]
for role, action, page in steps:
    record, note = act(pending, role, action, page)
    print(action, record.final, record.reason, note)
print(pending)
try:
    pending.final = "L"
except AttributeError:
    print("records are read-only")
```

```output
confirm H match ok
redirect L topic_mismatch ok
escalate None conflict ok
change_rule None None refused
Review(case='C7', original='H', final=None, reason=None)
records are read-only
```

Each action starts from the same `pending` record, so the four results don't affect one another. Escalation leaves `final` as `None`: the case is still unresolved, and the reason `conflict` tells the lead why. `change_rule` is refused because rule changes need separate testing and approval, not a desk click. The last two lines show that `pending` was never edited, and that assigning to a field of a named tuple raises `AttributeError`.

Now add a `"lead"` entry to `ALLOWED` with `{"confirm", "redirect"}`, and predict what `act(pending, "lead", "change_rule")` returns.

## 5 · Human review on one card

**Predict.**

```quiz
Does a five-second wait before an automatic page establish that someone reviewed it?
- Yes, if no visitor complains during the wait
- Yes, because the page could have been changed
* No: elapsed time is not evidence that anyone examined or changed the decision
```

| Item | What it means at Meridian |
|---|---|
| DESK option | an offer of help, shown beside every route |
| queued case | a review request is waiting; nobody has examined it yet |
| desk reviewer | may confirm, redirect between H and L, or escalate |
| service lead | resolves escalated conflicts in the evidence |
| routing rule change | separate testing and approval, never a single case |
| `_replace` | returns a new record; the original keeps the first route |

The rule for the day: **review means a named person with real evidence and a real choice. Record their decision as a new record and keep the first route.**

**Independent practice** Write a function that accepts an original page and a proposed final page and returns whether the page changed. Reject values outside H and L with `ValueError`. Keep a pending decision, `None`, distinct from a confirmation: return `"pending"` rather than `False`. Test an unchanged H, a correction to L and a missing final decision. Then draft one plain sentence that explains the correction to the visitor.

## 6 · Exit ticket

In two or three sentences: **Name one action a desk reviewer can take, one action reserved for the service lead and one piece of evidence worth retaining for a challenge.** Save your answer to `submissions/lesson_136_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Named tuples](https://docs.python.org/3.12/library/collections.html#collections.namedtuple) in the `collections` documentation. Find `_replace` and check that it returns a new instance. Pairs with Sections 2 and 4.

**Coming up:** HW-049, a review disposition function, is due **{date:homework-HW-049}, 11:59 p.m. CT**; it builds on today's practice. On {date:class-L137}, continue with [Lesson 137: trace a contested decision](class_137.html).

Python 3.12 · Named tuples | https://docs.python.org/3.12/library/collections.html#collections.namedtuple
