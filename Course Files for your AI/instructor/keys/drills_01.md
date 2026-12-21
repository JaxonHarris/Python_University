# Stage 1 theater practice · Instructor feedback

Hold until an attempt. Review the reasoning, accept equivalent solutions and ask for a new boundary case. These are ungraded exercises.

## D1-01 · 1.1.1 · Language layers

**D1-01a** An unclosed quote prevents token formation. The mistaken total is a semantic error and can run to completion.

**D1-01b** Compilation checks structure and produces instructions. The zero divisor can arise only when the instructions run.

## D1-02 · 1.2.1 · Block structure

**D1-02a** Use `if rehearsal:` with an indented `print("quiet")` and then an unindented `print("exit")`. The last call belongs to the outer block.

**D1-02b** Use `pass` at the required indentation. A comment alone does not provide an executable statement.

## D1-03 · 1.3.1 · Ticket literals

**D1-03a** Use `"07"`, `True` and `12.5`. The string retains its leading zero.

**D1-03b** Binary floats approximate 0.1. Accumulate ten integer cents per charge and display the final amount in dollars.

## D1-04 · 1.3.2 · Meaningful names

**D1-04a** Use `ticket_count` to avoid subtraction and `show_count` to avoid an initial digit. Assign the count separately.

**D1-04b** It refers to 18 because case distinguishes bindings. Similar-looking names can conceal a typo.

## D1-05 · 1.4.1 · Arithmetic choices

**D1-05a** Use `26 // 6` for four and `26 % 6` for two. Four groups cover 24 rows.

**D1-05b** `(2 + 4) * 3` gives 18. Multiplication binds first in the original, giving 14.

## D1-06 · 1.4.2 · Console labels

**D1-06a** Use `used = int(input())` then `print(40 - used)` for 25. Input initially returns text.

**D1-06b** Use `print("A", 9, sep="-", end="")`. The separator goes between arguments and end controls the trailing text.

## D1-07 · 2.1.1 · Threshold tests

**D1-07a** Test `sold >= 12`. Print go inside the true branch and wait in else. Eleven waits and twelve goes.

**D1-07b** Nothing prints for equality. Add an else printing on time for the other cases.

## D1-08 · 2.1.2 · Choose one rate

**D1-08a** Test `age < 5` first, then `elif age < 18:`, else regular. Five is youth and 18 is regular.

**D1-08b** Each if starts a new decision. Use elif for the second check so an earlier match ends the chain.

## D1-09 · 2.1.3 · Inside the venue

**D1-09a** Use `opened and (has_pass or ticket)`. A false opened flag blocks either credential.

**D1-09b** Compare a member and a nonmember with the same qualifying age. The nonmember skips the inner test regardless of age.

## D1-10 · 2.2.1 · Sentinel loops

**D1-10a** Initialize n to zero. Use `while (line := input()) != "end":` with indented `n += 1`. An immediate sentinel yields zero.

**D1-10b** The count moves away from zero. Use `seats -= 1` to reach zero in four updates.

## D1-11 · 2.2.2 · Visit each seat

**D1-11a** The lengths are two and one. After the nonempty loop code still holds B.

**D1-11b** Initialize a counter to zero and increment only when the current character equals A. Three positions match.

## D1-12 · 2.2.3 · Step and stop

**D1-12a** Use `range(2, 13, 2)` and `range(12, 1, -2)`. Neither stop is included.

**D1-12b** Equal endpoints with a default step produce an empty range. A zero step raises ValueError when the range is constructed.

## D1-13 · 2.2.4 · Print the grid

**D1-13a** Use a row loop around `for seat in range(1, 4):` and print row joined to str(seat). After A1 through A3 comes B1.

**D1-13b** Three per stage, so six total. The inner loop starts over at each stage.

## D1-14 · 2.2.5 · Stop or skip

**D1-14a** Continue skips the remaining body for C. Break would end the loop and pass would still reach the processing line.

**D1-14b** Break exits the current seat loop after one. Continue would keep searching and find four too.

## D1-15 · 3.1.1 · Program list

**D1-15a** The first gives Sun and Ice. Starting from the end and stepping backward by two gives Fog and Sun.

**D1-15b** Use `shows[:-1]`. The slice builds a new list, so append changes its length alone.

## D1-16 · 3.1.2 · Sorted seats

**D1-16a** Use `ordered = sorted(seats)` and `seats.index(2)`. The result is [2, 5, 8] and index one in the unchanged original.

**D1-16b** Use `insert(1, 2)`, `append(4)` and `del seats[0]`. This leaves [2, 3, 4].

