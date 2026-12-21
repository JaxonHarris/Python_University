Hints for homework and labs. The dashboard shows them one at a time, in three levels for
each exercise: a nudge, then the approach, then nearly the answer. The third level uses
gaps (...) or another example, never the finished answer. There are none for quizzes and exams.

Format: "# item", "## exercise", then three "- " hints. Lines that belong to a hint are
indented by two spaces. Rebuild with tools/build_dashboard.py.

# HW-001
## Ask for the name and the age
- Which command from Lesson 001 shows a question and waits for the person to type an answer?
- `input("...")` shows the text in the quotes and gives back what the person typed. Give each answer its own variable, so you can use it later.
- One question looks like this: `city = input("Where do you live? ")`. Write one line like it for the name and one for the age.
## Add 5 to the age
- What would `"36" + 5` do? Everything that comes from `input()` is text, even when it looks like a number.
- Turn the text into a whole number with `int(...)` before you add.
- With another question: `tickets = input("How many tickets? ")` gives text, and `int(tickets) + 2` is a number. Do the same with the age and 5.
## Print the greeting
- Write the finished line on paper for Ada and 36. Which parts never change? Which two parts come from your variables?
- Put the parts that never change in quotes and join the pieces with `+`. A number has to become text first, with `str(...)`. The spaces, the comma and both full stops go inside the quotes.
- The same idea with other words: `print("Hi, " + city + ". You have " + str(seats) + " seats.")`. Swap in your own words and variables, and check every space against the line in the instructions.

# HW-002
## T1 · Average speed
- Average speed is the distance for each hour. Which variable is the distance?
- Divide the miles by the hours. True division is the `/` sign, and it always gives a decimal number.
- Use the names, not the numbers: `print(... / ...)`. The answer has a `.0` at the end.
## T2 · Four tickets
- You need two print lines: the exact total, then the rounded one.
- Multiply the price by 4 with `*`. For the second line, put that same calculation inside `round(...)`.
- Save the total first and use it twice: `total = ...`, then print `total`, then print `round(total)`.
## T3 · The name both ways
- `+` glues strings together. What has to go between the names so they do not run into each other?
- A space is a string too: `" "`. The second line needs a comma and a space between the names: `", "`.
- With other names, the first line looks like `print(city + " " + country)`. For the second line, swap the variables and change the string in the middle.
## T4 · Three kinds of division
- Each sign answers a different question: the exact result, how many whole times `y` fits into `x`, and what is left over.
- Write three print lines. Lesson 002 calls the signs `/` (true division), `//` (floor division) and `%` (remainder).
- The first line is `print(x / y)`. The other two differ only in the sign between `x` and `y`.
## T5 · Swap two values
- If you write `a = b` first, what happens to the old value of `a`?
- Save the old value of `a` in a third variable before you change it. Then it is safe to give `a` the value of `b`.
- Three lines in this order: `temp = a`, then a new value for `a`, then a new value for `b`. One of them uses `temp`. Finish by printing both names on one line.
## T6 · Trace the names
- Go line by line and write down what `n` and `m` point to after each line.
- `m = n` makes `m` point to the value that `n` has at that moment. It does not tie the two names together.
- A comma inside `print()` puts both values on one line. In your comment, finish this sentence: "When n gets a new value, m still points to ..., because ...".

# LAB-01
## Part 1 · Predict
- Take one line at a time. The letter tells you which rule to use.
- For `f`, multiply by 9/5 first and then add 32. For `k`, add 273.15. For `c`, change nothing.
- A line that is not in your list: 10 with `f` is 10 × 9/5 = 18, and 18 + 32 = 50, so you would write `50`. Watch the sign when the reading is below zero.
## Part 2 · Build
- You did these calculations by hand in Part 1. Now write the same three rules with the variable `celsius` in place of the number.
- Replace each `None` with the rule for that letter. The print line goes where the last TODO is, with the same indentation as `if choice == "c":`.
- Write the Fahrenheit rule in the order you calculate it: `celsius * 9 / 5` and then the 32. To print two things with a space between them, separate them with a comma, as in `print(7, "days")`.
## Part 3 · Check
- Run the program once for each line in `PREDICTIONS`. Then try the two answers it should refuse.
- For the messages, run it with the unit `x`, then with the unit `f` and the reading `cold`. Copy what it prints, letter by letter, between the quotes.
- Copy the text with the same capital letter and nothing extra. If you are not sure, look at the two `print` lines in the part of the program that was provided. In `COMPARISON`, say which runs matched, or which one did not and what you changed.
## Part 4 · Reflect
- Think of the moment you had to stop and look something up, or a run that surprised you.
- Use three parts: what was tricky, what you saw on the screen and what you did about it.
- Ways to start: "The step that took me longest was ...", "When I ran it I saw ...", "I fixed it by ... and checked it with ...".

# HW-003
## T1 · Letter grade
- Which limit has to be checked first, so that 95 does not stop at B?
- Use one `if` / `elif` / `else` chain and start with the highest limit. When Python reaches the `elif`, it already knows the score is below 90.
- The first line is `if score >= 90:`. The `elif` line needs only one more limit, and `else:` needs none. Each has one indented print. Then change `score` to 95 and run it again.
## T2 · Between 1 and 10
- "Inclusive" means that 1 and 10 themselves count. Which comparison sign allows that?
- Python lets you write a range the way you would in math, with `x` in the middle and a sign on each side.
- For another range it looks like `print(18 <= age <= 65)`. You need the same print line twice, once after each new value of `x`.
## T3 · Pass or host
- One of the two is enough to get in. Which word means that, `and` or `or`?
- Make two variables, `has_pass` and `has_host`. Give them the first pair of values and print the decision. Then do the same for the other two pairs.
- For the first pair, set `has_pass = True` and `has_host = False`, then print the two names with the right word between them. Only one of the three visitors is turned away.
## T4 · The printer
- Printing needs two things at once: approval, and a printer that is not locked.
- `not locked` is True when the printer is open. Combine it with `approved`, using the word that needs both sides to be true.
- "Blocked" is the opposite of "allowed". After `locked = True`, print `not (...)` with the whole rule inside the brackets. Both of your lines should print True.
## T5 · First character of a name
- What is the first character of an empty name? There is none, so asking for it stops the program with an error.
- Deal with the empty name first, in an `if`. Only the `else` part looks at the first character, which is `name[0]`.
- An empty name is `""`, so the first line compares `name` with that. Try it with `name = "Mira"` as well, then set it back to `""`.
## T6 · Ask until it is a number
- You do not know how many wrong answers will come. Which loop repeats as long as something is true?
- Ask once before the loop. Loop while the text is not made of digits. Inside the loop, add 1 to a counter and ask again.
- Fill in the gaps, then print the counter and the number after the loop:
  ```python
  rejected = 0
  text = input("Whole number: ")
  while not ...:
      rejected = ...
      text = ...
  ```

# LAB-02
## Part 1 · Plan
- Find the two limits each age sits between. "Through" includes both ends.
- These ages are the edges of the bands, where most mistakes happen. For each one, ask: is it the last age of one band or the first age of the next?
- Write the word in quotes with a capital letter, as in `5: "Family",`. The six ages come in pairs, one pair for each band.
## Part 2 · Validate
- List what can go wrong when someone types an age: nothing at all, letters, a minus sign, a number that is too big.
- `.isdigit()` is False for an empty entry, for letters and for `-1`, so one check catches all three. Only after it passes is it safe to use `int()` for the limits.
- Lesson 006 had this rule for 1 to 10: `text.isdigit() and 1 <= int(text) <= 10`. Change the limits, then loop `while not (...)` with the rule inside the brackets. Inside the loop, print a message and ask again.
## Part 3 · Decide
- After the loop you know that the age is a whole number from 0 to 120. How many limits are left to check?
- Work upwards. First ask if the age is low enough for Family, then for Teen. Everyone else is Adult.
- The first line is `if age <= 12:`. The next one does not have to check that the age is above 12, because the first line already caught the younger ages.
## Part 4 · Check
- Do the runs in the order they are listed, and count the messages as they appear.
- In the run with five entries, every entry that is refused prints one message.
- Only the last of the five entries is accepted. That tells you what `RETRIES` should be. Copy the bands from the screen, with quotes around them.
## Part 5 · Reflect
- Which age or which bad entry took you longest to get right?
- Say what you expected, what the program did and how you found the difference.
- Ways to start: "I first thought ...", "The run with ... showed ...", "I checked the fix by entering ... again."

# HW-004
## TODO 1 · Predict
- Compare the requests with the names in the roster. Which ones are missing?
- Go through `shift_requests` from left to right and look for each name in `employee_roster`.
- Two of the five names have no entry. Write the comment as `# I expect ... and ... to be skipped.`
## TODO 2 · The loop
- What changes on every pass, and what tells the loop to stop?
- Loop while `index` is smaller than the number of requests. On each pass, take one name with `shift_requests[index]`, look it up, print one line, and add 1 to `index` at the very end.
- Fill in the gaps. Each branch adds 1 to its own counter and prints its own line:
  ```python
  while index < ...:
      name = shift_requests[...]
      shift = employee_roster.get(..., ...)
      if shift == "unlisted":
          ...
      else:
          ...
      index = ...
  ```
