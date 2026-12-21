---
format: deep
prereq: Lesson 082 (validation and bound parameters), plus earlier work with bytes, the wheel digest from Pack 23, and exception handling.
recall-answer: JSON `true` decodes to Python **`True`**, a `bool`, and `valid` required `type(row["copies"]) is int`, which is **False** for a Boolean even though `bool` is a subclass of `int`. A `?` placeholder keeps a submitted value from changing the **structure of the SQL statement**; it does not check the branch list, the range or permission.
recall-check: ["bool|true|boolean", "structure|inject|statement|sql|value.*(separate|apart)|change the (query|sql)"]
---
**What you'll be able to do after this lesson**

- Match a security goal to a mechanism: verify a password later, or recover a report later.
- Explain why a service that only verifies passwords should store an adaptive password hash with a random salt, not encrypted passwords and not a fast digest.
- Describe what authenticated encryption such as Fernet gives an archive, and who must protect its key.
- Use `hmac.compare_digest` and state exactly what a `True` result does and does not establish.
- Trace a sign-in decision: mismatch, damaged record and a successful match with outdated parameters.

**Recall · 2 minutes** In Lesson 082, why did the Bay record with `"copies": true` fail `valid`? What does a `?` placeholder protect against, and what does it leave to the application?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: verify or recover?

Meridian has two separate security needs:

- A library service needs to **verify** a staff password later: "Is this the same password as at enrollment?" It never needs to read the password back.
- An archive must **recover** the original text of a report for an authorized reader.

In Pack 23 a digest told you whether a downloaded wheel matched the published file. Today you'll choose a suitable mechanism for each of these goals, and explain what a comparison routine actually establishes. Everything about real passwords stays on paper: you won't enter, store or hash any password in this lesson.

## 1 · Separate verification from recovery

