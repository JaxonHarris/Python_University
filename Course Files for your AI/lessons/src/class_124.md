---
format: deep
prereq: Lesson 123 (verifying the scope of a check), Lesson 009 (dictionaries, `.get()` and `in`) and Lesson 121 (projecting a minimal report).
recall-answer: The snapshot printed **`unchecked`**, because it is absent from `observed`: nobody supplied evidence for it. The primary printed **0**: it was checked and its empty set lists no target IDs. Defaulting both to an empty set would erase that difference.
recall-check: ["unchecked|not checked|no check|absent|missing|no evidence|not observed", "0|zero|none|empty|no (match|target|id)"]
---
**What you'll be able to do after this lesson**

- State the purpose of a router as one narrow decision: which public page to suggest.
- List decisions that stay with staff, such as accounts, holds and borrowing.
- Use `dict.get` with a default so every unsupported selection offers the desk.
- Evaluate a router against independently chosen expected destinations, not click counts.
- Explain why a simple baseline must be measured before any learned model is considered.

**Recall · 2 minutes** In Lesson 123, the scope was primary, cache and snapshot, and `observed` had entries only for primary (an empty set) and cache. What did the snapshot print, what did the primary print, and why do those two results mean different things?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: a narrow job

Meridian's director wants an AI assistant to reduce the queues at the help desk. Before anyone talks about models, the team has to agree on the job. Recall the difference between a task and a field needed for that task: a visitor who wants the opening hours needs a page, not a library card number.

So what is the smallest decision that would help someone find the opening hours? Today you'll define a routing task, exclude actions beyond its authority and choose evidence that would show whether it works.

## 1 · Draw the decision boundary

A **router** selects a destination. It does not answer the question itself. Start with a menu that points to two public information pages, hours and location. Its boundary is drawn on purpose:

- It has no access to accounts.
- It cannot place a hold.
- It cannot decide whether a visitor may borrow a book.
- The desk remains an option for everyone, whatever the router suggests.

A **baseline** is a simple approach against which you compare a proposed change. A fixed menu is cheap to inspect and easy to test: you can read every route it will ever produce. A learned classifier might handle more ways of asking a question, but it could also route an unfamiliar request to the wrong page with confidence. Measure both versions on the **same labeled cases** before you recommend a change.

**Predict.**

```quiz
Which of these decisions belongs inside the router's boundary?
* Which public page, hours or location, to suggest for a menu choice
- Whether a visitor may borrow a reference book
- Whether a hold can be placed on a waitlisted title
```

```quiz
Why keep the fixed menu even if a learned model is proposed later?
- A fixed menu can never send a visitor to the desk
* It is a baseline
- A learned model is not allowed to read menu choices
? Both versions are measured on the same labeled cases before any change.
```

## 2 · Give the menu a contract

Predict what happens to a request to change a reservation. Which line would have to change to support a new public topic?

```python
pages = {"hours": "H", "location": "L"}

def choose(selection):
    return pages.get(selection, "DESK")

for choice in ["hours", "renew", "location", ""]:
    print(choose(choice))
```

The known choices return page IDs, `H` and `L`. The unsupported action, `renew`, and the empty choice both return `DESK`, because `dict.get` returns its second argument when the key is missing. A new public topic needs only a new entry in the `pages` dictionary; `choose` itself never changes.

`DESK` is a label, not an action. It means the interface should offer a desk option. It sends no request and contacts no one. The lookup takes only the selection, so it needs no visitor history, no name and no account.

**Predict.**

```quiz
What does `choose("renew")` return?
- `"H"`, the first page in the dictionary
- `None`, because `renew` is not a key
* `"DESK"`, the default passed to `get`
```

```quiz
After `choose` returns `"DESK"`, what has happened?
* Nothing yet
- A staff member has been sent the visitor's request
- The visitor's reservation has been queued for a change
? The label tells the interface to offer the desk option.
```

## 3 · Diagnose a misleading count

Suppose a menu directs eight of ten cases to a page and two to the desk. Is that 80% success? You cannot tell. Those counts say where visitors were sent, not whether they reached the **right** page.

