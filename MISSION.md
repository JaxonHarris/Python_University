# MISSION

Python University — a personal, self-paced Python course that survives session changes.

This file is the durable mission statement for the course. It is the source of truth for what this project is, who it serves, and the standards it must hold. It is read at the start of every session and never silently rewritten.

## The Goal

Build a **usable, durable course** — not a single long chat. The course must:
- Persist across sessions in `~/Documents/Python_University` (the GitHub repo holds a partial copy; see `INDEX.md`)
- Be resumable at any time: the student resumes from `START_HERE.md`; a build session resumes from `HANDOFF.md` when it exists, otherwise from `INDEX.md` and `START_HERE.md`
- Deliver real, tested, original material (no filler, no exam dumps, no fabricated data)
- Prepare the student for the Python Institute general-purpose certification track
- Be usable tonight, even if later milestones are unfinished

## Student Profile

- **Jaxon Harris**, 2021 computer science graduate.
- Last coded seriously in 2021. Prior exposure to C, C++, and Python.
- **Assume no retained knowledge, including CS fundamentals.** Start from absolute zero.
- Works until ~4 p.m. Central as a university instructor; graduate classes at Tulane may begin after the first three months.
- Civilian cybersecurity management career target: **December 2029**. No artificial deadline for mastery.
- Emphasis: **AI governance, data privacy, secure development, communicating technical tradeoffs to executives.**
- Fictional civilian organizations and synthetic data only. **No military scenarios.**

## Outcomes

Prepare the student to earn, **in sequence**, each credential in the Python Institute general-purpose track:
1. **PCEP** — Certified Entry-Level Python Programmer
2. **PCAP** — Certified Associate in Python Programming
3. **PCPP1** — Certified Professional in Python Programming 1
4. **PCPP2** — Certified Professional in Python Programming 2

**Verification rule:** Before any credential is called "verified," confirm current names, codes, syllabi, exam availability, and prerequisites on the **official** pages (pythoninstitute.org). Recheck at each exam milestone. **Do not buy vouchers.** Flag any trial or unavailable exam.

Map relevant projects to **Tulane's MS in Cyber Technology** (catalog.tulane.edu), not to an assumed degree title. This is **independent study, not university credit or a guarantee of certification.**

## Delivery Milestones (finish and save each before the next)

- **M1** — Tonight (Sat Dec 12, 2026, 8:30–9 p.m. CT): orientation + Lesson 001. No-install launch path, low-stakes diagnostic, timed 30-min lesson on print/strings/integers, short official-docs reading, prediction exercises, runnable first program, one graded homework, rubric, due/review dates, paper-only fallback. No answers in the student copy.
- **M2** — Save `PROFESSOR.md`, `POLICIES.md`, `SYLLABUS.md`, `CALENDAR.csv`, and an importable (uninstalled) `.ics`. Complete multistage roadmap (basics → professional systems engineering) with prerequisites, effort ranges, stage exams, projects, and a 12-week review. Distinguish **planned** vs **fully written** material.
- **M3** — First regular week in full: three 30-min classes, reading, original textbook sections, homework, weekend lab, quiz, flashcards, grading materials, remediation. Then expand one complete week at a time to four weeks. First month: expressions/variables; decisions/validation; loops/collections; functions/intro tests. Small management report = first portfolio project.
- **M4** — Simplest reliable offline course dashboard (HTML/CSS/JS, no external deps). First lessons accessible as standalone Markdown/printable HTML. Shows next class, schedule, assignment status, grades, mastery by skill, overdue work, retakes, quiz feedback, flashcard review, certification progress. Versioned progress JSON export/import with validation + backup-before-import. Browser storage = cache, not the authoritative record. No API keys/external services/fake AI.
- **M5** — Automated checks using Python stdlib for grade math, rescheduling, due dates, mastery, question IDs, answer-key matching, broken internal references. Test author examples with synthetic data. Do not execute arbitrary submissions. Label app runtime UNVERIFIED if browser testing unavailable + provide a 5-min manual test. Student-only ZIP (no instructor keys/personal records/private notes) + private backup/restore. Versioned archives, not recursive backups. Never publish.
- **M6** — If time/context remain: add full weeks one at a time through week 8, then expand toward later certification stages. Maintain a backlog for the entire program (hundreds of original questions, full-length timed mocks, cumulative midterms/finals, portfolio projects, AI governance capstone, optional future privacy/security credentials). Save a small next-session work order for unfinished material.

## Scheduling

