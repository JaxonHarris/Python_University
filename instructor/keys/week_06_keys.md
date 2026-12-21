# Pack 6 · Private instructor guide

Keep the key outside learner materials. Inspect submissions without executing
them. Score each skill before applying the course late policy.

## HW-009 · 20 points

```python
def total_by_site(rows):
    result = {}
    for name, count in rows:
        result[name] = result.get(name, 0) + count
    return result


def busy_sites(totals, minimum):
    return [name for name, count in totals.items() if count >= minimum]


def below_target(totals, minimum):
    return {name: minimum - count for name, count in totals.items() if count < minimum}
```

Expect Oak 7, Lake 1 and Elm 7 in that order. Oak and Elm meet the target.
Lake needs 6. A lone zero is still a recorded branch. Empty input gives two
empty dictionaries and an empty list across the three calls.

Award 6 for accumulation (2 each for safe first lookup, correct addition and
preserving inputs), 4 each for the two comprehensions (2 for correct selection
and 2 for the output shape and values), 1 for linked calls and 1 per check.
Award 2 for explaining replacement of repeated keys.

## Lab · 40 points

```python
def summarize(lines, sites):
    totals = {}
    rejected = 0
    for row in lines:
        if not row.strip():
            continue
        fields = row.split("|")
        if len(fields) != 2:
            rejected += 1
            continue
        name, text = fields
        name = name.strip()
        text = text.strip()
        if name not in sites or not text.isdecimal() or len(text) > 3:
            rejected += 1
            continue
        totals[name] = totals.get(name, 0) + int(text)
    return totals, rejected


def report_text(totals, rejected):
    rows = [name + "|" + str(n) + "\n" for name, n in totals.items()]
    busy = [name for name, n in totals.items() if n >= 10]
    rows.append("Busy|" + str(len(busy)) + "\n")
    rows.append("Rejected|" + str(rejected) + "\n")
    return "".join(rows)


with open("batches.txt", encoding="utf-8") as source:
    totals, rejected = summarize(source, {"Oak", "Lake", "Pine"})
with open("closing.txt", "w", encoding="utf-8") as target:
    target.write(report_text(totals, rejected))
```

Expected file

```text
Oak|10
Lake|0
Pine|11
Busy|2
Rejected|3
```

Award 2 each for blank handling, field count, trimming, approved site and
quantity checks. Award 4 each for repeated totals and first-seen order with
zero preservation. Award 4 each for exact report rows and summary counts.
Award 2 each for separate managed files, UTF-8 and replacement behavior.
Award 2 each for the three edge checks and the privacy rationale.

Blank input still gets both summary lines at zero. A bad name paired with
a bad quantity increments rejected once. Exactly ten qualifies as busy.
Accept a rationale that connects approved output fields to reduced exposure.

## Quiz · 20 points

1. First line `0 0`, then `True False`. Looking up a fallback does not insert B.
2. W 3, then W 3 and E 1, then W 5 and E 1. Use +1 instead of +n to count batches.
3. Only W 2 survives because each pass starts over.
4. `[6, 12, 6]`. Each passing n is multiplied after the filter succeeds.
5. `{'Blue': 0}`. The final value for Blue replaces the earlier one.
6. `{site: n for site, n in totals.items() if n < 4}`. Four is excluded by strict comparison.
7. Three strings Bay, 2 and 3. Require exactly two fields before ordinary pair unpacking.
8. Only 007 passes. The minus sign, empty field and fourth digit respectively fail. Check first to avoid conversion errors and enforcing the limit too late.
9. A second full copy would appear. Use `with open("summary.txt", "w", encoding="utf-8") as out:`.
10. Check names against the approved set and exclude rejected text. Increment a rejection counter and report only the count with approved totals.

## Recovery

One point per result and one per explanation. Track Q1–3 as aggregation,
Q4–6 as comprehensions and Q7–10 as safe file reporting. Below 85% on
an essential skill, model the missed step, practice on a fresh row and
retest using a different fixture and the same point split.

- Trace a key that returns after two other keys. Retest with two zero deliveries.
- Expand a filtered comprehension into an explicit loop. Retest with a new boundary and one duplicate key.
- Mark the first failed guard for each invalid row. Retest on padded fields, a missing delimiter and a repeated invalid label that must never reach the output.
