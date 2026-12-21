# Pack 21 · Instructor only

## HW-024 · 20 points

Paths 6, tests 4, history and dependency reasoning 6, release and escalation 4. Accept alternative plans that protect the public branch and verify dependencies.

```python
import unittest


def shared_paths(stable, feature):
    return sorted(set(stable).intersection(feature))


class PathTests(unittest.TestCase):
    def test_overlap(self):
        stable = ["z", "a", "z", "c"]
        feature = ["z", "b", "a", "a"]
        before = stable.copy(), feature.copy()
        self.assertEqual(shared_paths(stable, feature), ["a", "z"])
        self.assertEqual((stable, feature), before)

    def test_empty(self):
        self.assertEqual(shared_paths([], ["a"]), [])
        self.assertEqual(shared_paths(["a"], []), [])

    def test_disjoint(self):
        self.assertEqual(shared_paths(["a"], ["b"]), [])


if __name__ == "__main__":
    unittest.main()
```

Stable follows A → B and feature follows A → C → D. The release maintainer can extract the helper into a reviewed change on a branch from B, then apply D's fix and verify the stable API. Taking C wholesale risks exposing the unfinished screen. Check the old failing route and an unaffected route, plus absence of the screen. Overlap can involve independent lines. Record the tested release tag and verify that the preceding artifact still reads current data before rollback. Escalate failed compatibility checks to the release lead before tagging.

## Lab · 40 points

Decision 10, counterexamples and tests 12, responsible review 8, release and escalation 6, audience updates 4.

```python
import unittest


def proposal(checks):
    """Keep this fixture unchanged for comparison."""
    return all(checks.values())


def ready_for_review(checks):
    required = {"unit", "restore", "license"}
    return required.issubset(checks) and all(v is True for v in checks.values())


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.good = dict(unit=True, restore=True, license=True)

    def test_proposal(self):
        for case in [{}, dict(self.good, license=1)]:
            self.assertIs(proposal(case), True)
            self.assertIs(ready_for_review(case), False)

    def test_success(self):
        before = self.good.copy()
        self.assertIs(ready_for_review(self.good), True)
        self.assertEqual(self.good, before)
        self.assertIs(ready_for_review(dict(self.good, extra=True)), True)

    def test_missing(self):
        for key in self.good:
            with self.subTest(key=key):
                partial = self.good.copy()
                del partial[key]
                self.assertIs(ready_for_review(partial), False)

    def test_values(self):
        for key in [*self.good, "extra"]:
            for value in [False, 1, "yes", None]:
                with self.subTest(key=key, value=value):
                    case = {**self.good, key: value}
                    before = case.copy()
                    self.assertIs(ready_for_review(case), False)
                    self.assertEqual(case, before)


if __name__ == "__main__":
    unittest.main()
```

Example record. The classroom fixture accepts an empty list of values and a numeric license flag. The reviewer required key inclusion and identity with True. A suitable prompt asks for counterexamples against the supplied synthetic contract, with no edits or external tools. Compare the resulting cases against the written acceptance rule and run the independent suite. Manual repair is small enough to avoid granting an agent write access. Record the actual results and reviewer.

Hold release. Assume the restore check represents the target environment until verified. The operations owner should reproduce the restore failure and document a passing retest. The licensing reviewer should verify provenance or arrange a replacement. Escalate unresolved items to the release lead at the deadline. Technical update example — Restore failed and license evidence is pending. Operations will repeat restoration against the candidate artifact and report by noon. Desk update example — The current catalog stays in service. The update is on hold until checks finish. Expect another update at noon.

## Quiz · 20 points

One point each for a conclusion and a supporting reason.

1. A merge adds a commit with B and C as parents. Replaying C on B generally produces a new C2 with a different parent and identity.
2. The fix may depend on an earlier helper absent from the release. Applying text cleanly cannot establish runtime compatibility.
3. A feature flag allows code to be integrated while disabled. Test both states and plan flag removal.
4. Three hours on average. A rework event would bring the actual total to six.
5. An assumption needs evidence. The failed mandatory test already blocks release and must be escalated at the deadline.
6. Keep the alternative's costs and why it was rejected so changed assumptions can prompt reconsideration.
7. Read-only access limits unintended changes. Confirm a dependency against the actual import or caller.
8. Verify the API in documentation for the supported version and derive independent boundary tests from requirements.
9. True. No element is false, even when mandatory evidence is missing.
10. Hold the change and seek authorized provenance review or a replacement. Human developers and approvers remain responsible.

## Recovery

Use HW and Q1–3 for integration, lab notes and Q4–6 for decisions, lab evidence and Q7–10 for accountable review. Below 85% on a skill, redraw the history, revisit a changed assumption or create new counterexamples. Reassess with a fresh release case under course policy.
