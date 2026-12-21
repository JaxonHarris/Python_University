---
format: deep
prereq: Lesson 124 (defining the routing boundary), Lesson 010 (`.strip()` and `.split()`) and Lesson 009 (dictionaries, `.get()` and `in`).
recall-answer: `pages.get(selection, "DESK")` returns its **default**, `DESK`, because `renew` is not a key in `pages`. Changing a reservation is outside the router's authority, so the label only offers the **desk** option; it contacts no one.
recall-check: ["get|default|not (a )?key|not in|missing|unsupported|no (page|entry|key)|authority", "desk"]
---
**What you'll be able to do after this lesson**

- Normalize a phrase with `casefold`, `split` and a single-space `join`, and say what each step does.
- Predict which inputs reach the same key and which still fall back to the desk.
- Explain why exact matching avoids misleading prefixes such as `find users`.
- Apply the same normalization to the approved phrases and to incoming text.
- Detect two approved phrases that collapse to one key with different destinations.

**Recall · 2 minutes** In Lesson 124, why did `choose("renew")` return `DESK`, and what does that label do?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: how many ways to ask?

Lesson 124's menu compared exact keys. Now Meridian wants visitors to type a short phrase instead of picking from a list. Would you expect `opening hours` and `OPENING   HOURS` to have different destinations? No visitor would. A computer comparing strings character by character would.

Today you'll normalize a phrase, compare it with a small approved vocabulary and test what remains unmatched. The result is still a **baseline**: a repeatable rule that anyone can read and test, and that a later proposal must beat.

## 1 · Specify every transformation

A **deterministic** rule gives the same result for the same input and configuration. Today's rule has three steps, and each one has a precise job:

- `casefold()` prepares text for case-insensitive matching. It is stronger than `lower()`: `"Straße".casefold()` is `"strasse"`.
- `split()` with **no argument** separates runs of whitespace (spaces, tabs, newlines) and omits empty pieces, including those at the ends.
- `" ".join(...)` puts exactly one space between the pieces that remain.

None of these steps translates the request or works out its meaning. Punctuation stays exactly where it was.

Use the **same** normalization for the approved phrases and for the incoming examples. If the table keeps a raw `"Opening Hours"` while visitors are normalized to `"opening hours"`, the match can never happen. And if two approved phrases collapse to the same key with different destinations, resolve the conflict before using the table. An ordinary dictionary assignment would silently replace the earlier value.

**Predict.**

```quiz
What does `" ".join("   ".split())` produce?
- A single space, `" "`
- A `ValueError`, because there is nothing to join
* An empty string, `""`
```

```quiz
What does `" ".join("BRANCH\tMap".casefold().split())` produce?
* `"branch map"`
- `"BRANCH Map"`
- `"branch\tmap"`
```

## 2 · Try the edge cases

Predict which inputs produce exactly the same normalized string. Inspect punctuation and the extra word carefully.

```python
def normalize(text):
    return " ".join(text.casefold().split())

routes = {"opening hours": "H", "find us": "L"}
for text in [" Opening   HOURS ", "opening hours?", "find us", "find users"]:
    print(routes.get(normalize(text), "DESK"))
```

The first phrase matches `H`: case and extra spaces disappear. The question mark stays attached to `hours`, so `opening hours?` is a different key and falls back to `DESK`. The third matches `L`. The last phrase begins with the same characters as `find us`, but it refers to a different task. A rule that matched by prefix, such as `startswith`, would send it to the location page. Exact matching avoids this misleading prefix.

**Predict.**

```quiz
Which input reaches the key `"opening hours"`?
- `"opening hours?"`
* `"\tOpening HOURS\n"`
- `"opening-hours"`
```

```quiz
Why does `find users` go to the desk instead of the location page?
- `casefold` removes the letters after `us`
- `split` treats `users` as two words
* The whole normalized phrase is compared, and `find users` is not a key
```

## 3 · Diagnose a silent collision

Suppose the approved list holds two entries written by different staff: `("Opening Hours", "H")` and `("opening  hours", "L")`. Build a table with a plain loop, `table[normalize(phrase)] = page`, and predict the result before you trace it.

