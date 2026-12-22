# W8 · Is the branch import ready?

After [L084](../week_28/class_084.html) · Objectives 6.1–6.3 · 100 flexible minutes

Meridian accepts branch count updates. A new build passed its unit tests, but the release reviewer found a skipped library. Decide what can be accepted at the record, account and release boundaries.

Only the Python blocks run. They use invented records and in-memory storage. Keep authentication, scanner and release steps on paper. Never supply passwords, keys, external files or real reports.

## 1 · Separate data from instructions (25 minutes)

A proposed importer reconstructs Python objects with pickle before checking their fields. Reject that design for external input. Unpickling can execute code before a validator sees the result. Use a restricted data format, limit input size before parsing and check the exact shape and values. JSON alone guarantees none of those limits.

```python
import json
import sqlite3
from contextlib import closing

def unique(pairs):
    result = {}
    for name, value in pairs:
        if name in result:
            raise ValueError("duplicate field")
        result[name] = value
    return result

def read_count(raw):
    if type(raw) is not bytes or len(raw) > 128:
        raise ValueError("invalid envelope")
    row = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    if type(row) is not dict or set(row) != {"branch", "count"}:
        raise ValueError("invalid fields")
    if row["branch"] not in ("East", "West"):
        raise ValueError("invalid branch")
    count = row["count"]
    if type(count) is not int or not 0 <= count <= 500:
        raise ValueError("invalid count")
    return row["branch"], count

with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE arrivals(branch TEXT, n INTEGER)")
    with db:
        for raw in (b'{"branch":"East","count":7}', b'{"branch":"West","count":0}'):
            db.execute("INSERT INTO arrivals VALUES (?, ?)", read_count(raw))
    print(db.execute("SELECT SUM(n) FROM arrivals").fetchone()[0])
```

Trace the two accepted records. The byte limit precedes decoding. The object hook sees field pairs before a duplicate can overwrite an earlier value. A boolean would pass an ordinary isinstance check for integers. The database driver binds values to a fixed statement. A connection context manages the transaction and closing releases the connection.

**Review a change.** An engineer wants to assemble a WHERE clause by interpolating the branch name, then accept a user-selected sort column. Sketch a fixed SELECT with one bound branch value. For the sort order choose between two complete reviewed statements using a dictionary of allowed choices. Placeholders represent values. They cannot select a column name for you.

**Predict and test.** Try a duplicate count, true, 501, a missing field and an oversized input. Change the second record to a rejected one and catch ValueError outside the transaction but inside closing. Predict the remaining row count on this fresh database. Explain why moving the handler inside the loop could change the result.

## 2 · Choose the right verification operation (25 minutes)

A trusted component has computed the expected 32-byte tag over the exact message using an approved shared key. The following exercise simulates only the comparison. The repeated bytes are stand-ins.

```python
from hmac import compare_digest

def matches(expected, received):
    if type(expected) is not bytes or type(received) is not bytes:
        return False
    if len(expected) != 32 or len(received) != 32:
        return False
    return compare_digest(expected, received)

tag = bytes([7]) * 32
print(matches(tag, tag), matches(tag, bytes(32)), matches(tag, tag[:8]))
```

The comparison avoids early exit based on matching content. Type and length differences can still be observable. The example neither computes a tag nor checks freshness. Name the additional record you would need to detect a replay.

**Paper workflow.** Use the [Pack 28 walkthrough](../week_28/README.md). Write pseudocode for an approved argon2-cffi PasswordHasher. Include enrollment with a library-generated salt, verification against the stored encoded record and a conditional update after successful verification. Keep entered values and stored verifiers out of logs. Handle each outcome below.

| Observation | Decision to supply |
|---|---|
| VerifyMismatchError | External response and whether to rehash |
| InvalidHashError | External response and internal action |
| Successful verification, old parameters | When to replace the verifier |
| Successful verification, newer record saved concurrently | How to avoid overwriting that change |

A separate archive needs authorized recovery of the original note. Fernet provides authenticated symmetric encryption. Its token exposes a creation timestamp. Key holders can read and create tokens. Consider who controls keys, rotation, permitted algorithms and whether timestamp disclosure is acceptable. A library name alone cannot establish compliance with an organization’s policy. Explain why a password verifier, a message tag and an encrypted note serve different needs. Identify one risk of assembling low-level encryption and authentication primitives yourself.

## 3 · Read the evidence before promotion (25 minutes)

Sketch two continuous integration jobs for reviewed source and a supported locked project. Treat `bandit -r src` and `pip-audit --locked .` as paper command labels. Bandit analyzes source. pip-audit checks dependency versions against known advisories and may require a vulnerability service. Check the tool version, recognized lock format, advisory freshness and actual package coverage. An unavailable service leaves a gap.

**Fictional report for revision R8, lock L8.** The inventory includes desk 3, layout 2 and ink 1. Desk requires layout. Layout 2 requires ink below 2.

| Report | Observation |
|---|---|
| Bandit on R8 | B105 possible embedded password in configuration. Literal withheld. |
| Bandit on R8 | B307 dynamic evaluation in a report setting. |
| Dependency report on L8 | desk 3 checked, layout 2 checked, ink 1 skipped |
| Reviewer bulletin SIM-8 | ink 1 affected, ink 2 fixed. Layout 3 accepts ink 2. |

Assign an owner and next action to each row. Review a possible secret without copying it. If exposure is confirmed, follow the approved incident and rotation procedure. Replace dynamic evaluation with a small set of allowed settings. Can you pin ink 2 while keeping layout 2? What must you learn about desk before choosing layout 3?

Meridian requires completed scans of the candidate source and exact dependency set, no unresolved findings, current advisory evidence and passing regression tests. A reviewer still decides whether to publish.

## 4 · Transfer to the approval queue (25 minutes)

Write `ready(revision, lock, inventory, report)`. Return a boolean. Assume strings for identifiers, a nonempty set of exact package/version strings and a well-formed report dictionary. Every report has the following fields.

```text
revision, lock        identifiers of examined inputs
checked               set of exact package/version strings
source_ok, deps_ok    booleans for completed checks without open findings
fresh, tests_ok       booleans for current evidence and passing regression tests
```

Require both identifiers, exact inventory agreement and all four flags. Treat any skipped or unexpected package as a mismatch. Test a matching case, one missing transitive package, one unexpected package, an earlier revision, an old lock and each negative flag. This decision sends a candidate to review only.

Put together the validation observations, query choices, verification decision table, report triage and tested function. Include one reason a clean advisory report cannot prove the absence of all defects. Then compare with the answer notes.

Use the [Pack 28 reference shelf](../week_28/README.md), [Bandit command guide](https://bandit.readthedocs.io/en/latest/man/bandit.html) and [pip-audit usage](https://pypi.org/project/pip-audit/). Return to the [workshops](README.md).
