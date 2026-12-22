"""Browser checks for "Python University Dashboard.html" (Playwright, offline).

    python3 checks/dashboard_app_browser.py

Checks that the dashboard opens from disk, that the bundled Python runs, that
every worked lab passes its checker inside the browser, that every homework key
passes its own hidden checks while the blank starter does not (except refactor
tasks whose starter already behaves correctly), that every quiz sample answer is
accepted, that every assignment can be submitted, that every link opens a
dashboard screen, that the course opens one step at a time, that finishing a lesson
saves without downloads, that a program which writes a file leaves the code in
place, that an unedited starter is not kept as work, that hints open one level at a
time, that guides show the student's own dates and open their examples, that the key
shows several solutions beside the student's own code, that the steps to a Python exam
work from the last workshop to the week off after it, that a student can start later in
the course with or without the placement test, and that simulated students
(schedule_students.js) get sensible dates all the way through.
"""
from pathlib import Path
import json
import re
import sys
from html import unescape

from playwright.sync_api import TimeoutError as PlaywrightTimeout, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
URL = (ROOT.parent / "Python University Dashboard.html").as_uri()
# Refactoring homework: the starter is working legacy code, so it passes the behavior checks.
STARTER_ALREADY_WORKS = {"HW-022", "HW-042"}


def frame_pages():
    """Course pages that open inside the dashboard. Quizzes and printouts have their own screens."""
    return [path for path in sorted((ROOT / "lessons").rglob("*.html"))
            if not re.search(r"quiz_week|printable", path.name) and "src" not in path.parts]


def student(browser, done=()):
    """A page for someone who has set up the course and finished only the lessons in `done`.

    Right after a reload Chromium can start with an empty localStorage, so this start can be written
    again. Its old `saved` time lets the dashboard's second copy (IndexedDB) win, as it does for a student."""
    page = browser.new_page(offline=True)
    page.add_init_script("""if (window.top === window && !localStorage.getItem('pythonUniversity.dashboard.v1'))
        localStorage.setItem('pythonUniversity.dashboard.v1', JSON.stringify({version: 1, welcomed: true, saved: '2026-01-01T00:00:00.000Z',
            done: %s, setup: {start: '2027-01-04', studyDays: [1, 2, 3, 4, 5], perDay: 1, labDays: [6], labsPerDay: 2, holidays: 'us',
                    customHolidays: [], breaks: [], latePolicy: false, gradeMode: 'self', lockedDue: {}, pausedFrom: null, classTime: ''}}));
        if (window.top === window) addEventListener('DOMContentLoaded', () => { if (window.PU) PU.clock = () => '2027-01-04'; });
        """ % json.dumps({lesson: "2027-01-04T18:00:00.000Z" for lesson in done}))
    return page


def created_files(browser):
    """A program that writes a file: the file opens as a tab and the student's code stays."""
    failures = []
    page = student(browser, ["L000", "L001"])
    page.goto(URL + "#item/HW-001")
    code = 'with open("notes.txt", "w") as out:\n    out.write("kept")\nprint("done")\n'
    page.locator("#ed textarea").fill(code)
    page.locator("#run").click()
    page.locator("#out", has_text="done").wait_for(timeout=120000)
    files = page.evaluate("PU.store.get().drafts['HW-001'].files")
    if files != {"hw_001.py": code, "notes.txt": "kept"} or page.locator("#ed textarea").input_value() != code:
        failures.append("running a program that writes a file changes the student's files: %r" % files)
    page.locator("#ed [data-f='notes.txt']").click()
    page.locator("#ed [data-del]").click()
    page.locator(".modal button", has_text="Delete").click()
    page.wait_for_function("!('notes.txt' in PU.store.get().drafts['HW-001'].files)")
    if page.locator("#ed textarea").input_value() != code or page.locator("#ed [data-del]").count():
        failures.append("the homework file itself can be deleted, or is gone after deleting another file")
    page.close()
    return failures


