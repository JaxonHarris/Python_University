# HW-045
## Clean the text and look it up
Labels: common
`split()` without a separator cuts at any whitespace and drops empty pieces. Joining the pieces with one space cleans the edges and the gaps at the same time. The dictionary holds the full phrases, so longer texts do not match. `.get` has the answer for everything else.
```python
def menu(text):
    phrase = " ".join(text.casefold().split())
    return {"opening hours": "H", "branch map": "L"}.get(phrase, "DESK")
```
## Compare lists of words
After `split()`, the spaces are gone, so there is nothing left to clean. You can compare the list of words directly. The two `if` lines read like the instructions. With many phrases, you would soon prefer a dictionary.
```python
def menu(text):
    words = text.casefold().split()
    if words == ["opening", "hours"]:
        return "H"
    if words == ["branch", "map"]:
        return "L"
    return "DESK"
```
## Replace the gaps with a pattern
`\s+` means one or more whitespace characters, and `re.sub` replaces each of these gaps with a single space. `strip` cleans the two ends first. A pattern is more than you need here. It is useful when only some characters should be cleaned, for example tabs but not line breaks.
```python
import re

PAGES = {"opening hours": "H", "branch map": "L"}


def menu(text):
    phrase = re.sub(r"\s+", " ", text.strip()).casefold()
    if phrase in PAGES:
        return PAGES[phrase]
    return "DESK"
```

# LAB-42
## Collect the pages in a set
Labels: common
A set keeps each page only once. If exactly one page is left, all phrases agree. An unknown phrase puts `None` into the set, and an empty list gives an empty set, so both end at the desk. `next(iter(...))` takes the only element out of the set.
```python
def route(phrases):
    pages = {ROUTES.get(" ".join(text.casefold().split())) for text in phrases}
    if len(pages) != 1 or None in pages:
        return "DESK"
    return next(iter(pages))


def evaluate(cases, router):
    automatic = wrong = offers = 0
    for phrases, expected in cases:
        answer = router(phrases)
        if answer == "DESK":
            offers += 1
        else:
            automatic += 1
            if answer != expected:
                wrong += 1
    return automatic, wrong, offers
```
## Compare each page with the one before
The loop remembers the page so far and stops at the first phrase that is unknown or points somewhere else. It looks at no more phrases than necessary. In `evaluate`, lists replace the counters. While you search for a mistake, you can print the wrong answers and not only their number.
```python
def normalize(text):
    return " ".join(text.casefold().split())


def route(phrases):
    page = None
    for text in phrases:
        found = ROUTES.get(normalize(text))
        if found is None:
            return "DESK"
        if page is not None and found != page:
            return "DESK"
        page = found
    return page if page is not None else "DESK"


def evaluate(cases, router):
    answers = [(router(phrases), expected) for phrases, expected in cases]
    automatic = [pair for pair in answers if pair[0] != "DESK"]
    wrong = [answer for answer, expected in automatic if answer != expected]
    return len(automatic), len(wrong), len(answers) - len(automatic)
```
## Treat the desk as a page
An unknown phrase gets the page `DESK` at once. Then only one question is left: are all pages the same as the first one? If all of them are unknown, the answer is `DESK` too, and that is correct. In `evaluate`, each case gets a name for its result, and a `Counter` counts the names.
```python
from collections import Counter


def route(phrases):
    pages = [ROUTES.get(" ".join(text.casefold().split()), "DESK") for text in phrases]
    if pages and all(page == pages[0] for page in pages):
        return pages[0]
    return "DESK"


def evaluate(cases, router):
    results = Counter()
    for phrases, expected in cases:
        answer = router(phrases)
        if answer == "DESK":
            results["offer"] += 1
        else:
            results["right" if answer == expected else "wrong"] += 1
    return results["right"] + results["wrong"], results["wrong"], results["offer"]
```
