# Pack 23 · Instructor only

## HW-026 · 20 points

Award 8 for the four rules, 3 for complete ordered output and preservation, 5 for independent tests and 4 for the build explanation.

```python
import unittest
from copy import deepcopy


def issues(project, build):
    dynamic = project.get("dynamic", [])
    errors = []
    if "name" not in project or "name" in dynamic:
        errors.append("name")
    if ("version" in project) == ("version" in dynamic):
        errors.append("version")
    if "build-backend" not in build:
        errors.append("backend")
    if not build.get("requires"):
        errors.append("requires")
    return sorted(errors)


class MetadataTests(unittest.TestCase):
    def setUp(self):
        self.build = {"requires": ["builder"], "build-backend": "builder.core"}

    def test_routes(self):
        for fields in [{"version": "2"}, {"dynamic": ["version"]}]:
            self.assertEqual(issues(dict(name="desk", **fields), self.build), [])

    def test_duplicate(self):
        project = {"name": "desk", "version": "1", "dynamic": ["version"]}
        self.assertEqual(issues(project, self.build), ["version"])

    def test_all_absent(self):
        self.assertEqual(issues({}, {}), ["backend", "name", "requires", "version"])

    def test_name(self):
        p = {"name": "desk", "dynamic": ["name", "version"]}
        self.assertEqual(issues(p, self.build), ["name"])

    def test_empty_and_preserve(self):
        p = {"name": "desk", "version": "1", "readme": "INFO.md"}
        b = {"build-backend": "builder.core", "requires": []}
        before = deepcopy((p, b))
        self.assertEqual(issues(p, b), ["requires"])
        self.assertEqual((p, b), before)


if __name__ == "__main__":
    unittest.main()
```

A frontend such as build prepares and coordinates the work. The selected backend implements the wheel hook. Compare the version in the output METADATA with the approved source tag. A runtime-only library need not be installed in an isolated builder. The classroom checks intentionally skip name syntax, version validity and backend availability.

## Lab · 40 points

Award 5 for tag parsing, 15 for the five decisions, 4 for ordered complete rows and preservation, 8 for independent tests and 8 for the decision record and limitations.

```python
import unittest
from copy import deepcopy
from hashlib import sha256


def tags(name):
    return tuple(name.removesuffix(".whl").rsplit("-", 3)[1:])


def review(records, accepted):
    rows = []
    for name, blob, tested, trusted, destination, paths in records:
        reasons = []
        if tags(name) not in accepted:
            reasons.append("target")
        if sha256(blob).hexdigest() != tested:
            reasons.append("digest")
        if trusted is not True:
            reasons.append("provenance")
        if destination != "internal":
            reasons.append("destination")
        if "LICENSE" not in paths:
            reasons.append("license")
        rows.append((name, sorted(reasons)))
    return sorted(rows)


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.accepted = {("py3", "none", "any"), ("cp312", "cp312", "win_amd64")}
        self.name = "map-1-py3-none-any.whl"
        self.digest = sha256(b"v1").hexdigest()

    def row(self, name=None, blob=b"v1", trusted=True):
        return (name or self.name, blob, self.digest, trusted, "internal", {"LICENSE"})

    def test_tags(self):
        self.assertEqual(tags("map-1-4-cp312-cp312-win_amd64.whl"),
                         ("cp312", "cp312", "win_amd64"))

    def test_order(self):
        other = "annex-2-py3-none-any.whl"
        records = [self.row(), self.row(other, b"v2")]
        before = deepcopy((records, self.accepted))
        self.assertEqual(review(records, self.accepted),
                         [(other, ["digest"]), (self.name, [])])
        self.assertEqual((records, self.accepted), before)

    def test_numeric(self):
        self.assertEqual(review([self.row(trusted=1)], self.accepted),
                         [(self.name, ["provenance"])])

    def test_mixed(self):
        name = "map-1-cp312-none-win_amd64.whl"
        self.assertEqual(review([self.row(name)], self.accepted), [(name, ["target"])])

    def test_combined(self):
        name = "map-1-py3-none-other.whl"
        bad = (name, b"x", self.digest, False, "public", {"LICENSE.old"})
        self.assertEqual(review([bad], self.accepted),
                         [(name, ["destination", "digest", "license", "provenance", "target"])])

    def test_empty(self):
        self.assertEqual(review([], self.accepted), [])


if __name__ == "__main__":
    unittest.main()
```

Desk 1 can move to review. Desk 2 needs fresh tests and verified provenance for the changed bytes. Desk 3 has destination, license, provenance and target holds. Reusing a byte fixture across names illustrates why a digest alone cannot confirm the intended project or release. Check the actual archive metadata and recorded source revision too.

The build reviewer checks provenance and the digest for each output. The rights reviewer compares contents and terms with the approved scope. A license path alone establishes neither contents nor distribution permission. Route only reviewed artifacts to the approved index. Public publication requires a separate decision from the release lead after public disclosure and rights review. Take no external action.

## Quiz · 20 points

Award one point per conclusion and one per reason.

1. The frontend coordinates. The backend provides the hook that produces a wheel.
2. Use dependencies in the project table. The consumer needs the library at runtime.
3. The version has two competing sources. Keep the literal alone or remove it and configure a dynamic provider.
4. Prefer a wheel whose tags, Python requirements and dependencies fit the desktop. This avoids building that project from source there.
5. CPython 3.12, CPython 3.12 ABI and 64-bit Windows on x86-64. The extension and platform must fit too.
6. The wheel root goes to platlib. This describes layout rather than the target platform.
7. Hold it. The bytes differ from the tested artifact. Repeat review and tests on the selected file.
8. Verify a signed statement binding that digest to the expected source and an authorized build identity.
9. Confirm that the actual terms cover the included material and intended distribution. A filename gives no such guarantee.
10. Stop the upload. The release lead needs a separate public authorization decision with appropriate rights and disclosure reviews.

## Recovery

Map HW and Q1–3 to build roles, lab tag checks and Q4–6 to distribution formats, and lab evidence and Q7–10 to release judgment. For any skill below 85%, retrace the relevant lesson and reassess with fresh metadata, a different target and a changed artifact. Apply course policy to reassessment.