## D1-17 · 3.1.3 · Seating grids

**D1-17a** Both rows reference the same inner list. Use `[[0] * 3, [0] * 3]` to build each row separately.

**D1-17b** Use `shows[0][1][2] = True` because each human position starts one above its Python index.

## D1-18 · 3.2.1 · Tuple tickets

**D1-18a** Write `(7,)`. Parentheses alone group the integer expression. The comma forms the tuple.

**D1-18b** `record[1][-1]` reads the last coordinate. The inner tuple prevents replacing that slot directly.

## D1-19 · 3.3.1 · Distinct patrons

**D1-19a** `len(set(codes))` gives three. A set suppresses duplicates and has no positional indexing.

**D1-19b** Create `set()`, call `add("T")` then `discard("T")` twice. Discard tolerates absence.

## D1-20 · 3.4.1 · Sales mapping

**D1-20a** Use `sales = {"M": 8, "T": 3}` and `sales["T"] += 2`. Iterate `for day, count in sales.items():` to display M 8 then T 5.

**D1-20b** Use `25 in sales` for a numeric key and `25 in sales.values()` for a value. The first is false if balcony is the sole key.

## D1-21 · 3.5.1 · Text on tickets

**D1-21a** Use `"Act\nScene"`. Three letters plus a newline plus five letters gives nine characters.

**D1-21b** `s[-2:]` gives EE and `"TIN" in s` is true. Strings cannot be modified by assigning individual positions.

## D1-22 · 3.5.2 · Clean the billing

**D1-22a** Use `raw.strip().replace(" / ", "-").upper()`. Each transformation returns another string.

**D1-22b** Use `"/".join(s.split(":"))` for row/seat/price. The position is four and find returns −1 for a missing word.

## D1-23 · 3.5.3 · Receipt formatting

**D1-23a** Use `f"T-{n:04d}"`. Four is a minimum width, so 12000 retains all five digits.

**D1-23b** Use `"Row {}".format(row)` and `"Row %s" % row`. Each replaces a placeholder with the string C.

## D1-24 · 4.1.1 · Reuse a decision

**D1-24a** Define `def is_full(remaining):` with an indented `return remaining == 0`. Zero returns True and one returns False.

**D1-24b** The second binding must exist when execution reaches that reference during the call. The first definition alone does not run its body.

## D1-25 · 4.1.2 · Return a pair

**D1-25a** Use `return n // 4, n % 4` and `groups, left = split(19)`. The values are four and three.

**D1-25b** The call implicitly returns None. Replace the display statement with `return "sold out"` to give the caller text.

## D1-26 · 4.1.3 · Default tickets

**D1-26a** Use `def book(title, copies=1):` with calls `book("Fog")` and `book("Fog", copies=3)`. Only omission uses the default.

**D1-26b** The positional value already fills n. Use `price(2, rate=3)` to bind the other parameter.

## D1-27 · 4.1.4 · Unplanned extras

**D1-27a** Lead receives A. Others is a tuple containing B and C. Roles is a dictionary mapping understudy to D.

**D1-27b** Use `def total(base, *charges):`. For each charge add it to base, then return base after the loop. Empty charges leave the price unchanged.

## D1-28 · 4.1.5 · Where names live

**D1-28a** Inside it refers to A. The parameter shadows the module name, so Z remains available outside.

**D1-28b** Declare `global tickets` before `tickets += 1`. Alternatively accept the current count and return it plus one so callers control the update.

## D1-29 · 4.2.1 · Diagnose a crash

**D1-29a** The first raises ValueError because the text contents cannot represent an integer. The second raises TypeError because the operands cannot support division.

**D1-29b** An undefined name raises NameError. Subscription with an absent dictionary key raises KeyError because the container itself exists.

## D1-30 · 4.2.2 · Recover one row

**D1-30a** Inside each iteration catch ValueError for bad conversion and ZeroDivisionError for zero. The first result is 5.0 and each later case takes a different handler.

**D1-30b** No. Execution leaves the failing suite, runs the handler and continues after the structure. Retrying requires explicit control flow.

## D1-31 · 5.1.1 · Show notes

**D1-31a** Open in a mode and write `" II"`. Include the space explicitly because write adds no separator.

**D1-31b** A missing path can raise FileNotFoundError. If opening succeeds, the context manager closes the handle when the block ends.

## D1-32 · 5.1.2 · CSV guest list

**D1-32a** Two fields result because quotes protect the comma. Convert the second field with int to get 12 before adding one.

**D1-32b** After importing csv, use `csv.writer(stream).writerow(["room", "seats"])`. Open the text stream with `newline=""` so the module controls line endings.