Fix the measurement first. Give each case an **expected destination** that someone chose independently, before running the router. Then sort every result into one of three bins: right page, wrong page, desk offer. A wrong page is a confident mistake: the visitor leaves with bad information. A desk offer is slower, but it is honest.

Now consider a team that counts every desk referral as a failure. The easiest way to improve that number is to stop offering the desk and guess a page instead. The count goes up while visitors get worse answers.

**Predict.**

```quiz
A router sends 8 of 10 cases to a page. What else must you know to judge it?
- How fast the page loaded for each visitor
* How many of those 8 matched an independently chosen expected destination
- How many pages the library website has in total
```

## 4 · Worked example: a baseline and a guesser

Here are two routers measured on the same six labeled cases. `choose` offers the desk for anything unknown. `guess` sends anything unknown to the hours page. Predict both lines, then press **Show example output**.

```runbox
# Worked example: same labeled cases, two routers
pages = {"hours": "H", "location": "L"}

def choose(selection):
    return pages.get(selection, "DESK")

def guess(selection):
    return pages.get(selection, "H")

cases = [("hours", "H"), ("location", "L"), ("renew", "DESK"),
         ("", "DESK"), ("hours", "H"), ("parking", "L")]

for router in [choose, guess]:
    right = wrong = desk = 0
    for selection, expected in cases:
        result = router(selection)
        if result == "DESK":
            desk += 1
        elif result == expected:
            right += 1
        else:
            wrong += 1
    print(router.__name__, "right", right, "wrong", wrong, "desk", desk)
```

```output
choose right 3 wrong 0 desk 3
guess right 3 wrong 3 desk 0
```

Both routers get the same three cases right. If you only counted desk referrals as failures, `guess` would look better: zero referrals. The labeled cases show the cost. It sent a renewal, a blank and a parking question to the hours page, three confident wrong routes. Notice too that `choose` offered the desk for `parking`, whose expected page was `L`: a missed route that a future table entry might fix, after an owner approves it.

Now add `("events", "DESK")` to `cases` and predict both lines before you run it.

## 5 · The routing boundary on one card

**Predict.**

```quiz
Which measurement could reward a router for guessing?
- Counting wrong pages separately from desk offers
- Comparing two routers on the same labeled cases
* Treating every desk referral as a failure
```

| Idea | What it means for the router |
|---|---|
| purpose | suggest a public page for a menu choice, nothing more |
| staff decisions | accounts, holds and borrowing never go through the router |
| `pages.get(selection, "DESK")` | unknown or empty choices fall back to the desk option |
| `DESK` | a label that offers the desk; it contacts no one |
| baseline | a simple router every proposal is measured against |
| expected destination | chosen independently, so right, wrong and desk can be counted |

The rule for the day: **give the router one narrow job, send everything outside it to the desk option, and judge it on labeled cases with wrong pages counted apart from desk offers.**

**Independent practice** Write tests for both page IDs, a blank and an account question such as `"my fines"`. Then add a public events page on paper only. List the owner who should approve that destination, the new test you would write and one case that must still go to the desk. Finally, describe a way to count outcomes, such as a tally of right, wrong and desk, without keeping any visitor text.

## 6 · Exit ticket

In two or three sentences: **Write a one-sentence purpose for the router, name one decision it must leave to staff and describe one comparison you would require before adopting a learned model.** Save your answer to `submissions/lesson_124_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 5 minutes): the entry for [`dict.get`](https://docs.python.org/3.12/library/stdtypes.html#dict.get) in the mapping types section. Find what `get` returns when the key is missing and no default is given. Pairs with Sections 2 and 4.

**Coming up:** HW-045, normalize a menu choice, is due **{date:homework-HW-045}, 11:59 p.m. CT**. On {date:class-L125}, continue with [Lesson 125: build a repeatable baseline](class_125.html), where typed phrases replace exact menu keys.

Python 3.12 · Dictionary get | https://docs.python.org/3.12/library/stdtypes.html#dict.get