## TODO 3 · The totals
- Should these two lines print on every pass, or once?
- They come after the loop, so they are not indented. Each one prints a label and a counter.
- `print("Visitors:", visitors)` prints a label, a space and a number. Use the labels from the instructions.
## TODO 4 · Try other lists
- An empty list has length 0. Is `0 < 0` true?
- Change `shift_requests` near the top, run the program and compare the two totals with the number of requests. Then put the original list back.
- In your comment, answer three questions: did the totals add up to the number of requests, did the loop finish with an empty list, and did the names after a missing one still get a line?

# LAB-03
## Part 1 · Trace
- Read the rules for `ok`, `warn` and `crit`. Which of them stops the whole scan?
- An `ok` entry prints a line even when the user is unknown. A `warn` entry is skipped. After a `crit` entry, nothing else is read.
- Careful with the last two rows. The critical entry prints its STOP line before the scan ends, and the row after it is never read.
## Part 2 · Scan
- Each entry is one string, such as `"ok ana"`. What do you have to do to it before you can check the level?
- `.split()` turns the entry into two words: the level and the user. Count the entry first, then use `if` / `elif` / `else` on the level.
- The order inside the loop: `level, user = entry.split()`, add 1 to `scanned`, then the three cases. `warn` counts and then uses `continue`. `crit` prints and then uses `break`. The last case prints the user and the role from `privileges.get(..., ...)`.
## Part 3 · Totals
- The totals also have to appear when the scan stopped early. Where does Python go after `break`?
- Put the two prints after the loop, with no indentation. They use the two counters from the top of the file.
- `print("Rows:", rows)` prints a label, a space and a number. Use the exact labels from the instructions.
## Part 4 · Test other logs
- Predict first. For each list, ask how many entries are reached and how many of those are warnings.
- The critical entry itself counts as scanned, but nothing after it does. An empty list never enters the loop.
- A log that is not in the list: `["ok ana", "warn ben", "crit cy", "ok ana"]` gives `(3, 1)`. For the explanation, compare where Python goes next after `continue` and after `break`.

# HW-007
## TODO 1 · Make roster.txt
- A program can only read a file that exists. How many tabs do you see above the editor?
- Click **＋ file**, type `roster.txt` as the name, then type the three rows into the new tab.
- The finished tab has exactly three lines, and the first one starts with `meter 6`. Leave out the `#` signs, and leave no empty line between the rows or at the end.
## TODO 2 · process_line
- What does a raw line from the file have at the very end? Remember the invisible `\n`.
- Clean the line with `.strip()`, then cut it with `.split(", ")` into three names: `device, sector, status`. Add the prefix only when the status is `offline`.
- Build it in steps: put the three fields back together with `", "` between them and save that as `text`. If the device is offline, put the prefix in front of `text`. Then return `text` with one `"\n"` at the end.
## TODO 3 · count_offline
- You need a counter, a loop and an `if`. Which of the three fields tells you that a device is offline?
- Start the counter at 0. For each raw line, strip it, split it and check only the status. Return the counter after the loop.
- Look at where your `return` stands. If it is indented under `for`, the function stops after the first line. Compare the status with `==`, because looking for the word anywhere in the line could be fooled by a device name.
## TODO 4 · build_report
- You already have a function for one line and a function for the total. This one puts them together.
- Start with an empty string. Add the result of `process_line` for every line, then add one last line with the total.
- The total is a number, so it has to become text before you can join it: `"total offline: " + str(...) + "\n"`. Return the whole text once, after the loop.
## TODO 5 · Connect the files
- Reading and writing are two separate steps, so you need two `with` blocks.
- First block: open `roster.txt` and collect every line in a list. Between the blocks: call `build_report` with that list and save what it returns. Second block: open `roster_report.txt` in `"w"` mode and write the saved text.
- Fill in the gaps, then add the second block in the same shape, with `.write(...)` inside it:
  ```python
  lines = []
  with open(...) as roster:
      for line in roster:
          lines.append(...)
  report_text = ...
  ```
## TODO 6 · Check your work
- Run the program, open the `roster_report.txt` tab and count the lines.
- Two devices on one line means a `"\n"` is missing. Empty lines mean there are two of them, so strip the raw line before you add your own.
- If the total stays at 1 after you change pump 9 to online, look for a number that you typed in yourself. The total has to come from `count_offline`.

# LAB-04
## Part 1 · Prepare the input
- Look at the checkpoints before you write any code. Which lines of the report come straight from the file, and which have to be counted?
- Make the tab with **＋ file** and the name `roster.txt`. It has five rows, with no `#` signs and no empty line.
- The report has three blocks: one line for each device, one line for the total and one line for each different sector. That is how ten lines come from five rows.
## Part 2 · Write the functions
- `process_line` and `count_offline` do the same job as in HW-007. What is new is counting the sectors in `build_report`.
- Count with a dictionary: the sector is the key and the count is the value. `counts.get(sector, 0)` gives 0 the first time you meet a sector. A list can keep the sectors in the order you first saw them.
- Loop over the lines once. For each line, add `process_line(line)` to the text, find its sector, add the sector to your list if it is new, and add 1 to its count. After the loop, add the total line. Then loop over your list and add a line for each sector, with `str(...)` around the count.
## Part 3 · Connect the files
- This is the same step as at the end of HW-007. Its results page still shows your own code.
- One `with` block reads the lines into a list. Then call `build_report` and save what it returns. A second `with` block writes that text in `"w"` mode.
- If the report is empty, check two things: the `write` line is indented under the second `with`, and it writes the text you saved.
## Part 4 · Check your report
- Count the lines in the `roster_report.txt` tab. Why does a second run not make the file longer?
- `"w"` replaces the whole file. When pump 8 changes to online, think about its own line, the total and the sector counts. Which of these depend on the status?
- The sector counts include online devices, so those lines stay the same. That leaves the line for pump 8 and one other line.

# HW-008
## TODO 1 · preview
- `.append()` changes the list it is called on. Who else is still using `rows`?
- Make a copy of `rows` first, with `.copy()`, and add `extra` to the copy.
- Three lines: copy the list into a new name, append to that new list, return the new list. Do not return the result of `.append()` itself, because that is always `None`.
## TODO 2 · branch_ids
- Each row is a pair. How can the `for` line give both parts a name?
- Start with an empty list. Unpack each pair, and add the ID only when the branch is the one you want.
- The loop starts with `for book, branch in rows:`. Return the list after the loop. Keep the repeats, because the next function counts without them.
## TODO 3 · distinct_count
- Which collection keeps only one of each value?
- Turn the list into a set, then ask how many items it has.
- Two functions, one inside the other: `set(...)` on the inside and the function that counts items on the outside.
## TODO 4 · Connect and check
- What one function returns is what the next one needs.
- Save each result under its own name: the new list from `preview`, West's IDs from `branch_ids`, then the count. Print all three.
- For the checks, call the functions with your own small lists: a branch that nobody used, `[]` with one scan, and a scan that is already in the list. To show that the input did not change, compare `records` with a copy you made before the calls.

# LAB-05
## Part 1 · Trace
- The report is about North only. Which row can you cross out first?
- Read from top to bottom and write down each North ID when you first meet it. An ID that is already on your list is a repeat.
- It does not matter whether an ID was expected. Q1 was not, and its second scan at North is still a repeat.
## Part 2 · Count the scans
- You need three collections: every North scan in order, the different North IDs, and the repeats in order.
- For each North scan, first ask whether its ID is already in the set. Only then add it to the set.
- Fill in the gaps. If you add to the set before you check it, every scan looks like a repeat:
  ```python
  for book, site in rows:
      if site != branch:
          continue
      scans.append(...)
      if book in ...:
          repeats.append(...)
      seen.add(...)
  ```
## Part 3 · Compare the sets
- Three of the five fields compare two sets: the IDs you saw and the IDs you expected.
- `&` gives what both sets have. `-` gives what the left set has and the right set does not, so the order matters.
- `seen - expected_ids` gives the IDs that turned up without being expected. Swap the two sides for the missing ones. `"events"` is the length of your list of scans.
## Part 4 · Report before and after
- After `working = log`, how many lists are there?
- Copy `log` twice with `.copy()`: once as the snapshot and once to work with. Append `late_scan` to the working copy only, then call `reconcile` on each list.
- Start the two prints with `"Before:"` and `"After:"`. P5 was expected at North, so watch how it moves from one field to another.
## Part 5 · Edge cases and handoff
- Call `reconcile` with tiny lists and read every field of the answer.
- For no scans, pass `[]`. For three scans, pass the same pair three times. For the South question, think about what your branch check does with a South row.
- A repeat is every scan after the first one. For the handoff: one book scanned again and again points to the scanner, while an expected ID that never turns up points to a missing book.

