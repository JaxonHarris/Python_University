# Private guide · Stage 2 inventory

Use after a genuine attempt. Keep the reference implementation and checks private. Never load a learner submission into the build checks. Review the learner's explanation and their own test evidence. The private reference is [stage_02_inventory.py](stage_02_inventory.py). The [verification suite](../../checks/test_inventory.py) exercises a pinned copy of that implementation in fresh temporary folders.

## Independent reconciliation

The fixture has 50 data records. Rows 1–40 are valid. Records 41–50 fail in order on zero ID, negative quantity, fractional quantity, missing branch, missing quantity, unknown branch, non-ASCII digits, short row, extra field and overlength ID. Require `accepted=40 rejected=10 groups=32`. The first five rows create four groups. Main item 2 receives 3 and then 1. West item 2 remains present at zero. Bay, East item 2 has 6.

| Branch | Groups | Quantity |
|---|---:|---:|
| Bay, East | 9 | 43 |
| Main | 12 | 1,000,050 |
| West | 11 | 69 |
| Total | 32 | 1,000,162 |

The unusually large Main batch tests the input boundary. Do not infer the rejected quantity or recommend moving stock from these totals alone. A strong note reports the accepted total and excluded record count, flags uncertainty and asks for verification of the outlier and a corrected batch. The first output data row must retain CSV quoting around Bay, East. Check numeric order of 2 and 10. Combining by item alone can preserve total quantity and still destroy attribution.

## Rubric and fresh checks

Use the five 20-point rows in the project brief. Award partial credit only for demonstrated evidence. Preserve the original grade and attempt history. Below 17 raw points in a skill, explain the misconception, practice on a smaller case and use a new equivalent check.

| Skill | Evidence to inspect | Fresh retest |
|---|---|---|
| Validation | 6 points for parsing/header, 10 for field rules, 4 for continuation | Compare a blank line, zero-padded zero ID, seven-digit quantity and a valid following row. |
| Transformation | 8 for branch and normalized ID, 6 for sums and zeros, 6 for reconciliation | West item 4 with 0, Main item 04 with 6 and Main item 4 with 9 yield two groups and 15 units. |
| CLI | 4 for argument handling, 6 for exact CSV, 6 for preservation, 4 for errors | Try an occupied destination, invalid UTF-8 source and a missing parent folder. Check status and original bytes. |
| Testing | 8 for independent cases, 6 for isolated file integration, 6 for repeatability and defect evidence | On paper replace addition with assignment. Identify a test that fails and calculate the incorrect result. |
| Communication | 6 for reproducibility, 8 for manager note, 6 for privacy | Explain a batch with no accepted rows. Distinguish zero verified stock from absence of usable evidence. |

Exclusive creation prevents replacing a file. A device failure during writing could still leave a partial new file. The assignment requires preflight input handling and preservation of prior files. Crash-safe publication is a later engineering topic.