Both phrases normalize to `"opening hours"`. The first assignment stores `H`. The second assignment **replaces** it with `L`, and nothing complains. The table ends as `{"opening hours": "L"}`, and the disagreement between the two staff members has disappeared.

The fix is to check before storing. If the normalized key is already present **with a different page**, raise `ValueError` and name the key. If it is present with the same page, the two spellings agree, and there is nothing to resolve. An empty key, such as one from an all-whitespace phrase, should be rejected too: no visitor phrase should match it on purpose.

**Predict.**

```quiz
Two approved phrases normalize to the same key and point to different pages. What should the table builder do?
* Raise `ValueError` so an owner resolves the conflict
- Keep the later page, since it is the most recent edit
- Keep both pages and choose one at random
```

## 4 · Worked example: compare two policies

A colleague suggests stripping a single trailing question mark after normalization, so that `opening hours?` matches. Before changing anything, write down what you **intend** for a lone `?`, for two question marks and for a space before the mark. Then predict each line, and press **Show example output**. Each line shows the stripped key, the result without stripping and the result with it.

```runbox
# Worked example: the same inputs under two policies
def normalize(text):
    return " ".join(text.casefold().split())

def strip_mark(text):
    key = normalize(text)
    if key.endswith("?"):
        key = key[:-1]
    return key

routes = {"opening hours": "H", "find us": "L"}
for text in ["opening hours?", "opening hours??", "?", "opening hours ?", "Find US"]:
    plain = routes.get(normalize(text), "DESK")
    stripped = routes.get(strip_mark(text), "DESK")
    print(repr(strip_mark(text)), plain, stripped)
```

```output
'opening hours' DESK H
'opening hours?' DESK DESK
'' DESK DESK
'opening hours ' DESK DESK
'find us' L L
```

The new policy gains one match. Two question marks lose only one, and a lone `?` becomes an empty key, which still goes to the desk here. The space before the mark is the surprise: normalization ran **first**, so removing `?` leaves a trailing space that no key has. More matches can help visitors, but every new transformation can also merge inputs that used to be distinct. Decide the treatment on paper, then test it.

Now add `"find us?"` to the list and predict its line before you run it.

## 5 · Normalization on one card

**Predict.**

```quiz
A new rule matches more phrases than the old one. What does that show on its own?
- That the new rule routes visitors better
* Nothing yet
- That the old rule had a bug
? The extra matches must be checked against expected destinations.
```

| Step | What it does | What it leaves alone |
|---|---|---|
| `text.casefold()` | removes case differences | punctuation and spacing |
| `.split()` | separates on runs of whitespace, drops empty pieces | the characters inside each piece |
| `" ".join(pieces)` | puts one space between pieces | the order of the pieces |
| `routes.get(key, "DESK")` | matches the whole key or offers the desk | prefixes such as `find users` |
| conflict check | rejects one key with two pages | agreeing spellings of one page |

The rule for the day: **normalize both sides of the lookup the same way, match whole phrases only, and refuse to build a table in which one key points to two pages.**

**Independent practice** Write a function that takes a list of `(phrase, page)` pairs and builds a normalized lookup table. Reject an empty key, and raise `ValueError` if a normalized key already points elsewhere. Test two spellings of the same phrase with the same page, then with different pages. Check afterward that the original list is unchanged.

## 6 · Exit ticket

In two or three sentences: **Name one useful normalization and a case it still misses. Explain why a higher match count alone does not establish better routing.** Save your answer to `submissions/lesson_125_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 5 minutes): the entry for [`str.casefold`](https://docs.python.org/3.12/library/stdtypes.html#str.casefold) in the string methods. Find the German example and how it differs from `lower()`. Then read the entry for `str.split` just below it, and the difference between `split()` and `split(" ")`. Pairs with Sections 1 and 2.

**Coming up:** HW-045, normalize a menu choice, is due **{date:homework-HW-045}, 11:59 p.m. CT**; its `menu` function uses exactly today's three steps. On {date:class-L126}, finish the pack with [Lesson 126: abstain and offer a next step](class_126.html).

Python 3.12 · String casefolding | https://docs.python.org/3.12/library/stdtypes.html#str.casefold