# HW-009
## TODO 1 · total_by_site
- A branch can appear more than once. What should happen the second time you meet it?
- Start with an empty dictionary. For each pair, take the total so far, or 0 for a new branch, and add the loans to it.
- `totals.get(site, 0)` is the total so far. Store that number plus the new loans under `site`. A branch with zero loans still gets a key, and that is what you want.
## TODO 2 · busy_sites
- "Meet or exceed" includes the exact number. Which comparison is that?
- Go through the dictionary's items and keep the names whose total is large enough.
- The same shape with other data: `[name for name, age in people.items() if age >= 18]`.
## TODO 3 · below_target
- For a branch with 5 loans and a minimum of 7, how many more are needed? How did you work that out?
- A dictionary comprehension has `key: value` in front of the `for`. Here the value is a subtraction.
- Fill in the gaps: `{site: ... for site, total in totals.items() if ...}`. The condition is the exact opposite of the one in TODO 2.
## TODO 4 · Connect and check
- Call `total_by_site` once and give its result to the other two functions.
- No branch may be in both groups. Compare the busy names with the keys of the shortfalls.
- For the explanation, look at Oak. It appears twice in the pairs, but a dictionary holds each key only once. What would happen to its first number if you built the dictionary straight from the pairs?

# LAB-06
## Part 1 · Prepare the data
- Check every row against three rules: two fields, an approved site, one to three digits.
- Spaces around the bar are fine, and so are leading zeros. A minus sign is not a digit.
- Three rows are rejected, and each breaks a different rule. The blank line is ignored, so it does not belong in the list.
## Part 2 · Summarize
- Deal with the blank lines first, then the bad rows, and only then with the good ones.
- Split on `"|"`, check that there are exactly two parts and strip each one. Then check the site and the quantity. After you count a bad row, use `continue` to go on to the next one.
- The quantity needs two checks joined with `and`: it is made of digits, and its length is from 1 to 3. A good row adds `int(...)` of the quantity to `totals.get(site, 0)`. Return both results with a comma between them.
## Part 3 · Report text
- The text has one line for each site and then two summary lines.
- Loop over the totals to add the site lines. Every number needs `str(...)`, and every line ends with `"\n"`.
- `len([n for n in numbers if n > 5])` counts how many numbers pass a test. Use the same shape with your totals and "at least 10".
## Part 4 · Connect the files
- One `with` block reads and another one writes. Which mode replaces the old file?
- Open `batches.txt` with `encoding="utf-8"` and give its lines to `summarize`. It returns two things, so give them two names.
- The steps in order: `totals, rejected = summarize(...)`, one call to `report_text`, then a second `with` block that writes the text to `closing.txt` in `"w"` mode.
## Part 5 · Inspect and test
- Work out Oak, Lake and Pine for the seed data first. Then see what each change does to those three totals.
- One change sets both numbers to zero. Each of the other two changes only one of the numbers. Which one?
- A row counts once as rejected, even when its site and its quantity are both wrong. A site is busy from exactly 10 loans. For the privacy question, think about what the manager needs to know and what a raw row might show.

# HW-010
## TODO 1 · first_scan
- Looking at one position is one probe. When do you know the answer and can stop?
- Count the probe, then compare. On a match, return the pair at once. If the loop ends without a match, return -1 and the count.
- Loop over the positions with `for i in range(len(ids)):`. The number of probes is always one more than the position. The `return` for a miss stands after the loop, not in an `else` inside it.
## TODO 2 · last_scan
- Why can this function not stop at the first match?
- Keep a variable for the latest match and start it at -1. Every match replaces it.
- Visit every position, add 1 to the probes each time, and store `i` when the IDs are equal. There is only one `return`, and it comes after the loop.
## TODO 3 · Compare the calls
- Write down a prediction for all eight calls before you run anything.
- A loop over the targets saves typing: call both functions for each one and print the target in front as a label.
- A match at position 0 gives the index 0, and `if index:` treats 0 as false. Compare with -1 instead. After a miss, do not use the index to read from the list, because `ids[-1]` is the last item.
## TODO 4 · Explain
- Which of the two functions has a `return` inside its loop?
- The worst case for the first search is a target at the very end, or one that is not there at all.
- Answer with `n`: how many positions does the last search always look at, and how many can the first search look at?

# LAB-07
## Part 1 · Linear search
- You wrote this search in HW-010. Which of the two functions was it?
- Go forward, count each position, and return as soon as the IDs match.
- The pair for a miss is -1 and the number of positions you looked at. For an empty list that number is 0.
## Part 2 · Binary search
- Where do you look first in a sorted list so that one look rules out half of it?
- Keep two bounds, `low` and `high`, that are both positions inside the list. The middle is `(low + high) // 2`. Loop until the bounds have crossed.
- The loop runs while `low <= high`. After each look, one bound moves past the middle: up to `mid + 1` when the ID there is too small, down to `mid - 1` when it is too large. Without the 1, the loop can run forever.
## Part 3 · Comparison table
- Two loops, one inside the other: the sizes on the outside, the targets on the inside.
- `range` leaves out its end, so 1 through `n` needs `range(1, n + 1)`. Call both functions for each target and unpack the two pairs.
- `print(a, b, c, sep=" | ")` puts a bar between the values. The target `n + 1` is not in the list, so both indexes in that row should be -1.
## Part 4 · Edge cases and a trace
- An empty list has no position to look at. How many probes is that?
- For the trace, write down the two bounds and the middle for each pass. `[2, 4, 8, 10]` starts with the bounds 0 and 3.
- In the first pass the middle ID is 4. That is smaller than 6, so the low bound moves to one past the middle. Go on until the bounds have crossed, and do not write a triple for that last state.
## Part 5 · Recommendation memo
- There are two situations: a short list in arrival order, and a sorted list that is searched again and again.
- Give each recommendation its own sentence and put a number from your table behind it.
- Compare the rows for 7 and 31. How much did the linear probes grow, and how much the binary ones? A cost the study leaves out is the work of sorting the list and keeping it sorted.

# HW-011
## TODO 1 · wait_key
- Each request is a pair. At which position is the number of days?
- Positions start at 0, so the second part of a pair is at position 1.
- One line is enough: `return request[...]`.
## TODO 2 · service_view
- `sorted()` gives you a new list and leaves the old one alone. `.sort()` does not.
- Pass your function with `key=`, and leave out the brackets after its name. The longest wait first means the largest number first.
- The call has three parts: the rows, `key=...` and `reverse=True`. Rows with equal waits stay in their old order, even with `reverse`.
## TODO 3 · initial_wait
- What is the sum of the first 0 entries?
- The sum of the first `n` entries is the last of those entries plus the sum of the first `n - 1`.
- The base case is `n == 0`. The last of the first `n` entries is at position `n - 1`. Add it to a call of the function itself, with the same list and a smaller number.
## TODO 4 · Print and check
- Print the original queue after all the calls. That shows whether it survived.
- Collect the days from the service view with a loop or a comprehension, then call `initial_wait` three times.
- For the tied list, try `[("Z", 2), ("A", 2), ("M", 2)]`. Then imagine a key that returns the days and the ID together. What would it do to Z, A and M?

# LAB-08
## Part 1 · Service order
- Sort by days only. What happens to Z1 and A3, which both waited 7 days?
- Equal waits keep their arrival order, so of two tied tickets, the one that arrived first stays first.
- The key function returns the days, which are at position 1 of a row. Copy `arrivals` before you sort, and make the new list with `sorted(..., key=..., reverse=True)`.
## Part 2 · Count with recursion
- This is `initial_wait` from HW-011 with one change. Which part of the row do you add now?
- No rows means no books: that is the base case. Otherwise add the books of the last row to the answer for one row fewer.
- The number of books is at position 2, so the last row's books are `rows[n - 1][2]`. The other piece is a call to the function itself with a smaller `n`.
## Part 3 · Count with a loop
- Start a total at 0. How many times should the loop run?
- Visit the positions from 0 up to, but not including, `n`, and add the books of each row.
- `for i in range(n):` visits exactly the first `n` rows. Return the total after the loop.
## Part 4 · Comparison table
- "From zero through the full queue" includes both ends. How many lines is that for five tickets?
- Loop over `range(len(...) + 1)`. Give both functions the service view, not `arrivals`.
- Print four values with commas between them: `n`, the two totals and whether they are equal. After the loop, print the label `Preserved:` and a comparison of `arrivals` with your snapshot. For the hand check, add up the books in the first rows of the service order on paper.
## Part 5 · Edge cases and advice
- Make four small queues, and write down what you expect before each call.
- Three tied records that arrive as Z, M, A should come out as Z, M, A. For the queue with a heavy last row, compare the totals just before and just after that row.
- For the advice: each recursive call waits for the next one to finish, and Python stops with an error after about a thousand waiting calls. What does the loop have to remember instead?

