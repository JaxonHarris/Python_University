"""Browser checks for "Python University Dashboard.html" (Playwright, offline).

    python3 checks/dashboard_app_browser.py

Checks that the dashboard opens from disk, that the bundled Python runs, that
every worked lab passes its checker inside the browser, that every homework key
passes its own hidden checks while the blank starter does not (except refactor
tasks whose starter already behaves correctly), that every quiz sample answer is
accepted, that every assignment can be submitted, that every link opens a
dashboard screen, that finishing a lesson saves without downloads, that a program
which writes a file leaves the code in place, and that the schedule dates every
item in order for several setups.
"""
from pathlib import Path
import re
import sys
from html import unescape

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
URL = (ROOT.parent / "Python University Dashboard.html").as_uri()
# Refactoring homework: the starter is working legacy code, so it passes the behavior checks.
STARTER_ALREADY_WORKS = {"HW-022", "HW-042"}


def frame_pages():
    """Course pages that open inside the dashboard. Quizzes and printouts have their own screens."""
    return [path for path in sorted((ROOT / "lessons").rglob("*.html"))
            if not re.search(r"quiz_week|printable", path.name) and "src" not in path.parts]


def student(browser):
    """A page for someone who has set up the course and done nothing yet."""
    page = browser.new_page(offline=True)
    page.add_init_script("""if (window.top === window && !localStorage.getItem('pythonUniversity.dashboard.v1'))
        localStorage.setItem('pythonUniversity.dashboard.v1', JSON.stringify({version: 1, welcomed: true, saved: '2027-01-04T00:00:00.000Z',
            setup: {start: '2027-01-04', studyDays: [1, 2, 3, 4, 5], perDay: 1, labDays: [6], labsPerDay: 2, holidays: 'us', customHolidays: [],
                    breaks: [], latePolicy: false, gradeMode: 'self', replans: [], lockedDue: {}, pausedFrom: null, classTime: ''}}))""")
    return page


def created_files(browser):
    """A program that writes a file: the file opens as a tab and the student's code stays."""
    failures = []
    page = student(browser)
    page.goto(URL + "#item/HW-001")
    code = 'with open("notes.txt", "w") as out:\n    out.write("kept")\nprint("done")\n'
    page.locator("#ed textarea").fill(code)
    page.locator("#run").click()
    page.locator("#out", has_text="done").wait_for(timeout=120000)
    files = page.evaluate("PU.store.get().drafts['HW-001'].files")
    if files != {"hw_001.py": code, "notes.txt": "kept"} or page.locator("#ed textarea").input_value() != code:
        failures.append("running a program that writes a file changes the student's files: %r" % files)
    page.close()
    return failures


def lesson_end(browser):
    """The exit ticket and "Finish lesson": progress updates and nothing is downloaded."""
    failures, downloads = [], []
    page = student(browser)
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

        # The schedule dates every item, keeps dependencies in order and finishes.
        sched = page.evaluate("""() => {
            const bad = [];
            const base = PU.schedule.defaultSetup('2027-01-04');
            const cases = [{}, {perDay: 3}, {labDays: []}, {studyDays: [0, 6], labDays: []}, {holidays: 'none'},
                           {breaks: [{name: 'Trip', from: '2027-03-01', to: '2027-03-21'}]}, {replans: [{slot: 10, date: '2027-03-01'}]}];
            for (const c of cases) {
                const r = PU.schedule.build(Object.assign({}, base, c));
                for (const it of PU.items) {
                    const e = r.items[it.id];
                    if (!e) { bad.push(JSON.stringify(c) + ' undated ' + it.id); continue; }
                    const dep = it.after && r.items[it.after];
                    if (dep && e.due < dep.due) bad.push(JSON.stringify(c) + ' order ' + it.id);
                    if (PU.dates.offDay(Object.assign({}, base, c), e.due)) bad.push(JSON.stringify(c) + ' on a day off ' + it.id);
                }
            }
            return bad.slice(0, 20);
        }""")
        failures += sched

        # Every guide the dashboard links to (course guide, pack guides, practice guides,
        # project briefs) opens with its text, not "not in this copy of the course".
        docs = page.evaluate("""() => {
            const C = window.PU_COURSE;
            const paths = ['SYLLABUS.md', 'POLICIES.md', 'START_HERE.md'];
            C.packs.forEach((_, i) => paths.push('lessons/week_' + String(i + 1).padStart(2, '0') + '/README.md'));
            C.practice.forEach(p => { if (p.doc) paths.push(p.doc); });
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
        failures += created_files(browser)
        browser.close()
    for f in failures:
        print("FAIL", f)
    print("dashboard checks:", "OK" if not failures else "%d failures" % len(failures))
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