def lesson_end(browser):
    """The exit ticket and "Finish lesson": progress updates and nothing is downloaded."""
    failures, downloads = [], []
    page = student(browser, ["L000"])
    page.on("download", lambda d: downloads.append(d.suggested_filename))
    page.goto(URL + "#item/L001")
    lesson = page.frame_locator("iframe.frame")
    lesson.locator("#exit").fill("Quotes make text, so + glues.")
    lesson.get_by_role("button", name="Finish lesson").click()
    lesson.locator(".pu-finish h2", has_text="is finished").wait_for()
    page.locator("[data-welcome]").wait_for()   # no folder yet: the setup steps open
    page.locator("[data-skip]").click()
    state = page.evaluate("PU.store.get()")
    if "L001" not in state["done"]:
        failures.append("finishing a lesson does not update progress")
    if state["outbox"].get("submissions/lesson_001_exit.txt") != "Quotes make text, so + glues.":
        failures.append("the exit ticket does not wait for the course folder")
    page.reload()
    lesson.locator(".pu-finish h2", has_text="is finished").wait_for()
    if lesson.locator("#exit").input_value() != "Quotes make text, so + glues.":
        failures.append("the exit ticket is gone after a reload")
    if downloads:
        failures.append("downloaded instead of saving: %s" % downloads)
    page.close()
    return failures


def one_at_a_time(browser):
    """Lessons and homework open in order, and each step leads to the next one."""
    failures = []
    page = student(browser)
    page.goto(URL + "#item/L002")
    for item in ["L002", "L001", "HW-001", "LAB-01", "QUIZ-01", "S1-M1", "FINAL"]:
        page.goto(URL + "#item/" + item)
        page.locator("#locked").wait_for()
        if page.locator("iframe.frame, #ed, #start").count():
            failures.append(item + " can be opened before the steps it needs")
    page.goto(URL + "#item/L003")
    page.locator("#locked a.btn", has_text="L000").last.click()
    lesson = page.frame_locator("iframe.frame")
    for number in ["L000", "L001"]:
        page.locator("#lessonHead h1", has_text=number).wait_for()
        page.locator("#lessonDone button").click()
        lesson.locator(".pu-finish .btn, .pu-finish a", has_text="Next").first.click()
    page.locator("#ed textarea").wait_for()
    if not page.url.endswith("#item/HW-001"):
        failures.append("Lesson 001 does not lead to its homework: " + page.url)
    if page.evaluate("PU.schedule.isOpen('L002')"):
        failures.append("Lesson 002 opens before the homework of Lesson 001 is submitted")
    page.locator("#submit").click()
    page.locator(".modal button", has_text="Submit").click()
    page.locator(".workhead a.btn", has_text="L002").click(timeout=120000)
    lesson.locator("#exit").wait_for()
    # The lesson shows the student's date for it, not the date in the course calendar.
    shown = lesson.locator(".when").first.inner_text()
    if shown != page.evaluate("PU.dates.fmt(PU.dueOf('L002'))"):
        failures.append("Lesson 002 shows " + shown)
    page.close()
    return failures


def guides(browser):
    """A pack guide lists the student's dates, and a guide's example opens in the practice pad."""
    failures = []
    page = student(browser, ["L000"])
    page.goto(URL + "#doc/lessons/week_01/README.md")
    rows = page.locator("#guideDates li").count()
    if rows != 8:
        failures.append("the Pack 1 guide lists %d dates, not 8" % rows)
    page.goto(URL + "#doc/lessons/stage_01/README.md")
    code = page.locator("#docBody pre[data-lang=python]").first.inner_text().rstrip()
    page.locator("#docBody button.try").first.click()
    if page.locator("#pad #ed textarea").input_value().rstrip() != code:
        failures.append("Try this code does not open the example")
    page.goto(URL + "#doc/lessons/stage_01/practice.md")
    page.locator("#docBody pre[data-lang=python]").first.wait_for()
    if page.locator("#docBody button.try").count():
        failures.append("a closed-book page offers to run its code")
    # A workshop has its own screen, which keeps the order.
    page.goto(URL + "#doc/lessons/stage_01/syntax.md")
    page.locator("#locked").wait_for()
    page.close()
    return failures


