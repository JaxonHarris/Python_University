# Week 2 — Instructor keys, rubrics & remediation

**PRIVATE — not part of the student pack.** Honor system: this folder is a
convenience, not a lock. Do not copy these keys into any student-facing file.

---

## Quiz keys (quiz_week_02.md)

**Q1** `True`. Chained comparisons evaluate left to right: `3 < 4` is True, then
`4 <= 5` is True, so the whole chain is True.
**Q2** `1 <= 2 <= 3` → `True`. `3 <= 2 <= 1` → `False` (the first link `3 <= 2` is
already False). Chained comparisons test that each value falls between its
neighbors — they read like the math and avoid writing two conditions with `and`.
**Q3** The complete snippet fails to compile at `if x = 5:` with a SyntaxError.
Nothing prints. Python parses the entire block before executing its first line.
Use equality comparison to test a value.
**Q4** Row 1 (A=True, B=False): `A and B` → **False**, `A or B` → **True**, `not A` → **False**.
Row 2 (A=False, B=False): `A and B` → **False**, `A or B` → **False**, `not A` → **True**.
(Half a point for each correct row; accept a drawn truth table.)
**Q5** `True or (1 / 0)` → `True` — the `or` short-circuits: the left side is True,
so the right side (the division) is **never evaluated**, no error.
`False and (1 / 0)` → `False` — the `and` short-circuits: the left side is False,
so the right side is skipped, no error. Both answers must name the operator that
skips the right-hand side.
**Q6** `n = -3` → "negative"; `n = 0` → "zero"; `n = 8` → "small positive";
`n = 7` → "small positive". (One quarter point per case.)
**Q7** Use `if len(password) >= 8:`. A single equals sign is invalid here.
Equality alone excludes longer passwords, so give partial credit for that fix.
**Q8** `"an" in "banana"` → `True` ("an" is a substring). `"z" not in "banana"` → `True`.
`in` / `not in` are membership tests that return a **bool** (substring for strings,
element for lists).
**Q9** `age >= 18 and age < 65` (or `age >= 18 and not age >= 65` — both fine; the
`and` version is preferred). Must express "at least 18" AND "not 65 or older".
**Q10** The body runs **once** (for `"abc"`: `isdigit()` is False → loop runs, re-asks;
then `"10"` is digits → condition False → loop ends). `n` is `10` at the end.

### Grading (10 pts, 1 each)
Raw score /10. Check each essential skill separately against 85% before progression. Below 85% → remediation path below.
Mastery is tracked **raw** (no late penalty applies to a timed quiz; it follows the lab on Sat Dec 26).

---

## HW-003 rubric (hw_003.py)

Each task is 1 point for a correct, runnable solution; 0.5 for correct logic with a
trivial error (wrong operator, missing print); 0 if not attempted. Total /6.

- **T1** Chain in correct order → prints `B` for 82 and `A` for 95. (Reversed order
  that mis-grades 95 = 0.5; missing `else` = 0.5.)
- **T2** Prints `True` then `False`. (A student writing `1 <= x and x <= 10` is
  fully correct — accept it.)
- **T3** `True`, `True`, `False` on three lines.
- **T4** `True`, `True` on two lines.
- **T5** Prints `no name` with no `IndexError`. (The guard `name and name[0]...`
  or an `if len(name) > 0` version both count.)
- **T6** Prints `1` then `10`. (The retry must happen exactly once for "abc".)

### Grading
Raw /6. Late: −5 per started 24 h, cap −30, floor 0 (per POLICIES.md).
5/6 is 83.3%, below mastery. Apply the 85% threshold separately to every essential skill.

---

## Weekend lab rubric (lab_week_02.py)

- Award 1 for a runnable advisor and 2 for validating digits before conversion.
- Award 2 for retrying until the age is within 0–120. Blank, abc, -1, 121, 13 yields four retries then Teen.
- Award 1 per band for correct boundaries. Ages 0 and 12 give Family, 13 and 17 give Teen, 18 and 120 give Adult.
- Award 1 each for comparison notes and a 3–5 sentence explanation.

Total /10. Flexible on Saturday, Dec 26, before the quiz. No late penalty for a flexible lab.

---

## Remediation path (below 85% raw)

1. **Quiz Q1–Q3 wrong (chained comparisons, `=` vs `==`):** re-read Lesson 005
   sections 1–2 and Lesson 003 section 3; redo HW-003 tasks 2–3; retest with 5
   fresh chained-comparison / `=`-vs-`==` problems (instructor-generated,
   equivalent difficulty).
2. **Quiz Q4/Q5 wrong (`and`/`or`/`not`, short-circuit):** re-read Lesson 005
   sections 2–3; redo HW-003 tasks 3–5; retest with 4 fresh truth-table
   predictions and 2 short-circuit guard questions.
3. **Quiz Q6 wrong (tracing an if/elif/else chain):** re-do Lesson 004 section 4
   trace on paper; instructor walks one 4-branch chain step by step in next
   class; retest with a fresh 4-value chain trace.
4. **Quiz Q10 / Lab skill below 85% (while loop, validation idiom):** re-read Lesson 006
   sections 2–5; redo HW-003 task 6; one office-hour slot (Mon or Wed, 10 min)
   to debug the cinema advisor together; agree on a weekday resubmission date.

All retests use **fresh, equivalent** questions — never the same items. Attempt
history is kept in `instructor/` records; the latest demonstrated mastery governs
advancement. The original grade stands unless a stated regrade policy applies.