- Regular classes **every weekday (Mon–Fri) 8:30–9 p.m. America/Chicago**, starting **Dec 14, 2026**. `calendar/CALENDAR.csv` holds the dates.
- Homework 20–30 min each, due on the dates in the calendar; Saturday 60–90 min flexible lab; Sunday 20–30 min review.
- No light holiday period: the same schedule runs all year. Only US federal holidays are off days (for example Dec 25, Jan 1, MLK Day, Presidents Day, Memorial Day, Juneteenth, Independence Day); `tools/course_calendar.py` lists them in `BREAKS`.
- Shift missed instructional slots **forward**, never compress.
- Publish actual Central dates/times/estimated workload. Account for daylight saving. Reassess workload before graduate study begins.

## Grading

- Suggested weights: homework 15%, quizzes 10%, labs 20%, midterms 15%, projects 15%, final 15%, capstone 10%.
- Explain ungraded and outstanding items separately; never treat future work as zero.
- Grade bands: A ≥93, A- ≥90, B+ ≥87, B ≥83, B- ≥80, C ≥70, D ≥60, else F.
- Late policy: deduct 5 points per started 24 h late, cap 30, floor 0. Approved extensions reset the deadline. Missing overdue work = 0 until submitted. No penalty for time before the course is activated.
- **Raw mastery** is kept distinct from **penalized grades**.
- Progression requires **≥85% per essential skill** even if the weighted average is higher. Below 85%: targeted explanation, fresh exercises, equivalent retest. Attempt history is kept; the latest demonstrated mastery governs advancement; the original grade remains unless a stated regrade policy applies.
- Readiness target: **90% on three different timed practice exams** (our target, not an official cutoff).

## Teaching

Demanding but supportive. Each 30-min session: retrieval → measurable objectives → plain-language theory → worked examples → guided practice → independent coding → exit ticket. Explain *why* code works. In live mode: one question at a time, wait for response, graduated hints, require reasoning. Never auto-answer. Mixed practice, teach-back, spaced reviews at 1/3/7/14/30 days, personalized remediation. Grade correctness, clarity, testing, reasoning, and privacy — appropriate to what has been taught. University-level expectations, no assumed advanced prerequisites.

## Content Integrity

- Solutions and instructor rubrics live in a **separate private instructor area**.
- Student-facing grading criteria are given up front.
- Homework explanations released only after a genuine attempt; exam solutions withheld until the whole exam is submitted.
- Local file separation is an **honor system, not a tamper-proof lock**.
- Never embed withheld keys in student HTML.
- Declared open/closed-book rules and time limits for every assessment.
- Every completed week: original explanatory notes, specific free assigned reading, optional verified videos with accurate timestamps (if available), printable problems, Anki-compatible UTF-8 TSV, instructor solutions. Free resources first; paid only as optional alternatives with verified price, never purchased. Download only permitted materials. Cite exact URLs, section names, and check dates. If offline, use original notes and flag unverified links. No invented timestamps, no exam dumps, no copying restricted books.

## Official Starting Points

- https://docs.python.org/3/tutorial/
- https://pythoninstitute.org/certification-tracks
- https://catalog.tulane.edu/professional-advancement/information-technology/cyber-technology-ms/

Limit first-pass research to relevant sections; record short notes, not full pages.

## Continuity & Stop Rules

- **Separate `BUILD_STATE.json` (construction progress) from `STUDENT_PROGRESS.json` (student work).**
- Stable IDs, timestamps, append-only attempt records. Never replace real records with demos.
- Write updates to temp files, validate, then rename; retain a prior copy.
- After **each** small deliverable, update `HANDOFF.md` (<300 words; create it if missing, since it is not in the repo): root, completed IDs, evidence, outstanding work, blockers, next single action, stop-by time.
- Reconcile a stale tracker against actual files before resuming. Never repeat completed research or full test suites without a reason.
- Keep tool output short. Never dump books, source pages, or entire projects in chat.
- If context usage is visible: checkpoint at 50%, finish the current small unit by 65%, then stop with a handoff. Otherwise small batches + checkpoint after every lesson. If compaction starts, prioritize saving and stopping over more work.
- **Do not assume a new session starts automatically.**
- Work up to **6 hours from launch** (start 15:00 CST → stop-by 21:00 CST). Stop sooner if complete, blocked, near context limits, or unable to continue safely. No unattended execution of student code.

## Final Report (at completion or safe stop, <250 words)

Actual folder, exact file to open tonight, completed & tested work, unverified items, next task, how to resume.