def starters(browser):
    """Opening a starter saves nothing. A copy of an old starter gives way to the new one, and edited work stays."""
    failures = []
    page = student(browser, ["L000", "L001"])
    page.goto(URL + "#item/HW-001")
    page.locator("#ed textarea").wait_for()
    page.goto(URL + "#today")
    page.wait_for_function("!document.querySelector('#ed')")
    if page.evaluate("'HW-001' in PU.store.get().drafts"):
        failures.append("looking at a homework saves it as started work")
    now = (ROOT / "lessons/week_01/hw_002.py").read_text(encoding="utf-8")
    old = now.replace("# Complete each TODO with expressions using the supplied variables.\n# Predict each output first, then run the file and compare.\n",
                      "# Due Tue Dec 22, 2026 by 11:59 p.m. CT, after L003.\n# Work in a copy. Complete each TODO with expressions using the supplied\n"
                      "# variables. Predict each output first, then run the file and compare.\n")
    old = old.replace("top to bottom, then submit it.", "top to bottom. Submit your copy\n# as submissions/hw_002/hw_002.py. Keep this starter unchanged.")
    for text, kept in [(old, False), (old + "print(1)\n", True)]:
        page.evaluate("text => { PU.store.get().drafts['HW-002'] = {files: {'hw_002.py': text}}; PU.store.save('test'); }", text)
        page.reload()
        page.wait_for_function("window.PU && PU.store && PU.store.get().setup")
        if page.evaluate("'HW-002' in PU.store.get().drafts") != kept:
            failures.append("an edited copy of an old starter is lost" if kept else "an old starter that nobody edited stays")
    page.close()
    return failures


def hints(browser):
    """Hints open one level at a time and are still open after a reload."""
    failures = []
    page = student(browser, ["L000", "L001"])
    page.goto(URL + "#item/HW-001")
    page.locator("#hints summary").click()
    exercise = page.locator("#hints .hintset").first
    for level in (1, 2, 3):
        exercise.locator("[data-hint]", has_text="Show hint %d of 3" % level).click()
        if exercise.locator(".hint").count() != level:
            failures.append("hint %d does not open by itself" % level)
    if exercise.locator("[data-hint]").count() or page.locator("#hints .hint").count() != 3:
        failures.append("the hints of one exercise do not stop at three")
    page.wait_for_timeout(500)      # Chromium can lose what was saved just milliseconds before a reload
    page.reload()
    try:
        page.locator("#hints .hint").nth(2).wait_for(state="attached", timeout=10000)
    except PlaywrightTimeout:
        failures.append("opened hints are gone after a reload")
    page.close()
    return failures


def solutions(browser):
    """After submitting, the key shows each solution on its own tab beside the student's own code."""
    failures = []
    page = student(browser)
    page.goto(URL + "#item/HW-045")
    page.locator("#locked").wait_for()
    code = ("import re\nGAPS = re.compile(r'\\s+')\nNOT_USED = 1\n\n\ndef tidy(text):\n    return GAPS.sub(' ', text.strip())\n\n\n"
            "def menu(text):\n    pages = {'opening hours': 'H', 'branch map': 'L'}\n    return pages.get(tidy(text.casefold()), 'DESK')\n")
    page.evaluate("""async code => {
        const it = PU.item('HW-045');
        await PU.work.submitWork(it, {[it.file]: it.files[it.file] + '\\n\\n' + code}, () => {});
    }""", code)
    page.goto(URL + "#results/HW-045")
    tabs, way = page.locator(".solutions [data-way]"), page.locator(".solutions .way:visible")
    tabs.first.wait_for()
    mine, first = way.locator("pre").all_inner_texts()
    if tabs.count() != 3 or not way.locator(".pill", has_text="Most common style").count():
        failures.append("the key does not show three solutions with the most common one marked")
    if any(line not in mine for line in code.splitlines() if "NOT_USED" not in line) or re.search("NOT_USED|TODO|unittest", mine):
        failures.append("the student's own code is not shown correctly beside the solutions: " + mine)
    tabs.nth(1).click()
    if way.count() != 1 or way.locator("pre").last.inner_text() == first:
        failures.append("the second solution does not open")
    page.close()
    return failures


