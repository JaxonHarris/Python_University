# Portfolio 1 | The chair's workload report

**Open-book · 90 minutes, flexible · After the Stage 1 practice lesson**

The chair of Meridian College's fictional Computational Arts department has
one hour to review next term's staffing. Which assignments need a conversation
first? Produce a short report the chair can read without opening your program.
All records and planning rules are synthetic.

## 1. Prepare a working folder · 10 minutes

Create a copy of [workload.py](workload.py) and a plain text file named
`workload_data.txt` alongside it. Copy these five rows exactly.

```text
F01, 3, 9
F02, 4, 8
F03, 2, 12
F04, 0, 0
F05, 3, 10
```

Each row contains a unique staff ID, course count and total weekly contact
hours. Contact hours already cover all courses. Assume well-formed rows
and nonnegative whole numbers. The same program must handle other row counts.

## 2. Calculate and classify · 25 minutes

The chair budgets two preparation hours per course. Estimated weekly hours
equal total contact hours plus that preparation allowance. Flag a record
as REVIEW only when estimated hours exceed 15. Use OK otherwise.

Write one function that returns estimated hours and another that returns
the label. Before processing the file, compare expected and actual labels
for 14, 15 and 16 hours. Record each prediction and result in `checks.txt`.
Explain which check would catch an accidental change from > to >=.

## 3. Produce the report · 30 minutes

Use separate with blocks for reading and writing. Convert numeric fields
to integers. Pass the raw lines to a report function that uses both helpers
and returns one string. Preserve input order and leave the source intact.
Replace `workload_report.txt` each run. Its first line should be a descriptive
title. Follow with one row per staff member, then the three totals below.
This example shows the layout with a different record.

```text
Weekly teaching workload
F99 | 11 hours | OK
Staff: 1
Estimated hours: 11
Review: 0
```

Re-run the same input and check for duplicates. Try an empty input file.
Keep the title and all three totals in that case. Restore the original data
and regenerate your report.

## 4. Brief the chair · 15 minutes

In `brief.txt`, write 60–100 words. Identify the records you would review
first, cite two numbers from the report and propose one follow-up question.
Explain one limitation of using scheduled hours to measure workload. Use
only synthetic IDs. A review flag alone cannot establish unfairness or poor
performance.

## 5. Package your work · 10 minutes

Submit your program, original synthetic input, regenerated report, checks
and brief together as Portfolio 1. Keep the five filenames above. Leave
private student or staff records out of the project.

| Criterion | Points |
|---|---:|
| Correct input, numeric conversion and safe file handling | 20 |
| Functions, estimates and review rule | 20 |
| Report order, totals and repeatability | 20 |
| Predictions, boundary checks and empty-file evidence | 20 |
| Clear, evidence-based brief and privacy | 20 |