**Verification only.** For password storage, use a maintained password-hashing library with a reviewed **adaptive** algorithm such as **Argon2id** (for example, argon2-cffi's `PasswordHasher`). Three properties matter:

- It is one-way: the stored **verifier** lets you check a candidate, but nobody, including staff, can turn it back into the password.
- A **random salt** per record means two staff members with identical passwords still get different records, and a precomputed table of guesses can't be reused across records.
- Its **work and memory costs** are adjustable, which makes each guess expensive for an attacker who steals the records.

A fast general-purpose digest such as SHA-256 alone is unsuitable: it was designed to be fast, so guessing is fast too.

**Recovery.** For a report that authorized staff must read again, consider **authenticated encryption**. A high-level symmetric tool such as **Fernet** (from the `cryptography` package) uses one secret key both to protect and to recover the data, and it detects tampering. Anyone holding the key can decrypt, and can also create valid tokens, so the **service owner** must control key access, storage and rotation. Review metadata exposure and the applicable policy too: choosing a library alone cannot establish compliance.

**Predict.**

```quiz
Why should a service that only verifies passwords prefer an adaptive password hash to reversible encryption?
* Verification never needs the original back
- Encryption is slower than hashing
- Encrypted passwords cannot be compared at all
? A one-way, deliberately costly verifier avoids storing anything that a key could reveal.
```

```quiz
Two staff members enroll with identical passwords. What does a separate random salt for each record achieve?
- It lets the service recover each password
* It makes the two records differ, so one precomputed guess table can't be reused across records
- It makes the two records identical, so they can be deduplicated
```

## 2 · Compare a pair of public test values

When a library verifies an expected message authentication code (a tag computed with a secret key), it must compare two tags. An ordinary `==` on bytes may stop at the first differing byte, so its timing can leak how much of a guess was right. Python supplies `hmac.compare_digest` to avoid that **content-dependent early exit**. The small public values below illustrate equality only. They are neither passwords nor authentication codes.

```python
from hmac import compare_digest
expected = b"sample-A"
for candidate in (b"sample-A", b"sample-B", b"other"):
    if len(candidate) != len(expected):
        print("wrong size")
        continue
    print(compare_digest(expected, candidate))
```

The equal byte strings print `True`, the second pair prints `False`, and the final value fails the public length rule, so it prints `wrong size`. Compare like types in the agreed representation: both `bytes`, or both ASCII `str`. Length and type can still be observable.

Be precise about what a `True` result means: the two inputs are equal. The comparison does **not** generate a tag, does not establish **who created** either input, and does not make the whole request run in constant time.

**Predict.**

```quiz
What does the loop above print for `b"other"`?
- `False`
- `True`
* `wrong size`
```

```quiz
`compare_digest(tag_a, tag_b)` returns `True`. What has that proved?
* Only that the two values are equal
- That Meridian created both tags
- That the whole request ran in constant time
? Not where either one came from.
```

## 3 · Trace a library decision

Read the paper walkthrough in the pack guide. It assumes an approved service has configured an argon2-cffi `PasswordHasher` called `hasher`.

- **Enrollment.** `hasher.hash(candidate)` produces an encoded verifier that includes the salt and the parameters. Let the library generate the salt. Store the verifier in protected storage, and keep the input out of logs.
- **Sign-in.** `hasher.verify(record, candidate)` returns `True` on success and raises `VerifyMismatchError` on a mismatch. A mismatch must **deny** access. A damaged verifier or a library failure must **also** deny; internally record that an operational error happened, distinct from a mismatch, but keep the external message generic.
- **After success only.** `hasher.check_needs_rehash(record)` reports whether the stored parameters are outdated. If so, hash the **verified** candidate again and replace the old record through an authorized update, without overwriting a newer password change.

A failed attempt can never supply a replacement verifier: until verification succeeds, the candidate is just an unproven guess.

**Predict.**

```quiz
Verification succeeds, and the library reports that the stored parameters are outdated. What's next?
- Deny access until an administrator resets the password
* Hash the verified candidate with the current settings and replace the record through the authorized update path
- Keep the old record; parameters only matter at enrollment
```

```quiz
Verification raises an error because the stored record is damaged. What should the service do?
- Allow access, because the user may well be genuine
- Replace the damaged record with a hash of the candidate
* Deny access with a generic message, and record an internal operational category
```

## 4 · Worked example: what a comparison shows, and a sign-in decision table

The first lines probe `compare_digest` with public sample values, including two type mistakes. The rest models the paper walkthrough as a decision table: the `outcome` strings stand in for what an approved library would report, so no hashing happens here. Predict all seven lines, then press **Show example output**.

```runbox
# Worked example: what a comparison shows, and a sign-in decision table
from hmac import compare_digest

print(compare_digest(b"sample-A", b"sample-A"), compare_digest(b"sample-A", b"sample-B"))
for left, right in [("sample", b"sample"), ("caf\u00e9", "caf\u00e9")]:
    try:
        compare_digest(left, right)
    except TypeError as err:
        print("TypeError:", err)

def sign_in(outcome, outdated):
    """outcome is what a simulated approved library reported."""
    if outcome == "match":
        action = "rehash and replace" if outdated else "keep record"
        return "allow", action
    if outcome == "mismatch":
        return "deny", "keep record"
    return "deny", "keep record, log internal category"

cases = [("match", False), ("match", True), ("mismatch", True), ("damaged", False)]
for outcome, outdated in cases:
    print(f"{outcome:8} outdated={outdated!s:5} ->", *sign_in(outcome, outdated))
```

```output
True False
TypeError: a bytes-like object is required, not 'str'
TypeError: comparing strings with non-ASCII characters is not supported
match    outdated=False -> allow keep record
match    outdated=True  -> allow rehash and replace
mismatch outdated=True  -> deny keep record
damaged  outdated=False -> deny keep record, log internal category
```

Equal bytes give `True` and different bytes of the same length give `False`. Mixing `str` and `bytes` raises `TypeError`, and so does a `str` with a non-ASCII character such as `é`: encode both sides to bytes in the agreed way first. In the table, only a match allows access, and only a match with outdated parameters triggers a rehash. The mismatch row is outdated too, but a failed attempt never replaces a record. The damaged record is denied exactly like a mismatch from the outside; only the internal log category differs.

Now add the case `("error", True)`, for a library failure, and predict its line before you run it.

## 5 · Mechanisms on one card

**Predict.**

```quiz
The archive owner must recover a report later. Which mechanism fits, and who must protect the key?
* Authenticated encryption such as Fernet; the service owner controls key access, storage and rotation
- An adaptive password hash; nobody needs a key
- `compare_digest`; the reader keeps the key
```

| Goal | Mechanism | Key point |
|---|---|---|
| verify a password later | adaptive password hash (Argon2id) with a random salt | one-way; rehash only after a successful verify |
| recover a report later | authenticated encryption (Fernet) | whoever holds the key can decrypt and create tokens |
| compare two tags | `hmac.compare_digest` | equality without an early exit; proves no origin |
| check a downloaded file | a digest such as SHA-256 | fast by design, so wrong for passwords |

The rule for the day: **name the goal first. Verify with an adaptive one-way hash, recover with authenticated encryption under a protected key, and treat `compare_digest` as an equality check, nothing more.**

**Independent practice** Two reviewers send proposals. The first wants to encrypt all passwords so staff can read them back during support calls. The second wants to reduce the password hashing cost until the tests finish instantly. Write a response that identifies the risk in each proposal, recommends a recovery process (a reset, not a read-back), and suggests a way to benchmark the approved policy under expected load. Then contrast the high-level archive API with implementing low-level encryption, authentication and nonce handling yourself, and name the evidence an accountable reviewer should demand before accepting any custom composition. Keep this on paper: no passwords, no installs.

## 6 · Exit ticket

In two or three sentences: **Explain why a password verifier, an encrypted report and a byte comparison serve different purposes. Which operation belongs after a successful login when the hash policy has changed?** Save your answer to `submissions/lesson_083_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [`hmac.compare_digest`](https://docs.python.org/3.12/library/hmac.html#hmac.compare_digest) in the standard library documentation. Read which argument types it accepts and the note on what it does and does not hide. For background, the pack guide links the OWASP password storage guidance and the PasswordHasher API. Pairs with Sections 1 and 2.

**Coming up:** HW-031, branch count validation, is due **{date:homework-HW-031}, 11:59 p.m. CT**. On {date:class-L084}, finish the pack with [Lesson 084: review source and dependency evidence](class_084.html).

Python 3.12 · hmac.compare_digest | https://docs.python.org/3.12/library/hmac.html#hmac.compare_digest