# Finish everything before `last`, each thing on the day it is due. Every score is 90%.
FINISH_BEFORE = """last => {
    const S = PU.schedule, D = PU.dates, s = PU.store.get();
    let day = D.today();
    PU.clock = () => day;
    while (S.upNext()[0].id !== last) {
        const it = S.upNext()[0], due = S.plan().items[it.id].due;
        if (due > day) day = due;
        if (S.isClicked(it)) s.done[it.id] = D.stamp();
        else s.subs[it.id] = {attempts: [{n: 1, at: D.stamp(), due, parts: [{label: 'All', kind: 'auto', max: 10, score: 9}]}]};
        PU.store.save('test');
    }
    if (S.plan().items[last].due > day) day = S.plan().items[last].due;
}"""


# Choose the right letters on screen, except for the first `wrong` questions, which stay empty.
ANSWER = """async ([id, wrong]) => {
    const key = (await PU.keys(id)).md;
    PU.item(id).exam.questions.slice(wrong).forEach(q => {
        for (const letter of key.split('### ' + q.id)[1].match(/[*][*]([A-D]+)[*][*]/)[1])
            document.querySelector('[data-k="' + q.id + '|0"][value="' + letter + '"]').click();
    });
}"""


def exam_steps(browser):
    """Workshop, review session, practice exam, the page for the real exam and the week off after it."""
    failures = []
    page = student(browser)
    page.goto(URL)
    page.wait_for_function("window.PU && PU.exams && PU.store.get().setup")
    page.evaluate(FINISH_BEFORE, "S1-W10")

    def opened(item):
        return page.evaluate("id => PU.schedule.isOpen(id)", item)

    def visit(place):
        page.goto(URL + "#" + place)
        page.evaluate("PU.route()")

    # The last workshop: the answers are kept, and the notes open when it is finished.
    visit("item/S1-W10")
    page.locator("#answers").fill("G5.1.1 The module name comes first.")
    if page.locator("#notes h2").count() or opened("PCEP-REVIEW"):
        failures.append("a workshop shows its notes or opens the next step before it is finished")
    page.locator("[data-finish]").click()
    page.locator("[data-skip]").click()     # no folder yet: the setup steps open
    page.locator("#notes h2", has_text="Answer notes").wait_for()
    if "G5.1.1" not in page.evaluate("PU.store.get().outbox['submissions/workshops/s1_w10.txt'] || ''"):
        failures.append("the answers of a workshop do not wait for the course folder")

    # The review session: a missed exercise comes back first.
    visit("item/PCEP-REVIEW")
    exercises = page.locator("#ten .exercise")
    missed = exercises.nth(3).get_attribute("data-id")
    exercises.nth(3).locator("[data-show]").click()
    exercises.nth(3).locator("[data-mark='0']").click()
    page.locator("#more").click()
    if exercises.count() != 10 or missed not in [e.get_attribute("data-id") for e in exercises.all()[:5]]:
        failures.append("the review session does not bring a missed exercise back first")
    if opened("PCEP-A"):
        failures.append("the practice exam opens before the review is finished")
    page.locator("[data-finish]").click()

    # The practice exam on screen, with the first question left empty.
    visit("item/PCEP-A")
    page.locator("#begin").click()
    page.locator("#finish").wait_for()
    page.evaluate(ANSWER, ["PCEP-A", 1])
    page.locator("#finish").click()
    page.locator("[data-yes]").click()
    page.locator("h2", has_text="Score by section").wait_for()
    rights = page.locator("tbody .pill").all_inner_texts()
    if rights != ["5 of 6", "8 of 8", "9 of 9", "7 of 7", "5 of 5"]:
        failures.append("the sections of the practice exam show " + ", ".join(rights))
    if page.locator(".banner", has_text="1 of 3 forms").count() != 1:
        failures.append("the results do not say how close the student is to the target")
    grade = page.evaluate("PU.grades.course().pct")
    if abs(grade - 90) > .01:
        failures.append("a practice exam changes the course grade: %s" % grade)
    page.locator("#again").click()
    page.locator("#begin").wait_for()

    # The real exam: a date, a week off after it, the reminder, and back to work early.
    visit("item/PCEP-EXAM")
    page.locator("#save").click()
    if opened("L014") and not page.evaluate("PU.schedule.isFinished('L014')"):
        failures.append("the course goes on before the student says what happens with the exam")
    if page.locator("#examDate").is_visible():
        failures.append("the exam date shows before the student has one")
    page.locator("input[value=booked]").check()
    day = page.evaluate("PU.dates.addDays(PU.dates.today(), 3)")
    page.locator("#examDate").fill(day)
    page.locator("input[name=rest][value=yes]").check()
    page.locator("#save").click()
    page.locator(".banner", has_text="Your PCEP exam is on").wait_for()
    weeks = page.evaluate("PU.schedule.breaks()")
    if [(w["name"], w["from"], w["to"]) for w in weeks] != [("Week off after PCEP", page.evaluate("d => PU.dates.addDays(d, 1)", day), page.evaluate("d => PU.dates.addDays(d, 7)", day))]:
        failures.append("the week off is not the week after the exam: %r" % weeks)
    visit("schedule")
    if page.locator(".day.off", has_text="Week off after PCEP").count() != 1:
        failures.append("the schedule does not show the week off")
    page.evaluate("d => { PU.clock = () => d; }", page.evaluate("d => PU.dates.addDays(d, 2)", day))
    visit("today")
    if page.locator(".banner", has_text="How did your PCEP exam go?").count() != 1:
        failures.append("Today does not ask how the exam went")
    page.locator("#endBreak").click()
    if page.evaluate("PU.schedule.dayOff(PU.dates.today())") or page.locator("#endBreak").count():
        failures.append("the week off cannot be ended early")
    visit("item/PCEP-EXAM")
    page.locator("input[value=passed]").check()
    page.locator("#save").click()
    visit("grades")
    if page.locator(".card", has_text="Python exams").locator(".pill", has_text="Passed").count() != 1:
        failures.append("Grades does not show the exam as passed")

    # The letters in the key of every form score 100%.
    failures += page.evaluate("""async () => {
        const bad = [];
        for (const it of PU.items.filter(i => i.form)) {
            const key = (await PU.keys(it.id)).md, answers = {};
            it.exam.questions.forEach(q => { answers[q.id + '|0'] = key.split('### ' + q.id)[1].match(/[*][*]([A-D]+)[*][*]/)[1]; });
            const a = await PU.work.submitQuiz(it, answers, () => {});
            if (a.parts.some(p => p.score !== 1)) bad.push(it.id + ': its own key does not score 100%');
        }
        return bad;
    }""")
    page.close()
    return failures


