# Week 1 — Instructor keys, rubrics & remediation

**PRIVATE — not part of the student pack.** Honor system: this folder is a
convenience, not a lock. Do not copy these keys into any student-facing file.

---

## Quiz keys (quiz_week_01.md)

**Q1** `type(3.0)` → `<class 'float'>`. (3.0 is a float even though the value is whole.)
**Q2** `7 // 2` → `3` (floor division, int). `7 / 2` → `3.5` (true division, always float).
Different because `//` discards the fractional part; `/` keeps it.
**Q3** `10 % 3` → `1`.
**Q4** Prints `True`. `5 == 5` evaluates to `True` first; then `x` is bound to that bool.
**Q5** Legal: `_count`, `Name`, `total_price`. Illegal: `7lives` (digit start), `my-var` (dash), `class` (keyword).
**Q6** `False` — floats are binary approximations; `0.1 + 0.2` is `0.30000000000000004`.
**Q7** `a = 1, b = 2` → swap → `a = 2, b = 1` → `a = 4` → `b = 4`. Final: **a = 4, b = 4**.
(Trace: after `b = a`, both names point at the same value 4.)
**Q8** The "box" picture suggests the name *contains* the value. In Python the name is a
**label bound to an object**; two names can point at the same object, and rebind
`x` and the old object still exists (as long as something else points at it).
Accept any answer that distinguishes *name → value* binding from *box containing* a value,
and mentions that rebind does not mutate.
**Q9** `TypeError: can only concatenate str (not "int") to str`. The message names the
two incompatible types.
**Q10** `total = int("42") + 8` (or `total = int("42") + int(8)` — both fine; `int("42") + 8`
preferred). Result is `50`.

### Grading (10 pts, 1 each)
Raw score /10. Check each essential skill separately against 85% before progression. Below 85% → remediation path below.
Mastery is tracked **raw** (no late penalty applies to a timed quiz; it follows the lab on Sat Dec 19).

---

## HW-001 rubric (hw_001.py)

Three runs, 2 points each. The last line must match exactly, including the comma, the
spaces and the two full stops. Questions shown by `input()` can use any wording. Total /6.

- Typing `Ada` and `36` prints `Hello, Ada. In 5 years you will be 41.`
- Typing `Kofi` and `0` prints `Hello, Kofi. In 5 years you will be 5.`
- Typing `Mary Ann` and `95` prints `Hello, Mary Ann. In 5 years you will be 100.`

Common slips: adding 5 to text gives a TypeError, so convert the age with `int()` first;
gluing `"5"` to the age gives `365`; joining text to a number needs `str()` or an f-string.

---

## HW-002 rubric (hw_002.py)

Each task is 1 point for a correct, runnable solution; 0.5 for correct logic with a
trivial error (wrong operator, missing print); 0 for missing or incorrect work without sound logic. Total /6.

- **T1** `print(miles / hours)` → `6.0` (accept `6.0`; `6` via `//` is 0.5 — it's floor division).
- **T2** `print(price * 4)` → `31.96`; `round(price * 4)` → `32` (accept `32.0` or `32`).
- **T3** `print(first + " " + last)` → `Mira Lane`; `print(last + ", " + first)` → `Lane, Mira`.
- **T4** `print(x / y)` → `3.3333333333333335`; `print(x // y)` → `3`; `print(x % y)` → `1`.
- **T5** Use a temporary name as requested. Save a, assign b to a, then assign the saved value to b. Expect `2 1`. Give half credit for a working swap that omits the required temporary variable.
- **T6** `print(n, m)` → `20 10`. (Trace: n=5 → n=10 → m=10 → n=20; m keeps 10.)

### Grading
Raw /6. Late: −5 per started 24 h, cap −30, floor 0 (per POLICIES.md).
5/6 is 83.3%, below mastery. Apply the 85% threshold separately to every essential skill.

---

## Weekend lab rubric (lab_week_01.py)

- Runnable labeled output earns 1.5 points.
- Award 1 each for Celsius identity, Kelvin offset and Fahrenheit scale then offset.
- Award 1 each for documenting Unknown choice and Not a number.
- Award 1.5 for predictions and comparisons. In order expect 32 F, 212 F, −40 F, 36.5 C and 273.15 K. Allow normal floating-point differences.
- Award 2 for the 3–5 sentence reflection.

Total /10. Flexible on Saturday, Dec 19, before the quiz. No late penalty for a flexible lab.

---

## Remediation path (below 85% raw)

1. **Quiz Q1–Q3 wrong (types/arithmetic):** re-read Lesson 002 section 2; redo
   HW-002 tasks 1–4; retest with 5 fresh arithmetic problems (instructor-generated,
   equivalent difficulty).
2. **Quiz Q4/Q5 wrong (= vs ==, names):** re-read Lesson 003 sections 2–3; redo
   HW-002 task 5; write 3 legal + 3 illegal names with reasons.
3. **Quiz Q7 wrong (tracing):** re-do Lesson 003 section 5 trace on paper;
   instructor walks one 5-line trace step by step in next class; retest with a
   4-line trace.
4. **Lab skill below 85%:** one office-hour slot (Mon or Wed, 10 min) to debug together;
   agree on a weekday resubmission date.

All retests use **fresh, equivalent** questions — never the same items. Attempt
history is kept in `instructor/` records; the latest demonstrated mastery governs
advancement. The original grade stands unless a stated regrade policy applies.