## D1-33 · 5.2.1 · Find an import

**D1-33a** The import binds math only. Use `math.sqrt(49)` to retrieve the function and get 7.0.

**D1-33b** Use `tables.reader(stream)`. An alias is a binding that could replace an existing name or obscure which library supplies the function.

## D1-34 · 5.2.2 · Round a booking

**D1-34a** `math.ceil(73 / 18)` gives five. Truncating to four leaves one person without a place.

**D1-34b** Floor is −5. Ceil and trunc give −4 because upward rounding moves toward zero for this negative value.

## D1-35 · 5.2.3 · A staged draw

**D1-35a** Use `random.sample(codes, 2)`. Two choice calls can pick the same code twice because neither removes an entry.

**D1-35b** Use the same seed before each sequence and the same generator environment and call order. Each random() value is at least zero and below one.

## D1-36 · 1.4.1 · Sign priority

**D1-36a** Right grouping gives 512. Use `(2 ** 3) ** 2` for 64.

**D1-36b** `"." * 3 + "Act"` repeats the dot before joining the word.

## D1-37 · 1.4.2 · Show length

**D1-37a** `float(text) * 60` gives 90.0 as a float. Converting decimal text directly with int would fail.

**D1-37b** `print(input())` preserves the text. An integer conversion would discard the initial zeros.

## D1-38 · 2.1.3 · Short circuits

**D1-38a** `visitors > 0 and revenue / visitors > 5` skips division when no visitors attended.

**D1-38b** The first is False because held is False. The second negates a false conjunction, yielding True.

## D1-39 · 2.2.1 · Progress checks

**D1-39a** The invalid input never changes on that path. Refresh input before continue or in the loop condition.

**D1-39b** Tests see 20, 14, 8, 2 and −4. Four positive values cause four updates.

## D1-40 · 2.2.3 · Empty rehearsals

**D1-40a** Use −3. The stop value is exclusive even on a descending walk.

**D1-40b** Five values, 3, 7, 11, 15 and 19. The next increment would reach 23.

## D1-41 · 2.2.5 · Nested exits

**D1-41a** Six cues. Each act restarts its inner loop and processes the first two cues.

**D1-41b** Replace pass with continue. That skips the rest of just that iteration.

## D1-42 · 3.1.2 · Index a queue

**D1-42a** Index returns one. Remove the first B and A remains at zero with the other B now at one.

**D1-42b** Sort rearranges the original and returns None. Assign `sorted(names)` to the display variable for a new sorted list.

## D1-43 · 3.1.3 · Shallow seats

**D1-43a** After `copy = rows[:]` and `copy[0][0] = 8`, the original is [[8], [2]] because both outer lists refer to the same rows.

**D1-43b** The two outer lists have independent slots. Replacing an entire row rebinds only one slot.

## D1-44 · 3.4.1 · Summarize counts

**D1-44a** Start total at zero and iterate `counts.values()` adding each number. Titles are unnecessary for this calculation.

**D1-44b** One. Assigning an existing key updates its value to seven instead of appending another entry.

## D1-45 · 3.5.2 · Boundary cleanup

**D1-45a** Bo remains because both trailing x characters and both leading ones are stripped. Case is unchanged.

**D1-45b** Find returns zero for the first position. Zero is false in a condition, so compare explicitly with −1.

## D1-46 · 4.1.2 · Early exit

**D1-46a** The call returns zero and skips the later receipt. Return terminates that call.

**D1-46b** Use `if not known: return None` then `return 0`. Check `result is None` because zero and None are both false in a simple condition.

## D1-47 · 4.1.4 · Notes by name

**D1-47a** Extras is a dictionary mapping row to A and seat to 4. Keyword names become string keys.

**D1-47b** Use `def reserve(play, night=1, *seats, **details):`. The named collector comes last.

## D1-48 · 4.2.2 · Unmatched errors

**D1-48a** KeyError propagates because it does not match ValueError. Add a specific handler if absence is expected.

**D1-48b** The first matching handler wins. Put the narrower IndexError branch first so it can identify an invalid position.

## D1-49 · 5.1.1 · Read positions

**D1-49a** An empty string. The first read leaves the cursor at the end of the file.

**D1-49b** Reading the closed handle raises ValueError. Save the text inside the block and use that string later.

## D1-50 · 5.2.3 · Draw limits

**D1-50a** Yes. The positions differ even though two entries have equal labels. Start with unique labels to require distinct names.

**D1-50b** The oversized request raises ValueError. Require the draw count to be between zero and the population size inclusive.