def starting_point(browser):
    """The setup question about where to begin, the placement test, and what happens to the packs before the start."""
    failures = []
    page = browser.new_page(offline=True)
    page.add_init_script("addEventListener('DOMContentLoaded', () => { if (window.PU) PU.clock = () => '2027-01-04'; });")
    page.goto(URL)
    page.wait_for_function("window.PU && PU.exams")

    def setup(level, pack=None):
        """Go through the setup screens and choose where to begin."""
        page.locator("[data-next]").click()
        page.locator("input[name=where][value=%s]" % level).check()
        if page.locator("#wPack").is_visible() != (level == "later"):
            failures.append("the list of levels does not belong to the choice " + level)
        if pack:
            page.locator("#wPack").select_option(pack)
        while page.locator("[data-next]").count():
            page.locator("[data-next]").click()

    def take(level, wrong):
        page.locator("a.btn", has_text="Start the test" if level == 1 else "Try level %d" % level).click()
        page.locator("#begin").click()
        if page.locator("[data-skip]").count():
            page.locator("[data-skip]").click()     # no folder yet: the setup steps open
        page.locator("#finish").wait_for()
        page.evaluate(ANSWER, ["PLACE-%d" % level, wrong])
        page.locator("#finish").click()
        page.locator("[data-yes]").click()
        page.locator("h1", has_text="Find your starting point").wait_for()

    page.locator("[data-skip]").click()
    setup("test")
    take(1, 1)
    take(2, 6)
    rights = page.locator("tbody .pill").all_inner_texts()
    if rights != ["14 of 15", "9 of 15"] or page.locator("a.btn", has_text="Try level").count():
        failures.append("the placement test shows %s after 1 and 6 wrong answers" % rights)
    if page.locator("#startPack").input_value() != "5":
        failures.append("the placement test suggests Pack " + page.locator("#startPack").input_value())
    if page.evaluate("Object.values(PU.store.get().subs).some(s => s.attempts[0].parts.some(p => p.model))"):
        failures.append("the placement test keeps its answers, and they are part of a practice exam")
    page.locator("#startHere").click()
    page.locator("h1", has_text="Welcome").wait_for()

    # The packs before the start are skipped. They stay open and out of the grade, until something is submitted.
    first = page.locator(".card", has_text="Up next").locator("li").first.inner_text()
    if "L013" not in first or "Due today" not in first:
        failures.append("the course does not begin with L013 today: " + first)
    if not page.evaluate("['L006', 'HW-003', 'LAB-02', 'PROJ-1', 'S1-W3', 'PCEP-B'].every(PU.schedule.isOpen)"):
        failures.append("a skipped item is locked")
    page.goto(URL + "#doc/lessons/week_02/README.md")
    rows = page.locator("#guideDates li").all_inner_texts()
    if len(rows) < 6 or not all("Skipped" in row for row in rows):
        failures.append("the guide of a skipped pack lists %r" % rows)
    grade = page.evaluate("""() => {
        const count = () => Object.values(PU.grades.course().cats).reduce((n, c) => n + c.total, 0);
        const counted = PU.items.filter(it => PU.grades.CATEGORY[it.kind] && PU.schedule.inCourse(it)).length, before = count();
        PU.store.get().subs['HW-003'] = {attempts: [{n: 1, at: '2027-01-04T18:00:00.000Z', due: '', parts: [{max: 1, score: 1}]}]};
        PU.store.save('test');
        return [before === counted && counted < 159, count() === counted + 1, PU.grades.course().pct];
    }""")
    if grade != [True, True, 100]:
        failures.append("skipped work and the grade: %r" % grade)
    page.goto(URL + "#grades")
    if "Skipped (14)" not in page.locator("summary").all_inner_texts():
        failures.append("Grades lists %r" % page.locator("summary").all_inner_texts())

    # Another choice later on, without the test.
    page.goto(URL + "#settings")
    page.locator("#setEdit").click()
    setup("later", "14")
    if page.evaluate("[PU.schedule.upNext()[0].id, PU.dueOf('L040'), PU.store.get().setup.placement]") != ["L040", "2027-01-04", False]:
        failures.append("choosing the PCAP level does not start the course with L040")
    page.close()
    return failures


