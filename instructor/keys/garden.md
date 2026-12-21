# Garden desk feedback

Instructor copy. Ask for the trace before offering a hint. Accept equivalent solutions. For each G task check the result, reason and proposed check separately. Record the item that needs another try, then vary the synthetic input for retrieval. These workshops carry no grade.

## W1 · Read a garden program

**G1.1.1** The first breaks token formation and the second breaks grammar. The third can run with wrong meaning. CPython compiles valid source to bytecode and interprets it.

**G1.2.1** For example, use `if True:` then indent `print(3 + 4)` and `# print(9)`. The keyword is if, 3 + 4 is an expression and the call occupies an expression statement. Losing the indent leaves no body.

**G1.3.1** Use `"Sam’s plot"`, `False`, `7` and `0.5` for str, bool, int and float. Many decimal fractions must be rounded in binary, so accumulated totals can differ slightly.

**G1.3.2** The first starts with a digit and the second is reserved. The third is legal but use `bed_count = 6` then `before = bed_count`. After `bed_count = 9`, before still refers to six.

## W2 · Calculate a seed order

**G1.4.1** The right side is three, so n becomes nine. Results are −5, 1, 4.5, xx! and True. Unary minus applies before floor division. Multiplication precedes concatenation and the first true comparison short-circuits or.

**G1.4.2** Use `trays = int(input())` and `liters = float(input())` then `print(str(trays * liters) + " L")`. This prints 4.5 L. Two strings cannot be multiplied together.

## W3 · Route a plot request

**G2.1.1** Use `if tools < 3:` for low and a separate `if tools >= 2:` for fits, else wait. Two prints low and fits. Three skips low and prints fits.

**G2.1.2** Group must come first because six also meets the pair test. Then check pair, else single for positive counts. Results are single, pair, group. Without else one has no matching branch.

**G2.1.3** Nest `if trained or guided:` inside `if opened:` for admission. Put `if guided:` at top level for audit. A closed gate skips admission but still logs a guided visit.

## W4 · Trace the watering rounds

**G2.2.1** Initialize count to zero. Use `while (s := input()) != "x":` with `count += 1` inside. Two entries count. Without another read a non-x value could keep the test true forever.

**G2.2.2** The string yields characters so the lines are 11 then 22. The list yields numbers producing 2 then 4. The tuple gives 4 then 2.

**G2.2.3** They yield 1, 4, 7 then 7, 5, 3 then nothing. Stops are excluded and a negative step needs a start above the stop.

**G2.2.4** Loop over rows then counts within each row. Guard print with `if count > 0:`. Row one prints 2 and skips 0. Row two prints 1 then 3.

**G2.2.5** Only one reaches print. Two skips it, three terminates the loop and four is never fetched.

## W5 · Keep independent tray counts

**G3.1.1** Use `[]` and the stated literal. Index 0 gives bed, −1 gives 9 and `[1::2]` gives [7, 9]. Replacing index zero of a full slice leaves bed in the original.

**G3.1.2** After insert the list is [3, 4, 2, 1]. Four is at index one. Removing it and sorting gives [1, 2, 3]. Increment a zero counter twice. Length is three and `4 not in values` is true.

**G3.1.3** Use separate nested literals for both trays and rows. Assign `trays[1][1][0] = 6`. Check `trays[0][1][0]` and `trays[1][0][0]` remain zero.

## W6 · Choose a collection for the job

**G3.2.1** Use `()` and `(2,)`. The reads give 2 and `(("E", 2),)`. Appending to p[1] changes the list. Replacing that slot raises TypeError.

**G3.3.1** Use `set()`, add each name and remove sage. Mint is present once and thyme is absent. Sets do not support positional access, even with one member.

**G3.4.1** Assign by key and use `del d["B"]`. Keys yield A, values yield 3 and items yield ("A", 3). Test `"B" in d` before lookup.

## W7 · Clean and format plant labels

**G3.5.1** For example, put a real line break between Ana’s and mint in triple quotes or use `"Ana’s\nmint"`. Length six, last t, slice `[::2]` gives sru and ro occurs. Item assignment fails because strings are immutable.

**G3.5.2** Left trim keeps two trailing spaces and right trim keeps two leading ones. Both gives mINT tea. Results are mint tea, MINT TEA, Mint tea, Mint Tea, Mint TEA and 5. Use `"-".join(s.split()).replace("tea", "pot")` for mINT-pot. The source stays intact.

**G3.5.3** Use `f"Bed {n + 1}"`, `"Bed {}".format(n + 1)` and `"Bed %d" % (n + 1)` as print arguments. All evaluate the increment before display.

## W8 · Design a reusable order function

**G4.1.1** Use `def double_count(n):` with an indented `return 2 * n`. Before the definition the name is unknown and raises NameError. After it, double_count(3) returns six.

**G4.1.2** Inside `if n > 0:` use `return n, 2 * n`. For three, unpack to a and b and print a + b for nine. Other inputs implicitly return None. A print call cannot deliver the pair for unpacking.

**G4.1.3** The output is A-2!B-4! with no newline. The calls respectively omit name, supply it twice and place an ordinary positional argument after a keyword. The last is a syntax error.

**G4.1.4** Use `def log(bed, count=1, *extra, **notes):`. In `log("A", 2, 3, 4, day=5)` extra is (3, 4) and notes maps day to 5. Loop over extra and notes.items() respectively.

**G4.1.5** The outside value remains 10 because the assignment is local. Declare `global visits` before the assignment to change it to one. That hidden dependency makes independent tests harder.

## W9 · Handle damaged count files

**G4.2.1** In order, ValueError, ZeroDivisionError, IndexError, KeyError, TypeError and NameError. Each interrupts execution and skips subsequent statements in that try suite.

**G4.2.2** Catch ValueError for bad and IndexError for range. Output lines are B, bad, range and A. Success bypasses both handlers and a handled failure allows the next turn.

**G5.1.1** Open a synthetic file with w, then a, then r. Use write with no line breaks and read() for AB. A second w truncates to B alone. Reading first raises FileNotFoundError. Each context closes its handle.

## W10 · Import tools for a seed draw

**G5.1.2** Use `csv.writer(stream)` and write two rows, then seek to zero. Use `reader = csv.reader(stream)`, skip the header with next(reader) and print `int(next(reader)[1]) + 1` for 13. Naive splitting creates an extra field.

**G5.2.1** The library already handles quoted delimiters and escaping. Refer to `csv.reader` through the imported module name. Importing csv alone does not bind a separate reader name.

**G5.2.2** After `import math` the three calls give 4, 3, 3 then −3, −4, −3. Trunc moves toward zero. `math.sqrt(25)` gives 5.0.

**G5.2.3** Import random, seed with a fixed integer and call `random.random()`, `random.choice(beds)` and `random.sample(beds, 2)` in that order. The fraction is in [0, 1). The single bed may appear in the pair because the calls are separate.
