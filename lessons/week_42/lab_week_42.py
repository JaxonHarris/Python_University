"""Pack 42 lab · Meridian FAQ routing baseline
Saturday Oct 9, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_42.py with tests, results and a decision note in comments.

Use only synthetic requests split into a list of menu phrases. No free
text storage or external contact. Normalize each phrase by casefolding
and collapsing whitespace as in HW-045. Do not remove punctuation.
"""
import unittest

ROUTES = {"hours": "H", "opening times": "H", "map": "L", "directions": "L"}
CASES = [(["Hours"], "H"), (["map", "directions"], "L"),
         (["map", "hours"], "DESK"), (["renew"], "DESK"),
         (["when open"], "H"), (["map", "renew"], "DESK")]


def route(phrases):
    # TODO (15–20 min) Return a page ID only for a nonempty list in
    # which every phrase is known and all point to the same page.
    # Otherwise return "DESK". Example ["HOURS", "opening times"] gives H.
    raise NotImplementedError


def evaluate(cases, router):
    # TODO (15–20 min) Call the supplied router once per phrase list.
    # Return (automatic, wrong_automatic, offers). Any non-DESK result
    # is automatic and wrong if it differs from the expected label.
    # Count each DESK result as one offer. Preserve inputs. No raw text
    # in the returned tuple. Empty cases give (0, 0, 0).
    raise NotImplementedError


class RoutingTests(unittest.TestCase):
    # TODO (20–30 min) Check same-page aliases, blanks, unknown with
    # known, conflicting choices in both orders, repeated choices,
    # the case list, a deliberately wrong router and an all-DESK router.
    def test_routes(self):
        self.fail("Use independent expectations and check input preservation")


# TODO (10–20 min) Record counts, a fallback message and an 80-word
# recommendation. Compare the rule with always offering the desk.
# Explain why offers do not measure actual staff workload and what
# evidence is missing before considering a learned model.
if __name__ == "__main__":
    unittest.main()