# HW-012
## TODO 1 · Setup
- `__init__` runs when a room is created. Which two facts does each room have to remember?
- Store them on the object itself with `self.`. A plain variable would be gone as soon as `__init__` ends.
- Two lines: `self.label` gets the value that was passed in, and `self.reserved` gets its starting value.
## TODO 2 · reserve
- What should happen when the room is already taken?
- Check `self.reserved` first. Only a free room changes.
- If the room is taken, return False right away. Below that, change the attribute and return True.
## TODO 3 · release
- This is the mirror image of `reserve`.
- A free room cannot be released, so that is the case that returns False.
- `if not self.reserved:` catches the failed release. After it, set the attribute back and return True.
## TODO 4 · Trace the rooms
- Two rooms and five requests. After each request, both states are printed.
- `bay = Room("Bay")` creates one room. One print line can show the result of a request and the `reserved` attribute of both rooms.
- For the comment, compare two versions: `hill = Room("Hill")` and `hill = bay`. How many rooms exist in each version, and whose attribute changes when you reserve `hill`?

# LAB-09
## Part 1 · The class
- Which fact is the same for all devices, and which facts belong to one device?
- The branch stands directly in the class body. The tag, the availability and the history are set in `__init__` with `self.`.
- The empty history has to be created inside `__init__`. Only then does every device get a new list of its own.
## Part 2 · Check out and return
- Both methods start with the same question: is this request allowed right now?
- If it is not allowed, return False before you change anything. If it is, change the availability, add one word to the history and return True.
- `check_out` is allowed only while `self.available` is True, and it adds `"out"`. `return_device` is the opposite in both ways.
## Part 3 · Replay the requests
- Create the two devices inside the function. What would a second call find if they were created outside?
- Make a dictionary with the tags as keys. For each pair, first check that the tag is known, then choose the method for the action.
- There are four cases: an unknown tag, `"out"`, `"in"` and any other action. The two methods return True or False, so you can save that answer and add 1 to the rejected count whenever the request did not work.
## Part 4 · Report and test
- Go through the seven requests by hand, with a small table for M1 and M2.
- The first request returns M1, which was never taken out. `hold` is not an action, and M9 is not on the desk.
- `desk, rejected = replay(requests)` gives you both parts. Loop over `desk.items()` and print the tag, the availability and the history. For the last two questions, look at M1 after a run that only touches M2, then compare the first result before and after a second replay.
## Part 5 · Explain
- How many lists exist when `history = []` stands in the class body?
- All devices would share that one list. What would M1's history show after somebody borrows M2?
- Name the check that would fail: in the one-device run, M1 should still have an empty history.

# HW-013
## Setup
- `Bin` already creates the list of tags in its own `__init__`. How can `TaggedBin` use that instead of repeating it?
- `super()` gives you the parent's methods. Call the parent's `__init__` first, then save the label on `self`.
- `super().__init__()` creates the empty list. Without that line, `self.tags` does not exist and the first `add` fails. One more line stores the label.
## Size and text
- `len(...)` calls `__len__`, and `print(...)` calls `__str__`. What kind of value does each one have to return?
- `__len__` returns a number. `__str__` returns a string, so the number has to be turned into text first.
- Inside `__str__` you can use the first method: `str(len(self))`. Put the label and a space in front of it.
## add
- Three steps: clean the tag, refuse a blank one, store the rest.
- `.strip()` removes the outer spaces. If nothing is left, raise `ValueError`. Otherwise let the parent's `add` do the storing.
- `if not tag:` is true for an empty string. The last line is `super().add(...)` with the cleaned tag.
## Run and explain
- Three attempts, and one of them fails. The program has to go on after the failure.
- Loop over the three tags and put the `try` inside the loop, so each attempt is handled on its own. Count the failures in the `except ValueError` part.
- For the explanation: `self.add(...)` means the `add` of `TaggedBin`, which is the method you are already in. What happens when a method keeps calling itself?

# LAB-10
## Part 1 · Setup and storage
- `Archive` already has a list and an `add`. What is left for `DeskArchive` to do?
- Call the parent's `__init__` with `super()`, then save the name. In `add`, strip the text and hand it to the parent only when something is left.
- A blank line is skipped, it is not an error. So an `if` around the `super().add(...)` call is enough, and there is nothing to raise.
## Part 2 · Length and text
- Count first, then build the text from the count.
- There are three cases: none, exactly one, and more than one. The start of the text is the same in all three.
- Save `len(self)` under a short name and use `if` / `elif` / `else`. The words at the end are `empty`, `1 entry`, and the number followed by `entries`.
## Part 3 · One entry by its position
- `entries[-1]` works in Python and gives the last entry. Here it has to be refused.
- Check the range yourself before you read from the list.
- The allowed positions fit into one comparison: `0 <= index < ...`. When it is not true, raise `ValueError("invalid index")`.
## Part 4 · Load a file
- Which error does `open()` raise when there is no file with that name?
- Create the archive, then open the file inside a `try`. Add each line with the archive's own `add`, which already strips it and skips blanks.
- The `except` names exactly one error, `FileNotFoundError`, and returns `None`. A bare `except:` would hide other mistakes. Return the archive at the end, even when it is empty.
## Part 5 · Desk report and evidence
- Three files in one loop: one has entries, one is empty and one does not exist.
- After loading, `is None` finds the missing file. For the others, try the four positions one by one, each in its own `try` / `except ValueError`.
- For the pairs, write down the four positions for each archive (-1, 0, 1 and its length) and cross out the ones outside the range. For the last question, remember that `if` treats an object with length 0 as false.

# HW-014
## spare_spaces
- For 13 books and crates of 6, how many crates do you need? How many spaces is that in all?
- First raise `ValueError` for the two kinds of bad input. Then find the number of crates, multiply it by the capacity and subtract the books.
- Whole-number division rounds down. To round up, add `capacity - 1` to the books before you divide with `//`. Test your line with 0, 6 and 7 books.
## main
- Which part reads the words that were typed, and which part does the calculation?
- Make an `argparse.ArgumentParser()`. Add `books` and `--capacity`, both with `type=int`, and give the option its default. Then call `parse_args(argv)`.
- The numbers are in `args.books` and `args.capacity`. Put the call to `spare_spaces` in a `try`, and in the `except ValueError` part call `parser.error(...)` with a short sentence. Print only the number.
## Run it directly
- What is `__name__` when you run this file, and what is it when another file imports it?
- The guard is `if __name__ == "__main__":`. The call to `main` goes under it.
- `main(None)` is enough. With `None`, `argparse` reads the real arguments by itself.
## Predictions and the import test
- Make a small table before you run anything: the books, the capacity and the number of spaces you expect.
- Exactly 6 books fill one crate, so nothing is left over. One more book needs a second crate.
- After `import hw_014`, nothing should be printed. If something is, that line stands outside the guard.

# LAB-11
## Part 1 · Open and check the header
- The `csv` module splits the rows for you, even when there is a comma inside quotes.
- Open the path with `encoding="utf-8"` and `newline=""`, make a `csv.reader` and read the first row before you start the loop.
- `next(reader, None)` gives the first row, or `None` for an empty file. Compare it with the list `["branch", "count"]` and raise `ValueError` when it is anything else.
## Part 2 · Count the rows
- Every row ends up in exactly one of three groups: rejected, filtered or selected. Check in that order.
- Look at the number of fields first, then the stripped name, then the count. `int()` raises `ValueError` for text such as `bad`, so it belongs in a `try`. A negative count is rejected too.
- After a rejected row, use `continue`. A good row is filtered when `branch` is not `None` and the name is different. Otherwise it is selected, even when its count is 0. Return the four numbers in the order of the instructions.
## Part 3 · Command line
- This has the same shape as `main` in HW-014: one required word and one option.
- Strip the branch only if one was given, and refuse it when nothing is left. `parser.error("...")` shows your message and stops the program.
- The call to `summarize` needs two `except` parts, one for `FileNotFoundError` and one for `ValueError`, each with its own short message. `print(*numbers)` prints the four numbers with spaces between them.
## Part 4 · Test table
- Count the lines below the header first. In every run, three of the four numbers have to add up to that.
- The rejected number is the same in every run, because rows are checked before they are filtered.
- Half of the rows are bad. Find the reason for each one, and the rest is adding up. For the question, imagine a bad Hill row while you filter for Bay, East. Who would notice it?

# HW-015
## parse_box
- Which of the five test values are allowed, and what should happen with the others?
- `int(raw)` already raises `ValueError` for text such as `bad`, so you do not need a `try`. Only the range is your own check.
- With type hints, the first line has the form `def name(raw: str) -> int:`. Convert, then raise `ValueError` if the number is not between the two limits, then return it.
## The five tests
- One method for each value. Every method name has to start with `test_`.
- For a good value, compare the result with `self.assertEqual`. For a bad value, the test should pass only when the error happens.
- The two shapes, with another function:
  ```python
  def test_seven(self):
      self.assertEqual(double("7"), 14)

  def test_word(self):
      with self.assertRaises(ValueError):
          double("x")
  ```
## Run and break it
- The last lines of the file are the usual guard with `unittest.main()` under it.
- Change the upper limit so that 8 is no longer allowed. Run the tests and read the name of the one that fails.
- For the explanation: the hint `-> int` promises that a whole number comes back. Does it say which numbers are allowed?

