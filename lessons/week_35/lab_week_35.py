"""Pack 35 lab · Meridian readiness review
Saturday Aug 21, 2027 before quiz · Flexible 60–90 minutes, open-book
Submit lab_week_35.py with tests, results and a decision note in comments.

Use only synthetic data. expected is a set of eligible integer IDs.
results is a dict mapping IDs to one (status, ms) tuple each. Assume
unique IDs, valid statuses and valid durations. "ok" means a correct
answer with a nonnegative integer duration. Other possible statuses are
"timeout", "rejected" and "unknown", each paired with None.
"""
import unittest

SAMPLE = {1: ("ok", 200), 2: ("rejected", None)}


def review(expected, results):
    # TODO (20–30 min) Return ("incomplete", None, None) if no eligible
    # requests or if IDs differ in either direction. Otherwise return
    # (decision, bad_count, signed_balance). Good requires "ok" within
    # 200 ms inclusive. The objective is at least 99.5 percent good.
    # Negative balance means "miss", zero means "hold", positive means
    # "ready". Preserve inputs. For {1, 2} and SAMPLE expect ("miss", 1, -1).
    raise NotImplementedError


class ReviewTests(unittest.TestCase):
    # TODO (25–40 min) Check no traffic, swapped IDs, missing and extra
    # results, both sides of 200 ms and every failure status. Use a
    # 400-request window with zero through three failures. Verify inputs.
    def test_window(self):
        self.fail("Write synthetic cases")


# TODO (15–20 min) Record results. Brief the director in at most 100 words.
# Of 400 eligible requests, 398 are known good, one timed out and one is
# missing. Give best and worst failure counts, possible balances, today's
# release decision and the next check. Avoid personal data.
if __name__ == "__main__":
    unittest.main()
