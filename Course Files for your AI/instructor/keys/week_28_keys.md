# Pack 28 · Instructor only

## HW-031 · 20 points

Award 3 for checking length first and handling malformed input, 6 for exact shape, names and count validation, 7 for independent edge cases and 4 for the storage explanation.

```python
import json
import unittest


def parse_count(text):
    if len(text) > 96:
        return None
    try:
        row = json.loads(text)
    except json.JSONDecodeError:
        return None
    if type(row) is not dict or set(row) != {"branch", "copies"}:
        return None
    branch, copies = row["branch"], row["copies"]
    if branch not in ("Bay", "Lake"):
        return None
    if type(copies) is not int or not 0 <= copies <= 9:
        return None
    return branch, copies


class RecordTests(unittest.TestCase):
    def test_limits(self):
        for branch, count in [("Lake", 0), ("Bay", 9)]:
            text = json.dumps({"branch": branch, "copies": count})
            self.assertEqual(parse_count(text.ljust(96)), (branch, count))
            self.assertIsNone(parse_count(text.ljust(97)))

    def test_boolean(self):
        self.assertIsNone(parse_count('{"branch":"Bay","copies":true}'))
        self.assertIsNone(parse_count('{"branch":"Bay","copies":false}'))

    def test_values(self):
        for count in [-1, 10, "5", 5.0, None, [], {}]:
            self.assertIsNone(parse_count(json.dumps({"branch": "Bay", "copies": count})))

    def test_structure(self):
        for row in [None, [], ["branch", "copies"], {"branch": "Bay"},
                    {"branch": "Bay", "copies": 2, "extra": 1},
                    {"branch": "West", "copies": 1}, {"branch": [], "copies": 1}]:
            self.assertIsNone(parse_count(json.dumps(row)))

    def test_malformed(self):
        self.assertIsNone(parse_count("{"))
        self.assertIsNone(parse_count(""))


if __name__ == "__main__":
    unittest.main()
```

Inspect the implementation to ensure it rejects oversize text before calling loads. A valid insert sketch is `db.execute("INSERT INTO report (branch, copies) VALUES (?, ?)", accepted)` where accepted is a validated pair. The length bound limits work for this classroom string, validation enforces the data contract, and binding keeps values distinct from statement syntax. In a real service also bound the incoming stream before materializing it.

## Lab · 40 points

Award 8 for exact inventory differences, 12 for complete independent decisions and strict flags, 4 for deterministic output and input preservation, 8 for tests and 8 for remediation evidence and audience-specific communication.

```python
import unittest
from copy import deepcopy


def coverage(expected, observed):
    return sorted(expected - observed), sorted(observed - expected)


def decision(expected, observed, source, dependencies):
    missing, unexpected = coverage(expected, observed)
    reasons = []
    if not expected:
        reasons.append("empty-target")
    if missing:
        reasons.append("missing")
    if unexpected:
        reasons.append("unexpected")
    for kind, report in [("source", source), ("dependency", dependencies)]:
        if report["complete"] is not True:
            reasons.append(kind + "-incomplete")
        if report["open"]:
            reasons.append(kind + "-open")
    return ("hold", sorted(reasons)) if reasons else ("review", [])


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.expected = {("desk", "2"), ("cards", "4"), ("ink", "1")}
        self.clean = {"complete": True, "open": []}

    def test_sample(self):
        seen = {("desk", "2"), ("cards", "3")}
        src = {"complete": True, "open": ["SRC-4"]}
        deps = {"complete": False, "open": []}
        before = deepcopy((self.expected, seen, src, deps))
        self.assertEqual(coverage(self.expected, seen),
                         ([("cards", "4"), ("ink", "1")], [("cards", "3")]))
        self.assertEqual(decision(self.expected, seen, src, deps),
                         ("hold", ["dependency-incomplete", "missing", "source-open", "unexpected"]))
        self.assertEqual((self.expected, seen, src, deps), before)

    def test_clean(self):
        self.assertEqual(decision(self.expected, self.expected.copy(), self.clean, self.clean),
                         ("review", []))

    def test_empty(self):
        self.assertEqual(decision(set(), set(), self.clean, self.clean),
                         ("hold", ["empty-target"]))

    def test_transitive(self):
        seen = self.expected - {("ink", "1")}
        self.assertEqual(decision(self.expected, seen, self.clean, self.clean),
                         ("hold", ["missing"]))

    def test_flag(self):
        src = {"complete": 1, "open": []}
        self.assertEqual(decision(self.expected, self.expected, src, self.clean),
                         ("hold", ["source-incomplete"]))

    def test_findings(self):
        bad = {"complete": False, "open": ["CASE-8", "CASE-9"]}
        self.assertEqual(decision(self.expected, self.expected, bad, bad),
                         ("hold", ["dependency-incomplete", "dependency-open",
                                   "source-incomplete", "source-open"]))


if __name__ == "__main__":
    unittest.main()
```

Hold the candidate. Desk 2 requires cards 4, which introduces ink 1. The report includes cards 3 instead and omits ink. The dependency check is incomplete and source issue SRC-4 is unresolved.

Maintainer example. Review the dynamic evaluation warning against the intended input contract. Replace unnecessary evaluation with explicit permitted operations and add rejection tests. The build owner should reconcile the approved target with the resolution, repeat both checks on the corrected revision and document the full checked set, tool versions and findings.

Release lead example. Retain the current release while source review and package checks are incomplete. The build owner will provide a matching inventory and completed checks at the next review. Escalate any unresolved issue before authorizing rollout. Clean reports support a human decision alongside behavior, provenance and policy evidence.

## Quiz · 20 points

Award one point for the conclusion and one for the reason.

1. Object reconstruction can execute code during loading. Reject untrusted pickles before any such processing.
2. JSON true decodes to True, which is an int subclass instance. Check the exact type for this contract.
3. Bind the name as a parameter. The application separately validates permitted names and authorizes the request.
4. Verification does not require recovery of the original password. A dedicated adaptive password hash adds adjustable work and avoids reversible storage.
5. Independent salts separate otherwise identical inputs and prevent straightforward reuse of precomputed results across records.
6. Use the verified candidate to create a fresh verifier through the authorized update path. A mismatch must not authorize replacement.
7. No. The function compares compatible values while avoiding content-dependent short-circuit behavior. It does not establish their source.
8. An authorized key holder can decrypt and verify integrity. The service owner must control access, storage and rotation.
9. No. Source review does not establish advisory coverage for an unexamined indirect dependency.
10. Hold for an independently verified completed run on the intended target. Preserve coverage, findings and revision evidence.

## Recovery

Use HW and Q1–3 for data boundaries, the L083 ticket and Q4–8 for verification choices, and lab evidence with Q9–10 for review judgment. Below 85% on any skill, retrace a new schema boundary, a different verifier outcome or a fresh inventory mismatch. Apply course policy for independent retests.