# LAB-12
## Part 1 · A fresh catalog
- Two catalogs must not share anything. Where do the dictionary and the counter have to be created?
- Create both in `__init__` with `self.`. The type hint for the dictionary names the type of its keys and of its values.
- An attribute with a hint looks like `self.names: list[str] = []`. Write one like it for a dictionary from `str` to `int`, and a second line for the counter.
## Part 2 · Add one row
- In which four ways can a row be bad?
- Check in this order: two fields, an ID that is not blank, a count that `int()` accepts, a count that is not negative. At the first problem, add 1 to `self.rejected` and return.
- Only the `int(...)` call belongs in the `try`. For a good row, add to the total with `.get(..., 0)`. A dictionary remembers the order in which its keys were added, so the order takes care of itself.
## Part 3 · The ranking
- Largest total first, and ties in the order they first appeared.
- `self.totals.items()` gives the pairs. Sort them with a named key function that returns the total, and with `reverse=True`.
- `sorted` gives a new list, keeps ties in their order and leaves the dictionary alone. The return type is a list of tuples, each with a `str` and an `int`.
## Part 4 · Read the CSV lines
- `csv.reader` works with any list of strings, not only with a file.
- Read the first row with `next(reader, None)` and compare it with the header. Then make a `Catalog` and give it the other rows one by one.
- A missing header gives `None`, which is also different from `["tag", "count"]`, so one comparison covers both problems. Return the catalog at the end, even if no rows came.
## Part 5 · Your tests and evidence
- Work out the sample on paper first. Which two IDs have the same total?
- One test for each idea: the full sample, a header alone, a wrong or missing header, two catalogs side by side, and a tie. Compare whole lists with `assertEqual`.
- For the tie, use `["tag,count", "X,bad", "Y,1", "X,1"]`. The first X row is rejected, so which ID is the first valid one? To show that the input did not change, copy the list before the call and compare it afterwards.

# HW-016
## ShelfError
- A new kind of error is a class whose parent is another error class.
- The parent goes in the brackets after the class name. The body can be a single `pass`.
- Another one would look like this: `class TooLong(ValueError):` with `pass` under it.
## parse_shelf
- Check the format first and the number second. Each check has its own kind of error.
- After stripping, the text needs exactly two characters, and both `.isascii()` and `.isdigit()` have to be true. If not, raise `ValueError`.
- The code `１２` in the test list is made of wide digits. It passes `.isdigit()` but not `.isascii()`. After `int(...)`, compare the number with 1 and 24 and raise `ShelfError` when it is outside.
## tally
- One `try` for each code, inside the loop. Which line can fail?
- `ShelfError` is also a `ValueError`, and Python uses the first `except` that fits. So the special one has to come first.
- Start with a dictionary that has all four counts at 0. Each of the four parts, `except ShelfError`, `except ValueError`, `else` and `finally`, adds 1 to exactly one count.
## Tests and the swap
- Work out the counts for the six codes by hand before you write the test.
- Compare the whole dictionary with `assertEqual`. For a range problem, use `with self.assertRaises(ShelfError):`. An empty batch gives four zeros.
- When the two handlers are swapped, `except ValueError` catches both kinds. Which count then stays at 0, and which one becomes too large?

# LAB-13
## Part 1 · Two exceptions
- Both are new error classes, and both are a kind of `ValueError`.
- Write the message where you raise the error, and keep the label itself out of it.
- Two classes with `pass` as the body are enough. Neither may be the parent of the other, or the wrong handler could catch it.
## Part 2 · Cooperative steps
- Each class does its own small job and passes the text on with `super()`.
- `Clean` strips the text and then checks whether anything is left. `Limit` counts bytes, not characters, and `text.encode("utf-8")` gives you the bytes.
- Both methods end with `return super().prepare(...)`. `Limit` raises its error for more than four bytes, so exactly four is fine.
## Part 3 · The printer
- A class can have two parents. Python asks them from left to right.
- The trimming has to happen before the size check. Which parent comes first?
- `Printer` needs no methods of its own, only the right two names in its brackets. `[c.__name__ for c in Printer.__mro__]` shows the order, and `object` is always the last name.
## Part 4 · Process a batch
- One `try` for each label, and a place for each of the four results.
- Make one `Printer` before the loop. Count blank and wide labels in two `except` parts, collect good labels in `else` and count every attempt in `finally`.
- The `try` holds a single line: the call to `prepare`, saved under a name. Name only your two exceptions, so that any other error still shows up.
## Part 5 · Tests and evidence
- Work out the sample by hand: how many bytes does each label have after trimming?
- A plain letter or digit is 1 byte. `é` and `Ω` are 2 bytes each. The other accented label is an `e` plus a separate accent, so 1 + 2 bytes.
- After the swap, the size check sees the label before it is trimmed. Go through the six labels again: the spaces and the line break now count too, and one more label is too wide.

# HW-017
## show
- `show` has three steps, and only the last one is different for each kind of label.
- Strip the branch, raise `ValueError` if nothing is left, then put `"Desk "` in front of what `self._name(...)` returns.
- Give `_name` the cleaned branch, not the original one, and call it only once. The subclasses never see the spaces or the prefix.
## _name
- Which decorator marks a method that every subclass has to write?
- Put `@abstractmethod` on the line above the `def`. The body can be `...`.
- Besides `self`, the method takes a string, and it returns a string, so write both type hints. When it is right, `Label()` stops with a `TypeError`.
## Plain and Loud
- Each class only says what happens to the name itself.
- `Plain` gives the branch back as it is. `Loud` gives it back in capital letters.
- Replace each `pass` with one method that has one line. There is no `"Desk "` here, because `show` adds it.
## Tests and evidence
- Four things to check: `Label()` cannot be created, the two labels, input with only spaces, and one prefix.
- Compare with the complete text, such as `"Desk BAY"`. For the errors, use `with self.assertRaises(...):` with the right kind of error.
- `text.count("Desk ")` tells you how often the prefix occurs. For the question about 20 characters: the rule would be the same for every label, so which method sees every name?

# LAB-14
## Part 1 · The protocol
- A protocol only describes what a provider can do. It has no real code.
- Write the method line from the instructions, with both type hints, in place of the `pass`.
- The body of a protocol method is just `...`, on the same line or on the next one.
## Part 2 · The abstract report
- `render` checks the value, and then asks the subclass for the text.
- `True` counts as an `int` in Python, so `isinstance(count, int)` would let it through. Compare the type itself.
- `type(count) is not int` is true for text and for `True`. Raise `TypeError` for that, then `ValueError` for a number below 0. After both checks, return what `self._body(...)` gives you. `_body` gets the `@abstractmethod` decorator.
## Part 3 · Two reports
- Only one method is different. Which one?
- Each class overrides `_body` and returns a string. `str(count)` is the number alone.
- Do not check the value again, because `render` did that before it called `_body`. `Board` puts its word and a space in front.
## Part 4 · An independent partner
- `Partner` has no parent class. It only needs a `render` method of the right shape.
- Every new partner needs its own empty list named `calls`, so create it in `__init__`.
- `render` does two things: it appends the count to the list, then it returns the word, a space and the number as text.
## Part 5 · The batch
- A provider might not check anything, so `batch` has to decide which values are allowed.
- For each value, use the same two checks as in `Report`, but count the bad value and go on instead of raising an error. For a good value, call `render` once and save the answer.
- Keep the `render` call out of any `try`: an error there is a bug in the provider, and you want to see it. Then check that the answer is a `str` and raise `TypeError` when it is not.
## Part 6 · Tests and evidence
- Which of the six values in `COUNTS` are allowed? The answer is the same for all three providers.
- -1 is negative, `True` is not a plain number here and `"2"` is text. The other three are fine.
- A faulty provider can be a small class inside a test, with a `render` that returns a number or raises `ValueError`. Put `assertRaises` around the call to `batch`. For the shared helper, look for the two checks you wrote twice.

# HW-018
## make_roll
- The inner function has to remember a number between calls. Where can that number live?
- Put the counter in `make_roll`, above the inner function. The inner function changes it, so it needs `nonlocal`.
- The order inside the inner function: strip the code, raise `ValueError` if nothing is left, add 1 to the counter, return the three values. `make_roll` ends by returning the inner function itself, without brackets after its name.
## issue_all
- `issue` is a function that somebody hands to you. You only have to call it for every code.
- Collect the results in a list, in order. Do not catch any error.
- A loop with `.append()` and a list comprehension both work. When `issue` raises an error, your function stops by itself, and that is what the task asks for.
## Tests
- Let every test make its own roll, so that no test depends on another one.
- Four ideas: two rolls that count separately, a second name for the same roll, a blank code between two good ones, and a batch, which can also be empty.
- For the second name, write `b = a`, then call `a("X")` and `b("Y")`. Which number should the second call return? After a blank code has failed, the next good code gets the next number without a gap.

# LAB-15
## Part 1 · tag
- A decorator factory is three functions inside each other. Which one receives the mark, which one the function and which one the arguments?
- The outer one takes `mark` and returns a decorator. The decorator takes the function and returns a wrapper. The wrapper takes `*args, **kwargs`, calls the function once and builds the new text.
- Fill in the gaps:
  ```python
  def tag(mark):
      def decorate(function):
          @wraps(...)
          def wrapper(*args, **kwargs):
              text = ...
              return ...
          return ...
      return ...
  ```