def main():
    failures = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(offline=True)
        page.set_default_timeout(120000)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(URL)
        page.wait_for_function("window.PU && window.PU.python")

        # The bundled Python runs, with input(), files, errors and the drawing module.
        run = page.evaluate("""() => PU.python.run({files: {'a.py': 'import canvas\\ncanvas.circle(5, 5, 3)\\nn = input()\\nprint(int(n) * 2)'},
                                                    main: 'a.py', stdin: ['21']})""")
        if "42" not in "".join(p[1] for p in run["output"]) or not run["drawing"]:
            failures.append("python run: %r" % run)

        # Worked labs pass every automatic check.
        labs = page.evaluate("""async () => {
            const out = {};
            for (const it of PU.items.filter(i => i.kind === 'lab')) {
                const k = await PU.keys(it.id);
                const extra = {};
                for (const [n, t] of Object.entries(k.files)) if (n !== it.file) extra[n] = t;
                const text = await PU.python.checkLab({week: it.pack, labcheck: PU_COURSE.labcheck, checker: it.checker,
                                                       starter: it.files[it.file], student: k.files[it.file], extra});
                out[it.id] = (text.match(/Summary: .*/) || ['no summary'])[0];
            }
            return out;
        }""")
        for lab, summary in labs.items():
            if "· 0 to fix · 0 still to do" not in summary:
                failures.append("%s worked copy: %s" % (lab, summary))

        # Homework keys pass their hidden checks; blank starters do not.
        hw = page.evaluate("""async () => {
            const out = {};
            for (const it of PU.items.filter(i => i.kind === 'hw')) {
                const k = await PU.keys(it.id);
                if (!k.tests) continue;
                const pass = r => r.hidden.filter(x => x[1] === 'pass').length + '/' + r.hidden.length;
                const key = await PU.python.checkHomework({file: it.file, student: k.tests, starter: it.files[it.file], key: k.tests});
                const blank = await PU.python.checkHomework({file: it.file, student: it.files[it.file], starter: it.files[it.file], key: k.tests});
                out[it.id] = [pass(key), pass(blank), key.error];
            }
            return out;
        }""")
        for item, (key, blank, error) in hw.items():
            total = key.split("/")[1]
            if key != total + "/" + total or error:
                failures.append("%s key: %s %s" % (item, key, error))
            if item not in STARTER_ALREADY_WORKS and blank.split("/")[0] != "0":
                failures.append("%s blank starter passes %s" % (item, blank))

        # Quiz sample answers are accepted by the automatic checks.
        quiz = page.evaluate("""() => {
            const bad = [];
            for (const it of PU.items.filter(i => i.kind === 'quiz'))
                for (const sec of it.quiz.sections) for (const q of sec.questions) for (const p of q.parts) {
                    if (!p.check) continue;
                    const sample = p.check === 'set' ? p.accept.join(' ') : (p.sample || (p.accept || [])[0]);
                    if (!PU.work.checkPart(p, sample)) bad.push(it.id + ' ' + q.id + ' ' + p.label);
                }
            return bad;
        }""")
        failures += ["quiz sample rejected: " + b for b in quiz]

        # The plan dates every item, keeps dependencies in order and avoids days off.
        failures += page.evaluate("""() => {
            const bad = [];
            const base = PU.schedule.defaultSetup('2027-01-04');
            const cases = [{}, {perDay: 3}, {labDays: []}, {studyDays: [0, 6], labDays: []}, {holidays: 'none'}, {startPack: 22}, {startPack: 5, exams: false},
                           {breaks: [{name: 'Trip', from: '2027-03-01', to: '2027-03-21'}]}, {replans: [{slot: 10, date: '2027-03-01'}]},
                           {exams: false}, {examBreak: 'always'}, {perDay: 3, labsPerDay: 1, examBreak: 'always'}];
            for (const c of cases) {
                const setup = Object.assign({}, base, c), r = PU.schedule.build(setup);
                if (r.rest.length !== (c.examBreak ? 4 : 0)) bad.push(JSON.stringify(c) + ' plans ' + r.rest.length + ' weeks off');
                for (const it of PU.items) {
                    const e = r.items[it.id];
                    if (!e === PU.schedule.inCourse(it, setup)) { bad.push(JSON.stringify(c) + ' wrong for ' + it.id); continue; }
                    if (!e) continue;
                    if (r.rest.some(w => w.from <= e.due && e.due <= w.to)) bad.push(JSON.stringify(c) + ' in a week off ' + it.id);
                    const dep = it.after && r.items[it.after];
                    if (dep && e.due < dep.due) bad.push(JSON.stringify(c) + ' order ' + it.id);
                    if (PU.dates.offDay(setup, e.due)) bad.push(JSON.stringify(c) + ' on a day off ' + it.id);
                }
            }
            return bad.slice(0, 20);
        }""")
        # Simulated students go through the whole course.
        failures += page.evaluate((ROOT / "checks/schedule_students.js").read_text(encoding="utf-8"))

        # Every guide the dashboard links to (course guide, pack guides, practice guides,
        # project briefs) opens with its text, not "not in this copy of the course".
        docs = page.evaluate("""() => {
            const C = window.PU_COURSE;
            const paths = ['SYLLABUS.md', 'POLICIES.md', 'START_HERE.md'];
            C.packs.forEach((_, i) => paths.push('lessons/week_' + String(i + 1).padStart(2, '0') + '/README.md'));
            C.guides.forEach(g => paths.push(g.doc));
            PU.items.forEach(it => { if (it.doc) paths.push(it.doc); });
            const have = typeof DOCS !== 'undefined' ? DOCS.docs : {};
            return paths.filter(p => !have[p]);
        }""")
        failures += ["guide missing from docs.js: " + d for d in docs]
        text = page.evaluate("""() => { const v = document.createElement('div');
            PU.views.doc(v, 'SYLLABUS.md'); return v.innerText || v.textContent; }""")
        if "not in this copy" in text or len(text) < 200:
            failures.append("the syllabus does not open in the dashboard: " + text[:150])
        # Every link in a lesson, practice page or guide opens a dashboard screen.
        links = [[path.relative_to(ROOT).as_posix(), unescape(href)] for path in frame_pages()
                 for href in re.findall(r'<a [^>]*href="([^"]+)"', re.sub(r"(?s)<script.*?</script>", "", path.read_text(encoding="utf-8")))]
        dead = page.evaluate("""links => {
            const bad = new Set(), seen = new Set(), queue = ['SYLLABUS.md', 'POLICIES.md', 'START_HERE.md'];
            const follow = (from, href) => {
                if (/^(https?:|#|mailto:)/.test(href)) return;
                const u = new URL(href, 'http://course/' + from);
                const to = PU.screenFor(decodeURIComponent(u.pathname.slice(1)) + u.search + u.hash);
                if (!to) bad.add(from + ' -> ' + href);
                else if (to.startsWith('doc/')) queue.push(decodeURI(to.slice(4)));
            };
            links.forEach(([from, href]) => follow(from, href));
            while (queue.length) {
                const doc = queue.pop();
                if (seen.has(doc)) continue;
                seen.add(doc);
                for (const m of DOCS.docs[doc].matchAll(/\\]\\(([^)\\s]+)\\)/g)) follow(doc, m[1]);
            }
            return [...bad];
        }""", links)
        failures += ["link opens nothing: " + d for d in dead]
        failures += ["no dashboard bridge in " + path.name for path in frame_pages()
                     if "window.PU_FRAME=" not in path.read_text(encoding="utf-8")]

        # Every homework, lab and project can be submitted, even untouched.
        stuck = page.evaluate("""async () => {
            const s = PU.store.get();
            s.setup = Object.assign(PU.schedule.defaultSetup('2027-01-04'), {gradeMode: 'self'});
            const bad = [];
            for (const it of PU.items.filter(i => i.files)) {
                s.drafts[it.id] = {files: Object.assign({}, it.files)};
                try {
                    const a = await PU.work.submitWork(it, Object.assign({}, it.files), () => {});
                    if (!a.parts.length || a.parts.some(p => /could not run/.test(p.label))) bad.push(it.id + ': ' + (a.parts[0] || {}).label);
                } catch (e) { bad.push(it.id + ': ' + e.message.slice(-200)); }
            }
            const first = PU.item('HW-001');
            await PU.work.submitWork(first, (await PU.keys('HW-001')).files, () => {});
            if (PU.grades.item('HW-001').score !== 100) bad.push('HW-001: the worked copy does not score 100');
            return bad;
        }""")
        failures += ["cannot submit " + x for x in stuck]
        failures += ["page error: " + e for e in errors]
        page.close()
        failures += lesson_end(browser)
        failures += created_files(browser) + one_at_a_time(browser) + guides(browser)
        failures += starters(browser) + hints(browser) + solutions(browser)
        failures += exam_steps(browser) + starting_point(browser)
        browser.close()
    for f in failures:
        print("FAIL", f)
    print("dashboard checks:", "OK" if not failures else "%d failures" % len(failures))
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
