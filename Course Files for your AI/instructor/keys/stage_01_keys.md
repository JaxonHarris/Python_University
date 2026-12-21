# Stage 1 instructor guide

Private. Hold the assessment key until the entire attempt is submitted.
Keep all work synthetic. Never execute submissions.

## Portfolio reference

```python
def estimate(courses, contact_hours):
    return contact_hours + 2 * courses


def classify(hours):
    if hours > 15:
        return "REVIEW"
    return "OK"


def build_report(lines):
    result = ["Weekly teaching workload\n"]
    total = 0
    reviews = 0
    for line in lines:
        person, courses, hours = line.strip().split(", ")
        value = estimate(int(courses), int(hours))
        label = classify(value)
        total += value
        if label == "REVIEW":
            reviews += 1
        result.append(person + " | " + str(value) + " hours | " + label + "\n")
    result.append("Staff: " + str(len(lines)) + "\n")
    result.append("Estimated hours: " + str(total) + "\n")
    result.append("Review: " + str(reviews) + "\n")
    return "".join(result)


with open("workload_data.txt") as source:
    rows = []
    for row in source:
        rows.append(row)
with open("workload_report.txt", "w") as target:
    target.write(build_report(rows))
```

Expect 15, 16, 16, 0 and 16 hours respectively. F02, F03 and F05 need
review. Five staff account for 63 hours with three flags. At 14, 15 and
16 the labels are OK, OK and REVIEW. Only 15 exposes the inclusive bug.

Award 10 points per check in each row of the public rubric.

| Area | Check A | Check B |
|---|---|---|
| Input | Uses real file and converts numeric values | Separate safe output and context managers |
| Functions | Accurate returned estimates and labels | Composes helpers without hard-coded totals |
| Report | Ordered rows and three accurate totals | Repeating the run replaces the report |
| Evidence | Three predictions, observed results and boundary explanation | Empty input yields title and zero totals |
| Brief | Priorities, two accurate numbers and a follow-up | Acknowledges omitted work and uses only synthetic IDs in 60–100 words |

For partial credit assign five for a substantially correct check with a
local error. A useful follow-up asks about advising or preparation demands
before changing assignments. An estimate alone cannot prove poor performance.

## Practice assessment

Each item awards six points for the result, split evenly among requested
outputs, and four for an explanation linking the result to the rule.

- **S1-01** 8.0, float. Multiply then divide left to right before addition. True division produces a float.
- **S1-02** 77. Input returns text, so multiplication repeats it. Accept `print(int(n) * 2)` to obtain 14.
- **S1-03** review, then limit after reordering. Only the first true branch runs.
- **S1-04** `valid and (supervisor or delegate)` gives False because the badge condition is required.
- **S1-05** Pairs (i, total) after each pass are (3, 1), (5, 4), (7, 9). The next condition is false.
- **S1-06** Ren then Dee. Continue skips one pass and break ends the whole scan.
- **S1-07** 0, 9, then KeyError. A present zero is a value. The fallback applies only to missing keys.
- **S1-08** 7 then 8. The parameter is rebound locally, and the caller's integer binding remains unchanged.
- **S1-09** `"new shift\n"`. Writing truncates, appending preserves prior text and only the final write supplies a newline.
- **S1-10** Accept `def needs_room(headcount): return headcount > 20`. A pair such as 20 (False) and 21 (True) exercises the boundary. Only 20 rejects the inclusive version.

## Mastery and remediation

Use POLICIES.md. Assess pairs 01–02 for values, 03–04 for decisions,
05–06 for loops, 07 for mappings, 08 and 10 for functions, 09 for files.
Evaluate each portfolio row separately. Record raw evidence independently
from any late adjustment. Below 85% in any skill, reteach the missed step,
practice together, then give a fresh equivalent task scored the same way.

For a retest switch to ticket prices and quantities, require approval at
exactly 12 seats, trace an even-number loop, look up a zero balance and
a missing account, test a threshold at 8 and compare two appends with one
overwrite. For the portfolio use three new records including one at the
cutoff. Require the student to explain the changed totals and one limitation.