## Part 2 · record
- It has the same three layers as `tag`. Only the wrapper does something different.
- Add the `"try"` entry before the call and the `"ok"` entry after it. When the call raises an error, the second entry is never reached.
- The name of the function is `function.__name__`. Save the result under a name, append it, then return that same object. You do not need a `try` statement here.
## Part 3 · Two orders
- Which decorator is on the outside, and what does it see: the plain text, or the text with the mark?
- You can decorate without `@`. `loud = shout(3)(greet)` makes a new function and leaves `greet` as it was.
- For `outside`, build the tagged version first and give it to the recorder. For `inside`, do it the other way round. A recorder on the outside logs the text that already has the mark. For the failed call, each log gets only its `"try"` entry.
## Part 4 · Tests
- Make a new list in every test, so that old entries cannot confuse you.
- To count calls, decorate a small function of your own that appends to a list each time it runs. For the metadata, compare `__name__` and `__doc__` with the original.
- For identity, let a function return a list, decorate it with `record` only, and compare the two objects with `assertIs`. For the keyword, call one version with `branch="Bay"`.

# HW-019
## display
- This function becomes a method later, so its first parameter is the object.
- The branch and the code are both attributes of `self`.
- One f-string is enough: `f"{...}/{...}"`.
## make_label
- `type` can build a class while the program runs. Which three things does it need?
- The name, the parents and a dictionary with the attributes. Strip the branch and check it before you build anything.
- The call has the form `type(name, (Parent,), {...})`, and the comma makes the parents a tuple. The dictionary has two entries: `"branch"` with the cleaned text, and `"show"` with the function itself, without brackets.
## Tests
- Build two classes first and use them afterwards. That shows whether they keep their own branch.
- Check `__name__`, `issubclass(..., Label)` and what `show()` returns for two objects with different codes.
- For freshness, call `make_label("Bay")` twice and compare the two classes with `assertIsNot`. For the explanation: a function that is stored on a class is handed the object when you call it through that object.

# LAB-16
## Part 1 · The metaclass
- `__new__` of a metaclass runs while a class is being created. What does it receive?
- It gets the metaclass, the name, the parents, the namespace and the class keywords. Take `revision` out as a keyword of its own, check it, then put `version` into the namespace.
- The first line is `def __new__(mcls, name, bases, namespace, *, revision, **options):`. Check the type first, with `bool` refused, then the size, then whether `"version"` is already in the namespace. End with `super().__new__(...)`, which gets all the pieces and `**options`.
## Part 2 · Zone
- `__init_subclass__` on a parent runs each time a subclass is created.
- It takes `zone` as its own keyword and passes every other keyword on with `super()`.
- The first line is `def __init_subclass__(cls, *, zone, **options):`. Pass the options on, strip the zone, raise `ValueError` if nothing is left, and store the rest on `cls`.
## Part 3 · Directory
- The hook may write into `entries` only after everything else has worked.
- Call `super().__init_subclass__(**options)` first. That runs Zone's hook, so `cls.zone` exists afterwards.
- After the `super()` call, look for the key in `Directory.entries` and raise `ValueError` when it is there already. Then store a tuple with the class, its zone and its version.
## Part 4 · Tests
- All tests share `Directory.entries`, so clear it in `setUp`.
- A `class` statement can stand inside a test. When a definition should fail, put the whole statement inside `with self.assertRaises(...):`.
- The keywords go in the header, after the two parents: `metaclass=Form, revision=..., zone=..., key=...`. After every failed definition, check that `Directory.entries` still holds exactly what it held before.
## Part 5 · Trace
- What runs first, the body of the class or the metaclass?
- The body fills the namespace. Then `Form.__new__` checks the revision and creates the class, and creating the class runs the hooks.
- Directory's hook starts first, because Directory is the first parent. It calls Zone's hook through `super()` before it does its own work. So the registry entry is the very last step.

# HW-020
## parse_code
- A dot in a pattern means "any character". How do you ask for a real dot?
- Use a raw string and put a backslash in front of the dot. `[0-9]{3}` means exactly three ASCII digits. A `?` after a group makes it optional.
- A named group looks like `(?P<digits>...)`. `re.fullmatch` gives a match or `None`. From a match, `match["digits"]` is the text of that group, and a missing optional group is already `None`.
## accepted
- Some of the answers are `None`. Those codes do not belong in the list.
- Call `parse_code` once for each code, save the answer, and keep it only when it is not `None`.
- A loop needs three lines: save, check, append. Watch out with a comprehension that calls `parse_code` in two places, because it parses every code twice.
## Tests and the digit rule
- Which wrong codes would slip through a pattern that is a little too loose?
- Change one thing at a time: a dash for the dot, a line break at the end, a small letter, two digits, four digits. All of them should give `None`.
- For the explanation: `\d` also accepts digits from other writing systems, such as the wide `３`. What does `[0-9]` accept?

# LAB-17
## Part 1 · The pattern
- The alias is plain text, but a dot or a plus sign means something special in a pattern. Which function makes a text safe?
- `re.escape(old)` does. Put it between the opening bracket and the colon. The brackets themselves need a backslash too.
- The pieces in order: `\[`, the escaped alias, `:`, a group named `row` for two ASCII digits, an optional group named `rev` for one capital letter, `\]`. Join them as raw strings and return `re.compile(...)`.
## Part 2 · Highlights
- Check the length before you look for anything.
- `finditer` gives you one match object after the other. `match.span()` is the place of the whole reference in the note.
- Each triple is the span, the `row` group and the `rev` group. Malformed references need no extra work, because the pattern does not match them.
## Part 3 · Rename
- `sub` can take a function instead of a text. What does that function receive?
- It gets the match and returns the new text for it. Build that text from the new alias and the two groups.
- A missing revision is `None`, so use `match["rev"] or ""`. What a function returns is taken as plain text, so a backslash in the new alias is safe.
## Part 4 · Tests
- Start with the two examples from the instructions. Then change one thing at a time.
- To check a span, cut the note with it: `note[start:end]` has to be the whole reference with both brackets.
- For the limit, use `"x" * 120` and `"x" * 121`, and try both functions. For a backslash in the new alias, use `r"Z\1"`.
## Part 5 · Evidence
- In one case the whole text has to be a code. In the other case a code is somewhere inside the text.
- Compare `re.fullmatch` in HW-020 with `finditer` in this lab.
- Answer two questions: what should happen to extra characters around a code in a form field, and what should happen to the words around a reference in a note?

# HW-021
## preview
- `Template` has two methods that fill in the gaps. Which one does not complain when something is missing?
- The fixed text has a dollar sign before each name. `safe_substitute` leaves names it does not know as they are.
- The shape is `Template("Dear $name, your $item").safe_substitute(...)`. Use the text from the instructions and pass in the record.
## strip_row
- First check, then clean, then format.
- `record.get("title")` gives `None` when the field is missing, so one check for "a string that is not blank" covers that too. For the copies, remember that `True` counts as an `int`.
- In an f-string, `{text:<6.6}` fills up to 6 characters and cuts after 6, and `{number:03}` puts zeroes in front. Use stripped copies of the two texts, and put a bar between the parts.
## Tests
- Keep one good record and change one field in each test.
- Compare the whole row, so that a missing space is noticed. The interesting cases are a title with more than 6 letters and a count with four digits.
- Copy the record before the call and compare it afterwards. For the explanation, think about who looks at a preview and what they can still fix.

# LAB-18
## Part 1 · Validation
- What has to be true of the keys before you can look at the values?
- Compare `set(record)` with the two names. Then check each value: a string, not blank, not too long.
- The limits differ, so loop over the pairs `("title", 60)` and `("branch", 20)`. Measure the text as it is. Strip it only to find out whether it is blank.
## Part 2 · One list item
- Which characters would a browser misread if a title contained them?
- `html.escape(...)` replaces them. Call it once for the title and once for the branch.
- The result looks like `<li>... | ...</li>`. Escape the two values and not the whole line, or your own tags are escaped too.
## Part 3 · The export
- There are two separate outputs from the same list: one for a browser and one for a program.
- Check all the records in a first loop and build the text afterwards. Then one bad record at the end stops everything.
- `"".join(...)` puts the items together without line breaks, between `<ul>` and `</ul>`. The JSON comes from `json.dumps(..., ensure_ascii=False)` with the original records, not the escaped ones.
## Part 4 · Tests
- Compare the markup as text, and the JSON by decoding it again.
- `json.loads(...)` of the second output should equal the original list. A title that already contains `&amp;` has to come out as `&amp;amp;` in the markup.
- For the limits, use `"x" * 60` and `"x" * 61`. For the invalid second entry, put a good record in front of a bad one and expect `ValueError`.
## Part 5 · Evidence
- If a title were stored as `Maps &amp; Art`, what would the JSON contain?
- Escaping belongs to one kind of output. Which of the two does not need it?
- Follow one title through both outputs and say what a person would read in each.

