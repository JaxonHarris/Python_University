# Study desk | Local guide

The friendliest way in is the course home: open **index.html** in the course's
top folder. It shows what's up next, a searchable map of every stage and pack,
and opens Markdown guides in a readable offline reader (read.html). Homework,
labs and other starter files open in code.html with a Save .py button. Ticks,
quiz scores and scores you enter are kept in this browser's local storage
(clearing site data removes them); the course home turns them into a pace
warning, a running grade and review suggestions. After
editing any .md file or the calendar, run `python3 tools/build_course_home.py`
and `python3 tools/add_lesson_nav.py` so the home page and lesson bars stay current.

Open **index.html** directly in a current browser with JavaScript enabled.
Keep this folder beside lessons and calendar. There is no server, sign-in,
telemetry or automatic reading of personal files. External textbook references
in the lessons are optional.

The course opens at L002 by default. Use Reopen for the first lesson if you
want to start from the beginning. This is a starting position. Calendar dates
alone never mark lessons complete. Assignment buttons record your own status
and do not send, grade or submit files.

## Keep your record

1. Start each session by opening **My records** and choosing your latest Study
   Desk v1 JSON export, if you have one. An empty tab starts with no attempts.
2. Save the current session backup when prompted, even for an empty tab.
   Select the downloaded backup so the dashboard can verify it before allowing
   replacement. Check the incoming entry count. Replacement loads the chosen
   file into this tab. It does not merge two histories.
3. In **Results**, enter the feedback you received. Use consistent skill names.
   The latest raw result governs mastery for that skill. Enter a grade once,
   after any adjustment. Repeat attempts preserve the original grade.
   For a timed mock, choose the track and use the same exam ID every time
   you repeat that form. Use A, B or C for course forms. The desk treats
   A, Form A and a matching track prefix such as PCAP-A as the same form. A retake of one form cannot count as a new exam.
4. Before closing, **Export JSON** and verify that the download completed.
   Keep your newest export and a prior copy privately. Browser memory is
   temporary. Changes in different tabs do not synchronize.

Use only dashboard exports. The format has a format identifier, version and
an ordered list of timestamped entries for completion, reopening, attempts and
card reviews. It is independent of other progress-file formats. Homework
overdue labels follow the published CSV deadlines. If you have a separate
approved extension, use the revised schedule before interpreting that label.
Flexible labs and quizzes have no invented cutoff time.

Choose the stage and activity in Results for midterms, portfolios,
the Stage 4 fallback, capstone and final. Use the certification track
only for a timed practice form. Enter the instructor-adjusted percentage
in the grade field and the original skill percentage in the raw field.

Cards use Central dates. A miss resets the next review to one day.
Successive recalls schedule intervals of 1, 3, 7, 14 and then 30 days.
A Sunday or course holiday shifts the review forward to the next study day.

## Five-minute check with a fresh tab

- Open a lesson and its printable copy. The desk should stay open.
- Mark a class complete and confirm the next lesson changes. Reopen the class.
- Reveal a card and mark it recalled. The next card should appear.
- Record two synthetic quiz attempts for one skill, first at 70% with a grade
  of 65%, then at 85% raw. Check that both attempts remain visible, mastery
  updates and the original grade stays at 65%.
- Export this synthetic session. In another fresh tab, choose the export and
  confirm that replacement is locked until you save and verify that tab's
  backup. Open the record and check the two attempts. Keep test data separate
  from your own record.
