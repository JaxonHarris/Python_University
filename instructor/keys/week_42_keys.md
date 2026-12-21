# Pack 42 · Instructor only

## HW-045 · 20 points

Award 6 for normalization, 6 for exact choices, 5 for tests and 3 for explaining that exact matching avoids misleading prefixes but can miss legitimate variations.

```python
import unittest


def menu(text):
    key = " ".join(text.casefold().split())
    return {"opening hours":"H","branch map":"L"}.get(key,"DESK")


class Cases(unittest.TestCase):
    def test_known(self):
        self.assertEqual(menu(" Opening  HOURS "), "H")
        self.assertEqual(menu("BRANCH\tMap"), "L")

    def test_unknown(self):
        for text in ["", "   ", "branch map?", "opening hours today"]:
            self.assertEqual(menu(text), "DESK")


unittest.main()
```

## Lab · 40 points

Award 10 for normalized routing and conflicts, 8 for evaluation, 6 for minimal results and preservation, 10 for tests and 6 for the recommendation. Example message follows.

Please choose the library desk option for help with this question.

The rule routes two correctly and offers four referrals versus six offers with universal referral. One valid hours request goes unrecognized. Actual workload depends on acceptance and time per contact. Compare alternatives on new labeled examples, including ambiguous requests, before changing service.

```python
from copy import deepcopy
import unittest
from unittest.mock import Mock

ROUTES = {"hours":"H", "opening times":"H", "map":"L", "directions":"L"}


def route(phrases):
    choices = {ROUTES.get(" ".join(text.casefold().split())) for text in phrases}
    if len(choices) != 1 or None in choices:
        return "DESK"
    return next(iter(choices))


def evaluate(cases, router):
    automatic = wrong = offers = 0
    for phrases, expected in cases:
        result = router(phrases)
        if result == "DESK":
            offers += 1
        else:
            automatic += 1
            wrong += result != expected
    return automatic, wrong, offers


class Cases(unittest.TestCase):
    def test_routes(self):
        self.assertEqual(route(["HOURS"," opening   Times "]), "H")
        self.assertEqual(route(["map","map"]), "L")
        for tags in [[],[""],["hours",""],["hours","map"],["map","hours"],
                     ["renew","map"],["map?"],["other"]]:
            self.assertEqual(route(tags), "DESK")

    def test_sample(self):
        cases = [(["Hours"],"H"),(["map","directions"],"L"),(["map","hours"],"DESK"),
                 (["renew"],"DESK"),(["when open"],"H"),(["map","renew"],"DESK")]
        before = deepcopy(cases)
        self.assertEqual(evaluate(cases,route), (2,0,4))
        self.assertEqual(evaluate(cases,lambda _: "DESK"), (0,0,6))
        self.assertEqual(cases,before)

    def test_errors(self):
        reader = Mock(side_effect=["L","H","DESK"])
        rows = [(["hours"],"H"),(["renew"],"DESK"),(["map"],"L")]
        self.assertEqual(evaluate(rows,reader), (2,2,1))
        self.assertEqual(reader.call_count, 3)
        self.assertEqual(evaluate([],reader), (0,0,0))


unittest.main()
```

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. It selects the public hours page. The menu does not determine actual opening times.
2. The destination depends on the selected phrase alone. History adds unnecessary information.
3. Offer the desk option. The router has no authority to change reservations.
4. Equivalent spellings must reach the same key. Different processing can hide a match.
5. It becomes empty. No non-whitespace pieces remain.
6. The key has conflicting meanings. Overwriting a value would hide the disagreement.
7. One. A set collapses identical page IDs.
8. A partial match can ignore part of the request. The rule requires all choices to be supported.
9. No. The label offers an option and triggers no communication.
10. Report coverage and referrals. With no automatic choices the error count alone says little about usefulness.

## Recovery

Use Q1–3 and the purpose statement for scope, Q4–6 with homework for normalization and Q7–10 with the lab for abstention. Retry with multiple aliases and a blank in the same request. Below 85% on a skill, review the relevant lesson and reassess with a fresh case under course policy.