# HW-022
## Review notes
- Read the function like somebody who has to change it next year. What slows you down?
- Look at the spaces, the indentation, the name `CleanName`, and at what is missing under the `def` line.
- Three findings are enough. For the last question, think of a caller who writes `slip(branch="Bay", copies=2)`. Which small change to the function would make that line fail?
## Refactor
- Nothing that a caller can see may change: the name, the parameters, the default and the result.
- Put a space after each comma and around `+` and the `=` of an assignment. Give the local variable a name in small letters with an underscore. Add a docstring that explains the blank case.
- The docstring stands directly under the `def` line in triple quotes, and it starts with one short sentence that ends with a full stop. The default stays `copies=1`, without spaces around that `=`.
## Tests
- Write down the expected texts before you change the function, and run your tests on the old version first.
- Five cases: only spaces, padded text, no count, a count of 0, and both arguments by name.
- A count of 0 has to show up as 0 in the text. Only one of the five cases goes into the `if`. The others show what happens when it is skipped.

# LAB-19
## Part 1 · The static check
- `ast.parse` turns the text into a tree without running it. Where in the tree are the top-level functions?
- They are in `tree.body`. Look only at nodes of the type `ast.FunctionDef`, and skip names that start with an underscore.
- `ast.get_docstring(node)` gives the docstring or `None`, and a blank one counts as missing too. Collect `node.lineno` and `node.name`. If you never look inside classes or functions, methods and nested functions are left out by themselves.
## Part 2 · The shelf contract
- Three decisions, one after the other. Why are they separate `if` lines and not `elif`?
- Raise the error first. Then set `size` to the smallest name and let the next two checks replace it.
- For a count of 12, both of the later checks are true, and the last one wins. So the check for 5 has to come before the check for 10.
## Part 3 · Tests
- Write small pieces of source code as strings, the way `SAMPLE` does.
- Put five functions into one piece: public without a docstring, public with one, private, inside a class, and inside another function. Only the first should be reported.
- For `shelf_size`, the counts next to the limits show a wrong comparison: 4, 5, 6 and 9, 10, 11. For broken source, use `with self.assertRaises(SyntaxError):`.
## Part 4 · Review notes
- Take the function line by line for each count and answer every `if` with True or False.
- Only an error skips the lines below it. For the counts from 0 up, nothing is skipped.
- With `> 10`, just one count gets a different answer: the one that is exactly on the limit. For the limitations, ask what each check cannot see. Is the docstring true? Is every result right? Are there other mistakes?

# HW-023
## lookup
- Which question comes first: does the path exist, or is the method allowed?
- There are three `return` lines, one for each status. Each returns a number, a dictionary and a body.
- After the path check and the method check, only the good case is left. Its body is `json.dumps(...)` of a small dictionary with the one key `"title"`.
## Tests
- Write one test for each status, then one for an unknown path with a wrong method.
- Decode the good body with `json.loads` before you compare it. The error bodies are `None`, so use `assertIsNone`.
- An unknown path with `POST` gives 404, because the path is checked first. For the explanation: somebody just learned that this method is not allowed. What do they need to know next?

# LAB-20
## Part 1 · Read the count
- Decoding and checking are two steps. Which error belongs to which step?
- `json.loads` raises `JSONDecodeError` by itself. After it, check the shape: a dictionary with exactly one key, `"available"`.
- `type(n) is int` refuses `true`, `1.0` and `"7"` in one go. Then check the range. Everything that goes wrong after the decoding is a plain `ValueError`.
## Part 2 · The PUT handler
- Three outcomes, three statuses. Which `except` has to come first?
- `JSONDecodeError` is a kind of `ValueError`, so the special one stands above the general one. Change the stock only after `read_count` has worked.
- Write one log line in every case, such as `log.warning("stock %s", 400)`, with `log.info` for the success. The text and the count never appear in the log.
## Part 3 · Tests
- In `setUp`, make a new dictionary and get a logger by name, so that every test starts the same way.
- `with self.assertLogs("stock-test", level="INFO") as seen:` catches the log lines. `seen.records` is a list, and each record has `.levelname` and `.getMessage()`.
- Check three things each time: the status, the number in the dictionary, and that there is exactly one record. For the last idea in the list, make a good update first and a bad one after it.
## Part 4 · Evidence
- What would happen to broken JSON if the general `except` came first?
- It would get the status for a wrong shape. Say which number that is and why it misleads the caller.
- `assertLogs` looks at the records before they become lines of text. Which part of logging turns a record into a line?

# HW-024
## shared_paths
- Which collection finds what two lists have in common and drops repeats at the same time?
- Turn both lists into sets and use `&`. Then put the result in order.
- `sorted(...)` takes a set and gives back a list, which is what the task asks for. The two inputs stay as they are, because `set(...)` makes new collections.
## Tests
- Work out each expected list by hand and compare it with `assertEqual`.
- Four cases: a path that appears twice on one side, paths in the wrong order, an empty list, and two lists with nothing in common.
- For the explanation: two people can change the same file in different places, and two different files can still depend on each other. So what does an overlap really tell you?
## History and backport plan
- Draw one line of commits for stable and one for feature. Both start at A.
- D is the fix, but it uses a helper from C, and stable cannot take all of C. Which small part does it need?
- Go through the list in order: a new commit on stable with the fix and only the helper, what you would do if the helper cannot be separated, who owns it, the test that shows the routing error is gone, the tag and the way back. Then say what would make you stop and ask.

# LAB-21
## Part 1 · The decision
- What does `proposal` say about an empty dictionary? What does it say about the text `"failed"`?
- Two rules have to hold together: the three required names are all there, and every value is exactly `True`.
- `value is True` refuses 1, `"yes"` and everything else that only counts as true. Use `all(...)` once for the required names and once for the values, and join the two with `and`.
## Part 2 · Your tests
- Find two inputs that `proposal` accepts by mistake, one for each rule it forgets.
- Start from a good dictionary with the three required names. Each test changes one thing: take a name away, add an extra check that failed, use 1 in place of `True`.
- `assertIs(..., True)` checks for the real Boolean. A loop over the three names tests each missing one. Copy the dictionary before the call to show that it stays the same.
## Part 3 · AI review and release decision
- Read the case at the top again. Who made the suggestion, what may it do, and who decides?
- One counterexample has too few checks. The other has all of them, but one value only looks like a pass.
- The restore test failed, and nobody knows where the license comes from. What does the contract say about a check that did not pass? In the technical update, name the checks and their owners. In the desk note, use no technical words: what does it mean for the staff, and when will they hear more?

# HW-025
## choices
- Python compares pairs part by part, so `(1, 9) < (1, 10)` is true. What would happen with the texts `"1.9"` and `"1.10"`?
- Keep a build when three things are true: it has the right target, it is inside the first range and it is inside the second range. The lower end counts and the upper end does not.
- One range check looks like `low <= version < high`. Collect the versions in a set to drop repeats, and return them in order.
## Tests
- Use the sample data first, and work out the answer for `"east"` by hand.
- Test the ends on purpose. A version equal to the lower end is allowed, and a version equal to the upper end is not.
- For the order, use `(1, 10)` and `(1, 9)`. For an empty result, try a target nobody built for, and then two ranges that do not touch.
## Compare the empty results
- Both calls return `[]`, but for different reasons. How could a person tell them apart?
- In one case the right file does not exist yet. In the other case no version could ever fit.
- One next step is about asking for a build. The other is about changing one of the two requirements. Which belongs to which?

# LAB-22
## Part 1 · Differences
- For one package name there are three ways to be wrong. What are they?
- Look at every name that appears in either dictionary: `expected.keys() | observed.keys()`.
- Go through those names in sorted order and ask three questions: is it absent from `observed`, is it absent from `expected`, or are the two labels different? When none of them is true, add nothing.
## Part 2 · The audit
- What has to be checked before you look at any branch?
- Raise the `ValueError` above the loop. Then go through the branch names in sorted order.
- Each branch holds a pair: its runtime and its packages. A result is the name, whether the runtime is the approved one, and what `differences(...)` returns. A clean branch gets a tuple too, with an empty list.
## Part 3 · Your tests
- Give each test its own small dictionaries with one or two packages.
- Cover the three reasons, a clean branch, a branch where only the runtime is wrong, and one with both problems.
- For the order, put branch Z in front of branch A in the dictionary. For the invalid inventory, call `audit({}, "r", {})` and expect `ValueError`, even though there is no branch to look at.
## Part 4 · Trace and decision record
- Run the audit on the given data and read the two results side by side.
- One branch has the right interpreter and one wrong label. The other has several problems at once.
- For the rebuild, start with an empty environment and the reviewed list instead of repairing the old one. For the service test, think of something that only the running report can show, such as a finished page with the right font.

