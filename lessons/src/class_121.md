---
format: deep
prereq: Lesson 119 (required and permitted fields), Lesson 120 (distinctive combinations) and Lesson 118 (following a field through copies).
recall-answer: Grouping by branch gave two groups of two, but grouping by the **pair** gave **two singleton groups** (`Bay AM` and `Bay PM`) and one pair at Hill. A singleton is one **row** in the sample, so it does **not** prove that one person is involved: one visitor could produce many events, and the count is only a prompt for review.
recall-check: ["two|2", "\\bno\\b|not|doesn|isn|never|row|event"]
---
**What you'll be able to do after this lesson**

- Start a report from the decision it supports and work backward to the fields it needs.
- Tell projection, which selects fields, from aggregation, which combines observations.
- Build a new report row with a dictionary comprehension over an approved list of field names.
- Reject a missing, Boolean, text or negative count, and an unrecognized branch, without printing the whole record.
- Test the entire output dictionary and confirm that the source row is unchanged.

**Recall · 2 minutes** In Lesson 120, four invented events were grouped first by branch and then by the `(branch, shift)` pair. How many singleton groups did the pair grouping produce, and does a singleton prove that exactly one person is involved?

Use 19 minutes for the explanations, predictions and guided examples. Leave seven minutes to practice on your own and two for the exit ticket.

## 0 · The scenario: the smaller report

Lesson 119 separated an **optional permitted** field, which a rule allows but a report may not need, from a **required** field, which the report cannot do without. Meridian Library needs only a branch code and a visit count to staff the desk tomorrow. Nothing else in the source row helps that decision.

Today you'll build a new report row that carries exactly those two fields and rejects values that would mislead the person planning the desk.

## 1 · Start from the decision

**Data minimization** asks what information is necessary for the intended task. Start with the output the analyst needs and work backward. If daily totals are enough to plan staffing, the report should not carry event-level tokens. Where possible, compute the totals near the source, so the analyst never receives individual events at all.

Two operations are easy to confuse:

- **Projection** selects fields. Taking `branch` and `visits` from a record that is already a daily summary is projection: one row in, one smaller row out.
- **Aggregation** combines observations. Counting individual visit events per branch is aggregation: many rows in, one total per group out.

A projection alone cannot turn raw events into a reliable daily total. If the rows you receive are individual events, you need to count or sum them first, and that step belongs as close to the source as the owner allows.

**Predict.**

```quiz
Thirty event rows, each with a branch and a token, become one visit count per branch. Which operation is that?
* Aggregation: it combines many observations into one summary per group
- Projection: it selects the `branch` field
- Neither: counting is only a reporting format
```

```quiz
A daily summary row already holds `branch`, `visits` and `trace`. Keeping only `branch` and `visits` is which operation?
* Projection: it selects fields from one row
- Aggregation: it reduces the size of the row
- Data minimization, which replaces both operations
```

## 2 · Select the permitted shape

The source below has already counted the visits. Predict what happens to the `trace` field, then decide whether a Boolean count should pass. Predict both printed lines.

```python
def staffing(row):
    if row.get("branch") not in ("Bay", "Hill"):
        raise ValueError("branch")
    count = row.get("visits")
    if type(count) is not int or count < 0:
        raise ValueError("visits")
    return {k: row[k] for k in ("branch", "visits")}

source = {"branch": "Bay", "visits": 0, "trace": "T7"}
report = staffing(source)
print(report)
print("trace" in source, "trace" in report)
```

The output is `{'branch': 'Bay', 'visits': 0}`, then `True False`. Zero visits is valid: it is a measured count that happens to be zero. The original `trace` remains in the source only; the report never receives it.

The last line is a **dictionary comprehension**. It builds a brand-new dictionary from the names in the tuple, so it lists the fields that may leave, not the ones that must stay behind. A field the source adds next month is simply never selected. Compare a copy-and-delete approach, `report = dict(row)` followed by `del report["trace"]`: it removes only the field you knew about, and any new field leaks into the report.

`row.get("visits")` returns `None` when the key is missing, and `type(None) is not int`, so the check fails safely instead of crashing. An exact type check also rejects `True`. `bool` is a subclass of `int`, so `isinstance(True, int)` is `True`, but `type(True)` is `bool`, not `int`.

The new dictionary holds immutable scalar values: a string and an integer. If you selected a whole **nested** dictionary, the comprehension would copy only the outer level. The report would refer to the very same inner dictionary as the source, so it might still carry unnecessary detail, and a change made through either one would show in both.

**Predict.**

```quiz
What does `staffing({"branch": "Bay", "visits": True})` do?
* Raises `ValueError("visits")`, because `type(True)` is `bool`, not `int`
- Returns `{'branch': 'Bay', 'visits': True}`
- Returns `{'branch': 'Bay', 'visits': 1}`
```

```quiz
The source team adds a `"phone"` field to every row. What does today's `staffing` return for such a row?
* The same two fields: the comprehension selects only `branch` and `visits`
- A row that also contains `phone`
- A `KeyError`, because `phone` is not expected
```

## 3 · Challenge the input

Trace three bad inputs through `staffing` and identify the line where each one fails:

- **An absent count**, such as `{"branch": "Bay"}`. `row.get("visits")` gives `None`, and the type check raises `ValueError("visits")`. A missing count does not mean the desk received no visits: missing says the measurement is unknown, while zero asserts a measured absence. Substituting zero would plan staffing on a number nobody observed.
- **The string zero**, `"0"`. It looks like a count, but its type is `str`, so the same check rejects it. Converting text is a separate, explicit decision for the source owner.
- **An unrecognized branch**, such as `"Pier"`. The first check raises `ValueError("branch")`. A new branch may be perfectly legitimate, but adding it is a change to the approved directory, which its owner must make. The function should not guess.

When a row fails, the person fixing it needs to know **which field** failed, not the whole record. Propose a diagnostic message that names the failing field and, at most, the field names present, without printing any values such as a trace token.

**Predict.**

```quiz
`staffing({"branch": "Bay"})` runs. What happens?
* `ValueError("visits")`: the missing count is unknown, not zero
- It returns `{'branch': 'Bay', 'visits': 0}`
- A `KeyError` from the comprehension
```

```quiz
A row selects a nested field, `{"desk": {"staff": ["Ana"]}}`, with the same comprehension style. After `report = {k: row[k] for k in ("desk",)}`, what is `report["desk"] is row["desk"]`?
* `True`: only the outer dictionary is new, so the inner one is shared
- `False`: a comprehension copies every level
- An error: nested values cannot be selected
```

## 4 · Worked example: one projection, five incoming rows

The same `staffing` function now meets five rows. Each failure prints the reason and only the **names** of the fields present. Predict all six lines, then press **Show example output**.

```runbox
# Worked example: one projection, five incoming rows
def staffing(row):
    if row.get("branch") not in ("Bay", "Hill"):
        raise ValueError("branch")
    count = row.get("visits")
    if type(count) is not int or count < 0:
        raise ValueError("visits")
    return {k: row[k] for k in ("branch", "visits")}

cases = [
    {"branch": "Hill", "visits": 4, "token": "Q1"},
    {"branch": "Bay", "visits": True},
    {"branch": "Bay", "visits": "0"},
    {"branch": "Bay"},
    {"branch": "Pier", "visits": 2},
]
for row in cases:
    try:
        print("ok", staffing(row))
    except ValueError as err:
        print("rejected", err, "| fields:", sorted(row))
print(len(cases[0]), "fields still in the first source row")
```

```output
ok {'branch': 'Hill', 'visits': 4}
rejected visits | fields: ['branch', 'visits']
rejected visits | fields: ['branch', 'visits']
rejected visits | fields: ['branch']
rejected branch | fields: ['branch', 'visits']
3 fields still in the first source row
```

Only the Hill row passes, and its `token` stays behind. The Boolean, the text and the missing count all fail on the visits check, and the diagnostic shows which fields existed without revealing their values. `Pier` fails first on the branch check, so its valid count is never examined. The last line confirms that projecting a row did not remove anything from the source: the function builds a new dictionary and leaves its input alone.

Now add `{"branch": "Hill", "visits": -1}` and `{"branch": "Bay", "visits": 3.0}` to the end of `cases`, and predict their two lines before you run it.

## 5 · Minimal reports on one card

**Predict.**

```quiz
Why does a test that checks only `set(report) == {"branch", "visits"}` miss a branch whose value is a whole sentence?
* It checks the key names, not the values, so a wrong value still passes
- It would catch it, because the sentence adds a new key
- Sets cannot hold the key `branch`
```

| Idea | Code or example | What it guarantees |
|---|---|---|
| projection | `{k: row[k] for k in ("branch", "visits")}` | a new row with only the listed fields |
| aggregation | counting events per branch | one total per group, computed near the source |
| allow-list of values | `row.get("branch") not in ("Bay", "Hill")` | unknown or missing branches are rejected |
| exact integer | `type(count) is not int or count < 0` | rejects `None`, `True`, `"0"` and negatives |
| shallow selection | a nested dictionary in the report | still shared with the source, so review its contents |

The rule for the day: **list the fields that may leave, build a new row from that list, and reject any value you cannot trust instead of guessing it.**

**Independent practice** Write a test that adds an unexpected field to a source row, compares the **entire** output dictionary with the expected one, and verifies that the source still equals a copy taken before the call. Then test a row whose branch is a sentence, such as `"Bay branch, closed early"`. Explain in a comment why checking only the output's key set would miss this error, and why the source row still needs its own retention decision.

## 6 · Exit ticket

In two or three sentences: **Distinguish projection from aggregation in one example. Give one reason the original source still needs a separate retention decision.** Save your answer to `submissions/lesson_121_exit.txt`.

## 7 · Before next class

**Reading** (free, official, about 10 minutes): [Dictionaries](https://docs.python.org/3.12/tutorial/datastructures.html#dictionaries) in the Python tutorial. Find the example that builds a dictionary with a comprehension, and the note on what `list(d)` returns. Pairs with Sections 2 and 4.

**Coming up:** HW-044, a staffing projection, is due **{date:homework-HW-044}, 11:59 p.m. CT**; its `project` function applies today's checks to a list of rows. On {date:class-L122}, continue with [Lesson 122: calculate the review date](class_122.html).

Python 3.12 · Dictionary comprehensions | https://docs.python.org/3.12/tutorial/datastructures.html#dictionaries
