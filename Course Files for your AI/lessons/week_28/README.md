# Pack 28 · Defensive programming and release evidence

Meridian Library receives copy counts and reviews a proposed release. Bring JSON, parameterized SQLite statements, sets, exception handling and unittest. Use Python and fictional data only. The examples use memory and local standard library functions. Keep password handling and security tools on paper. No installation, credentials, network calls or real scans are required.

## Classes

Each lesson takes about 30 minutes. Predict results on paper, use the lesson timer and finish with your exit ticket. Allow 5–10 minutes per reading outside class. Python references checked Dec 17, 2026.

Each class page opens with a recall question you can type and check, has prediction
questions with instant feedback, and includes a worked example whose checked output
you can reveal, then change and run yourself.

| Lesson | Paper copy | Official reading |
|---|---|---|
| [L082 · Validate a record before storage](class_082.html) | [Print](lesson_082_printable.html) | [Bind values with placeholders](https://docs.python.org/3.12/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries) |
| [L083 · Choose a verification mechanism](class_083.html) | [Print](lesson_083_printable.html) | [hmac.compare_digest](https://docs.python.org/3.12/library/hmac.html#hmac.compare_digest) |
| [L084 · Review source and dependency evidence](class_084.html) | [Print](lesson_084_printable.html) | [Set operations](https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset) |

## L083 · Paper walkthrough

Assume an approved service has configured an argon2-cffi PasswordHasher called hasher. The symbols below represent roles in a diagram. Do not enter credentials or create password records.

1. At enrollment, `hasher.hash(candidate)` produces an encoded record. Let the library generate the random salt. Store the verifier in protected storage and keep the input out of logs.
2. At sign-in, `hasher.verify(record, candidate)` returns True on success. VerifyMismatchError indicates a mismatch. Handle malformed records or operational errors as failures with a restricted internal diagnostic. Keep external failure messages generic.
3. Only after a successful verification, use `hasher.check_needs_rehash(record)` to check the current configuration. If needed, hash the verified candidate again and replace the old record through an authorized update. Avoid overwriting a newer password change.
4. Trace a mismatch, a damaged record and a successful verification with outdated parameters. For each, identify what can be retained and whether an update is appropriate.

## L084 · Read the tool reports

On paper, put a source check and a dependency check after a reviewed change. Bandit B105 flags possible embedded password strings and B307 flags use of eval. Review context without copying sensitive literals. For a dependency check, identify whether the installed pip-audit version supports the chosen lock format and target. For example, its documented locked-project mode recognizes pylock files. Reconcile the packages it actually examined with the complete approved inventory, including indirect requirements. Any unsupported format, skipped package or stale result needs an explicit decision. The lab uses fictional output only.

## Reference shelf

Checked Dec 17, 2026. Use these sections for further reading.

- L082 · Python [pickle warning](https://docs.python.org/3.12/library/pickle.html) and [JSON resource limits](https://docs.python.org/3.12/library/json.html).
- L083 · [OWASP password storage guidance](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [PasswordHasher API](https://argon2-cffi.readthedocs.io/en/stable/api.html) and [Fernet](https://cryptography.io/en/latest/fernet/).
- L084 · [Bandit overview](https://bandit.readthedocs.io/en/latest/), [B105](https://bandit.readthedocs.io/en/latest/plugins/b105_hardcoded_password_string.html), [B307](https://bandit.readthedocs.io/en/latest/blacklists/blacklist_calls.html) and [pip-audit usage](https://pypi.org/project/pip-audit/).

## Work to submit

| Task | Conditions |
|---|---|
| [HW-031 · Branch count validation](hw_031.py) | 30 minutes, open-book |
| [Lab · Meridian release evidence review](lab_week_28.py) | 60–90 minutes, open-book |
| [Quiz · 10 questions, timed and auto-checked](quiz_week_28.html) | Timed, closed-book, one try. Take it after the lab. |

Before the lab, explain the difference between a clean result and an incomplete check. Review with the [12-card deck](flashcards_week_28.tsv). See [course policies](../../POLICIES.md).