# HW-026
## issues
- Four checks, and none of them may stop the others.
- Collect the labels first and sort them at the end. `project.get("dynamic", [])` gives an empty list when the field is missing.
- The version is wrong when it is in both places or in neither place. Compare two yes-or-no answers: is it in `project`, and is it in the dynamic list? When the answers are equal, that is an issue. For the requirements, `not build.get("requires")` covers a missing list and an empty one.
## Tests
- The version can be right in two ways and wrong in two ways. That is four tests already.
- Make one good project and one good build. In each test, copy them and change one thing.
- For the order, break several things at once and compare the whole list. Copy both dictionaries before the call to show that they stay the same.
## Explain the tools
- One tool starts the build and another one does the work. Which of them is named in the sample?
- The front end is the command a person runs. The back end is named under `build-backend`, and it makes the wheel.
- To verify a dynamic version, look inside the finished wheel. For the last question, ask when each one is needed: while the package is being built, or while the program runs?

# LAB-23
## Part 1 · Wheel tags
- The fields are separated by dashes. Should you count them from the left or from the right?
- Take the ending `.whl` off first. A build number can add a field in the middle, so count from the right.
- `name.removesuffix(".whl")`, then split at the dashes. A slice with a negative start keeps the last three pieces. Turn them into a tuple.
## Part 2 · The review
- Five independent checks for each candidate. A failed check must not hide the next one.
- Start with an empty list of reasons, write five `if` lines, one for each label, and sort the list at the end.
- The digest of the bytes is `sha256(data).hexdigest()`. For the provenance, compare with `is not True`, because the number 1 does not count. The target check asks whether `tags(name)` is in `accepted`. The results themselves are sorted by filename.
## Part 3 · Your tests
- Start with a record in which everything is right, and change one part at a time.
- A mixed tag has parts that all exist, but not together, such as `("py3", "cp312", "any")`.
- For several failures, change the bytes, the destination and the paths in one record and compare the whole sorted list. For a build number, use a name such as `desk-1-7-py3-none-any.whl`.
## Part 4 · Decision record
- Take the three candidates one by one and read their lists of reasons.
- One candidate is clean, one has a single reason, and one has almost all of them.
- An empty list means "ready for review", not "approved". For the limits: a digest shows that these are the tested bytes. Does it show that they are safe? After a rebuild the bytes are new, so which checks have to be done again?

# HW-027
## first_crossing
- "Reaches or exceeds" is only one comparison sign away from the faulty version.
- Go through the list with `enumerate` and return the position as soon as a value is large enough.
- An equal value has to count too. `return None` stands after the loop. Remember that 0 is a real position and not a miss.
## Tests
- Which input makes `original` give a wrong answer?
- A value that is equal to the limit shows the defect. The example in the instructions has one.
- Call `original` with that input and write down what it really returns. Then check `first_crossing`. Add a match at position 0, an empty list, and a list in which several values qualify.
## Paper debugger trace
- You want the debugger to stop when something interesting happens, not on every pass.
- The interesting moment is when the value and the limit are equal. Write that as a condition.
- For `[1, 4, 6]` and 4, the first wrong decision is on the second pass. Write down the position, the value and the limit at that moment. What does the faulty version do next instead of returning? A safe log field is a plain number, such as the position.

# LAB-24
## Part 1 · The one-pass summary
- The faulty version reads all rows again for every request. What could you prepare once instead?
- Build a dictionary of totals from the rows first. Then go through the requests and look each one up.
- While you build, add to `.get(branch, 0)`. While you answer, use 0 for a branch that is not there. The result has one number for each request, in the same order and with the repeats.
## Part 2 · Your tests
- Work out the expected totals by hand. Do not copy them from what a function printed.
- What is the smallest input for which `original` is wrong? One branch is enough, but one delivery is not.
- Cover repeated requests, two branches whose deliveries alternate, an unknown branch, a delivery of 0, no rows, and no requests. Copy both lists first and compare them afterwards.
## Part 3 · The lost update
- Look at the line inside the inner `if`. What happens to the total when a second matching row comes?
- That line replaces the total. A useful breakpoint stops there only when the total already holds something.
- Your smallest case needs two rows with the same code. The first wrong step is the moment the second row is stored. The fix changes one sign on that line.
## Part 4 · The profile
- "Cumulative" includes the functions that were called. Which row contains everything?
- Do not add the cumulative times together, because the inner calls would be counted more than once.
- The original reads all the rows again for each request, so multiply. The index reads every row once, and after that each request needs one lookup. The function with the largest internal time is the first one to look at.
## Part 5 · Memory and recommendation
- Compare the two series. One of them stops growing.
- An index fills up and then keeps its size. The saved reports grow with every batch. Does that always mean a leak?
- For the experiment, run more batches of the same size, or drop the old reports and measure again. The recommendation has three parts: the change, a check that the totals stay right, and one number for the cost.

# HW-028
## The class
- A class with `__slots__` has a fixed list of attributes. Where does that list go?
- Put `__slots__` with the two names in the class body, above `__init__`. `format(shelf, "tag")` calls `__format__`, and `bytes(shelf)` calls `__bytes__`.
- `__format__(self, spec)` has three cases: an empty text, `"tag"`, and everything else, which raises `ValueError`. `:02` fills a number up to two digits. `__bytes__` takes the text from `format(self, "tag")` and encodes it.
## Tests
- Start with the example and write down all three results: the plain text, the tag and the bytes.
- The boundaries for the bay are 0 and 99. What should the tag look like for 0?
- A misspelled attribute, such as `shelf.ailse = "D"`, has to raise `AttributeError`. After you change the bay, call `bytes(...)` again and see whether it follows.
## Design notes
- What does an ordinary object carry around that an object with slots does not?
- If a subclass says nothing about slots, its objects get a dictionary again. What could the subclass write to avoid that?
- A subclass without new fields can use an empty tuple of slots. For the experiment, make a large number of objects of each kind and compare the memory, for example with `tracemalloc`.

# LAB-25
## Part 1 · The branch module
- A module can have a function named `__getattr__`. Python calls it only when a name is not found.
- Create the module and set `branch` and `__all__`. Then define two small functions inside `make_branch` and store them on the module as `__getattr__` and `__dir__`.
- In the hook, any name other than `"summary"` raises `AttributeError`. For `"summary"`, add the branch to `events`, build the text from the name, a slash and the number of different codes, store it on the module and return it. From then on the name is found, so the hook stays quiet.
## Part 2 · Invalidation
- The cached result is an ordinary attribute now. Where does a module keep its attributes?
- They are in `module.__dict__`. Do not read `module.summary` and do not use `hasattr`, because both can start a build.
- `.pop(name, None)` on a dictionary removes an entry and does not complain when there is none.
## Part 3 · Your tests
- Check the events list in every test. It shows how often a summary was built.
- Read twice and expect one event. Add a code, read again and expect the old result. Then invalidate and read once more.
- `dir(module)` has to return the two names without adding an event. For independent modules, build two with their own lists and change only one of them. For an unknown name, use `assertRaises(AttributeError)`.
## Part 4 · Design notes
- How does `hasattr` find out whether a name exists?
- It tries to read the attribute. With your hook in place, what does that reading do?
- The hook always uses the same list object, so it sees new deliveries, but only when it builds. Which part of a program knows that a delivery was accepted? For the last question: `from module import *` follows `__all__`, while `module.anything` works for every name.

# HW-029
## Frame.render
- `Frame` adds the brackets. Who supplies the text between them?
- Ask the next class with `super()`, the way `Stamp` does.
- Put one bracket in front of `super().render(...)` and one behind it. You do not need to know which class comes next.
## Tests
- Write down all three results before you run anything: `Desk`, `Kiosk` and `Frame` alone.
- The first parent works on the outside. Which of the two is on the outside in `Kiosk`?
- `Desk` puts the brackets around everything. `Kiosk` puts them around the code only. Use a second code as well, so that a fixed text would fail.
## The trace
- `Desk.__mro__` shows the order in which Python asks the classes.
- It starts with the class itself, then come its parents from left to right, then the shared base class.
- About `Base.render`: when `Frame` is used alone, the next class is `Base` anyway, so nobody notices. What would be left out in `Desk`? About the protocol: it checks that there is a method named `render`. Does it ever run it?

# LAB-26
## Part 1 · The formatter family
- Everything lives inside `new_family`, so each call starts with a new, empty dictionary.
- Define `class Formatter:` inside the function and give it an `__init_subclass__` with a keyword-only `key`. The inner code can use the dictionary, because it belongs to the function around it.
- In the hook, pass the other keywords on with `super()`, refuse `""` and a key that is taken, then store the class under its key. `make` takes the class out of the dictionary and calls it. An unknown key raises `KeyError` by itself, and a missing `key` raises `TypeError` by itself.
## Part 2 · Your tests
- Make a new family in every test, so that the tests cannot disturb each other.
- To see when objects are created, give one class an `__init__` that appends to a list. The list has to be empty after the definition and get one entry for each `make`.
- For an empty or repeated key, put the whole `class` statement inside `with self.assertRaises(...):`. Then call `make` to show that the first class is still registered. For two families, register a key in one and ask the other for it.
## Part 3 · Interface notes
- A protocol that can be checked while the program runs only looks for the name of the method.
- `Renderer` needs `@runtime_checkable` above it and a `render` method with type hints. `Broken` needs a method with the same name that cannot be called with one code.
- A `render` that accepts no code at all fails with a `TypeError` when you call it with one. For the other question: the hook works for every subclass by itself. When would you rather choose class by class?
