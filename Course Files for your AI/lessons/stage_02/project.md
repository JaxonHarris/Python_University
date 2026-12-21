# Stage 2 portfolio · Meridian Library inventory

**Decision to support.** Three fictional branches need an inventory report before moving stock between sites. Several deliveries may share an item code. A zero is evidence that someone counted a shelf. A malformed quantity gives no reliable count. Produce a summary a manager can interpret without seeing the rejected records.

**Conditions.** Open-book, individual work after Pack 13 and the [associate workshops](README.md). Allow four work periods of 45–60 minutes. Use only the standard library and synthetic files. This project practices secure development, privacy and executive communication for independent study.

## Set up

`meridian_lib.py`, `test_meridian_lib.py` and `inventory.csv` are open as tabs. The starter tests fail on purpose until you replace the TODOs.

| To do this | In the dashboard |
|---|---|
| Show the command's help | Type `--help` in **Arguments**, then **Run** |
| Summarize the batch | Type `--input inventory.csv --output summary.csv` in **Arguments**, then **Run** |
| Run the unit tests | **Run tests** |

Run always runs the Python file whose tab is open. A file your program creates, such as `summary.csv`, shows up as a new tab. Click the ✕ on that tab to delete the file.

## 1 · Decide which rows count

Use csv.reader on UTF-8 input with `newline=""`. The first record must be exactly the three fields `Branch,ItemID,Quantity` in that order, including capitalization. A missing or different header fails the batch. Assume well-formed CSV quoting in the supplied exercises.

For each following record, require exactly three fields. Strip outer whitespace on each. Branch must be `Main`, `West` or `Bay, East` with exact case. The comma in the last name is part of one quoted field. Both numeric fields must contain one through six ASCII digits before conversion. Leading zeros are allowed within that width. ItemID must be positive and quantity may be zero. Reject signs, decimals, internal spaces and non-ASCII digits.

Reject each bad data row once even if several rules fail. Count a blank data line as one rejection. Continue with the next record. A header alone is valid. Keep the input unchanged. Do not write a rejection log.

## 2 · Summarize the batch

Use the starter function names and return shapes. Each distinct pair of cleaned branch and numeric item ID gets one output record. Add quantities for repeated pairs even when two valid rows look identical. Keep the pair when its total is zero. The six-digit limit applies to input fields only. Never combine two branches just because they use the same item ID.

For a tiny example, suppose Main receives 2 units of item 07 and 3 of item 7, while West reports zero for 7. Expect two groups. Main has 5 units and West has 0. Add one invalid record by hand. Predict what changes.

Check two invariants. Accepted plus rejected must equal the number of data records. The sum of group quantities must equal the sum of accepted quantities. Explain why those checks alone could miss an incorrect merge between branches.

## 3 · Deliver a repeatable command

Require `--input` and `--output` paths with argparse. Keep import free of argument parsing and file operations. Finish reading the batch before opening the output. Use exclusive creation, UTF-8, `newline=""` and csv.writer with `lineterminator="\n"`. Write the original header followed by groups sorted by ascending branch name then ascending numeric ID. Write integers without padding. A valid batch with no accepted rows produces a header only.

On success, print exactly one line in this format, replacing the letters with decimal counts.

```text
accepted=A rejected=R groups=G
```

Count accepted rows before grouping. For a missing input, invalid header, unreadable input, existing output or unwritable destination, use `parser.error` with a short distinct reason. For these file failures return status 2 with no success line. Never include paths or source rows in your own diagnostics. Reject a request that uses the source as the destination. Preserve existing files. A failed read must leave no new report. Use a new destination for each successful run.

## 4 · Demonstrate and explain

Write at least eight independent unittest methods. Include a quoted branch, repeated IDs with different padding, an ID at two branches, a valid zero, boundary lengths, multiple kinds of rejection followed by a valid record, header-only input, wrong or absent headers and an existing destination. Combine related cases in one method if you explain each expectation. Include one end-to-end test.

For file tests the starter supplies TemporaryDirectory. Treat its path as a scratch folder that exists only during the with block. Write only new fictional fixtures there. Use `self.assertRaises(SystemExit)` when testing parser errors and inspect the exception's code. Do not point cleanup routines at other folders.

Run the supplied 50-record batch twice to different filenames. Compare the output bytes and verify that reusing a destination fails without changing it. Record the arguments you ran with, the results, the test count and one defect your checks caught. On paper trace the first five rows to explain your key choice. A paper trace can guide development, but the final portfolio requires runnable code and tests.

## Submission and scoring

Submit your two completed Python files, one synthetic summary and a short README. Add the README with **＋ file** and name it `README.md`. It should include reproduction steps, evidence above, any assistance used and a 100–150 word note to the manager. State the quantity counted, how many rows were rejected, what uncertainty remains and the next verification step before a transfer. Keep local paths and raw rejected data out of the note.

| Essential skill | Points | Evidence |
|---|---:|---|
| Validation | 20 | CSV and header 6, field rules 10, continued processing 4 |
| Transformation | 20 | Pair identity 8, addition and zeros 6, accounting 6 |
| Reliable CLI and output | 20 | Arguments and import 4, ordering and format 6, preservation 6, errors 4 |
| Testing | 20 | Independent cases 8, file integration 6, repeatability and regression 6 |
| Communication and privacy | 20 | Reproduction 6, decision note 8, minimal disclosure 6 |

This project belongs to the projects category. [Course policies](../../POLICIES.md) require 85% raw mastery per essential skill. Use a targeted revision and fresh equivalent check for any skill below 17/20. Keep prior attempts.

Review [Pack 11](../week_11/README.md), [Pack 12](../week_12/README.md) and [W7](streams.md) if you need a refresher.
