"""Build the data files that "Python University Dashboard.html" reads.

The dashboard is opened straight from disk (file://), where Chrome will not let
a page read other files with fetch(). So everything it needs is written here as
plain JavaScript files that the dashboard loads with <script> tags:

    app/course-data.js   course items in order, starters, checkers, quizzes, exams
    app/keys-data.js     answer keys and worked copies (shown only after submitting)

Run after any lesson, lab, homework, quiz, exam, project or key change:

    python3 -B tools/build_dashboard.py
"""
import base64
import json
import re
import zlib
from pathlib import Path

from course_calendar import ROOT, read_schedule
from packs import PACKS

APP = ROOT / "app"
LESSONS = ROOT / "lessons"
KEYS = ROOT / "instructor" / "keys"

# Stage work that is not in the calendar. "after" names the pack whose lab and
# quiz must come first; "periods" is how many study-day class slots it takes.
STAGE_WORK = [
    dict(id="S1-M1", kind="midterm", after=2, periods=1, minutes=45, stage=1),
    dict(id="PROJ-1", kind="project", after=4, periods=2, stage=1, folder="stage_01",
         files=["workload.py"], key=["stage_01_keys.md"],
         title="Stage 1 project · The chair's workload report"),
    dict(id="S2-M1", kind="midterm", after=10, periods=1, minutes=45, stage=2),
    dict(id="PROJ-2", kind="project", after=13, periods=4, stage=2, folder="stage_02",
         files=["meridian_lib.py", "test_meridian_lib.py", "inventory.csv"],
         key=["stage_02_project.md", "stage_02_inventory.py"],
         title="Stage 2 project · Meridian Library inventory"),
    dict(id="S3-M1", kind="midterm", after=17, periods=1, minutes=45, stage=3),
    dict(id="PROJ-3", kind="project", after=21, periods=5, stage=3, folder="stage_03",
         files=["circulation.py", "test_circulation.py"],
         key=["stage_03_project.md", "stage_03_circulation.py", "stage_03_cases.py"],
         title="Stage 3 project · Secure internal circulation service"),
    dict(id="S4-M1", kind="midterm", after=26, periods=1, minutes=45, stage=4),
    dict(id="PROJ-4", kind="project", after=30, periods=6, stage=4, folder="stage_04",
         files=["pipeline.py", "test_pipeline.py"],
         key=["stage_04_project.md", "stage_04_pipeline.py", "stage_04_cases.py"],
         title="Stage 4 project · Meridian archive pipeline",
         limits="This project starts several Python processes. The dashboard's built-in Python "
                "cannot start processes, so write and submit it here and your AI runs the full tests "
                "when it grades."),
    dict(id="S5-M1", kind="midterm", after=40, periods=1, minutes=45, stage=5),
    dict(id="CAPSTONE", kind="capstone", after=49, periods=8, stage=5, folder="stage_05",
         files=["governance.py", "test_governance.py"],
         key=["stage_05_project.md", "stage_05_governance.py", "stage_05_cases.py"],
         title="Stage 5 capstone · Meridian AI governance review"),
    dict(id="FINAL", kind="final", source="S5-F1", after=49, periods=3, minutes=90, stage=5),
]

# Lesson 1's homework. It was done before the calendar began, so it has no calendar row.
FIRST_HOMEWORK = dict(id="HW-001", kind="hw", title="Hello in five years", pack=1, after="L001",
                      file="hw_001.py", folder="hw_001", points=6, minutes=30)
# Homework that is one small program: what the student types and the line it must print.
PROGRAM_CHECKS = {
    "HW-001": [[["Ada", "36"], "Hello, Ada. In 5 years you will be 41."],
               [["Kofi", "0"], "Hello, Kofi. In 5 years you will be 5."],
               [["Mary Ann", "95"], "Hello, Mary Ann. In 5 years you will be 100."]],
}

# Grade weights and bands from POLICIES.md.
WEIGHTS = {"hw": 15, "quiz": 10, "lab": 20, "midterm": 15, "project": 15, "final": 15, "capstone": 10}
BANDS = [["A", 93], ["A-", 90], ["B+", 87], ["B", 83], ["B-", 80], ["C", 70], ["D", 60], ["F", 0]]


def text(path):
    return path.read_text(encoding="utf-8")


def rel(path):
    return path.relative_to(ROOT).as_posix()


def pack_of_lesson(n):
    return 1 if n <= 1 else (n - 1) // 3 + 1


def stage_of_pack(p):
    for stage, last in ((1, 4), (2, 13), (3, 21), (4, 30), (5, 49)):
        if p <= last:
            return stage
    return 5


def points(kind, pack):
    """Points as POLICIES.md lists them, for display only (grades use percentages)."""
    table = {"hw": {1: 6, 2: 6, 3: 30, 4: 40}, "lab": {1: 10, 2: 10, 3: 40, 4: 60},
             "quiz": {1: 10, 2: 10, 3: 100, 4: 100}}
    return table[kind].get(pack, {"hw": 20, "lab": 40, "quiz": 20}[kind])


def split_key(md):
    """Split a week's key file into hw / lab / quiz / other sections."""
    out = {"hw": [], "lab": [], "quiz": [], "other": []}
    parts = re.split(r"(?m)^(?=## )", md)
    head = parts[0]
    for part in parts[1:]:
        title = part.splitlines()[0].lower()
        if "hw-" in title or "homework" in title:
            out["hw"].append(part)
        elif "lab" in title:
            out["lab"].append(part)
        elif "quiz" in title:
            out["quiz"].append(part)
        else:
            out["other"].append(part)
    return head, out


def week_key(pack, kind, uid=""):
    path = KEYS / ("week_%02d_keys.md" % pack)
    if not path.is_file():
        return ""
    head, parts = split_key(text(path))
    # Pack 1 has two homework sections. Show only the submitted one.
    own = [part for part in parts[kind] if uid and uid in part.splitlines()[0]]
    body = "".join(own or parts[kind])
    if kind == "lab" and pack <= 3 and (KEYS / "opening_practicals.md").is_file():
        body += "\n\n" + text(KEYS / "opening_practicals.md")
    return (head + body + "".join(parts["other"])).strip() + "\n"


def hw_tests(pack):
    """Reference code with unit tests from the homework key, used as hidden checks."""
    path = KEYS / ("week_%02d_keys.md" % pack)
    if not path.is_file():
        return ""
    for block in re.findall(r"```python\n(.*?)```", "".join(split_key(text(path))[1]["hw"]), re.S):
        if "TestCase" in block:
            return block
    return ""


def homework_key(uid, pack, name):
    key = dict(md=week_key(pack, "hw", uid), files={}, tests=hw_tests(pack))
    if uid in PROGRAM_CHECKS:
        key["runs"] = PROGRAM_CHECKS[uid]
    solution = ROOT / "instructor" / name[:-3] / name
    if solution.is_file():
        key["files"][name] = text(solution)
    return key


def words(s):
    return len(re.findall(r"\S+", s or ""))


def code_lines(c):
    return len(c.splitlines()) if isinstance(c, str) else 0


def time_needed(questions):
    """Minutes a new learner needs: reading at 180 words a minute, about 7 seconds
    per line of code, 0.8 min per short answer, 2 per explanation, 3 per code
    answer, 4 per written exam problem and 0.6 per multiple-choice item."""
    t = 0.0
    for q in questions:
        t += words(q.get("prompt")) / 180 + code_lines(q.get("code")) * 0.12
        if "options" in q:
            t += 0.6 + words(" ".join(q["options"])) / 180
        elif "parts" in q:
            for p in q["parts"]:
                t += 3.0 if p.get("code") is True else 2.0 if p.get("explain") else 0.8
        else:
            t += 4.0
    return t


def time_limit(official, questions):
    """The course's time limit, raised when the timing audit says a beginner needs
    more: estimated time plus a quarter, rounded up to 5 minutes."""
    need = time_needed(questions) * 1.25
    return max(official, int(-(-need // 5) * 5))


def lesson_title(item):
    return item.split("—", 1)[-1].strip()


def build():
    rows = read_schedule()
    items = []
    keys = {}
    lesson_index = {}
    labs_after = {}
    for row in rows:
        kind = row["type"]
        uid = row["id"].split("-", 1)[1]
        if uid == "L002":
            path = LESSONS / "week_01" / FIRST_HOMEWORK["file"]
            items.append(dict(FIRST_HOMEWORK, files={path.name: text(path)}))
            keys["HW-001"] = homework_key("HW-001", 1, path.name)
        if kind == "class":
            n = int(uid[1:])
            page = LESSONS / ("lesson_001/index.html" if n == 1 else
                              "week_%02d/class_%03d.html" % ((n - 1) // 3 + 1, n))
            pack = pack_of_lesson(n)
            readme = LESSONS / ("week_%02d/README.md" % pack) if pack else None
            items.append(dict(id=uid, kind="class", n=n, title=lesson_title(row["item"]), pack=pack,
                              page=rel(page), guide=rel(readme) if readme and readme.is_file() else "",
                              notes=row["notes"].split("). ", 1)[-1] if n > 1 else "",
                              minutes=30))
            lesson_index[uid] = len(items) - 1
        elif kind == "homework":
            name = "hw_" + uid.split("-")[-1] + ".py"
            path = next(LESSONS.glob("week_*/" + name))
            pack = int(path.parent.name[-2:])
            after = re.search(r"after (L\d+)", row["notes"])[1]
            starter = text(path)
            items.append(dict(id=uid, kind="hw", title=lesson_title(row["item"]), pack=pack, after=after,
                              file=name, folder=name[:-3], files={name: starter}, points=points("hw", pack),
                              minutes=30))
            keys[uid] = homework_key(uid, pack, name)
        elif kind == "lab":
            pack = int(uid.split("-")[1])
            folder = LESSONS / ("week_%02d" % pack)
            name = "lab_week_%02d.py" % pack
            after = re.search(r"after (L\d+)", row["notes"])[1]
            labs_after[pack] = after
            items.append(dict(id="LAB-%02d" % pack, kind="lab", title=lesson_title(row["item"]), pack=pack,
                              after=after, file=name, folder=name[:-3], files={name: text(folder / name)},
                              checker=text(folder / ("check_" + name)), points=points("lab", pack),
                              minutes=90))
            worked = ROOT / "instructor" / "labs" / name[:-3]
            keys["LAB-%02d" % pack] = dict(md=week_key(pack, "lab"), files={
                p.name: text(p) for p in sorted(worked.glob("*")) if p.is_file()})
        elif kind == "quiz":
            pack = int(uid.split("-")[1])
            quiz = json.loads(text(LESSONS / "src" / ("quiz_%02d.json" % pack)))
            questions = [q for sec in quiz["sections"] for q in sec["questions"]]
            items.append(dict(id="QUIZ-%02d" % pack, kind="quiz", title="Pack %d quiz · %s" % (pack, quiz["title"]),
                              pack=pack, after="LAB-%02d" % pack, quiz=quiz, minutes=time_limit(30, questions),
                              officialMinutes=30, folder="quiz_week_%02d" % pack,
                              points=points("quiz", pack)))
            keys["QUIZ-%02d" % pack] = dict(md=week_key(pack, "quiz"), files={})

    for work in STAGE_WORK:
        item = dict(id=work["id"], kind=work["kind"], stage=work["stage"], pack=work["after"],
                    after="QUIZ-%02d" % work["after"], periods=work["periods"])
        if work["kind"] in ("midterm", "final"):
            exam = json.loads(text(LESSONS / "src" / (work.get("source", work["id"]) + ".json")))
            item.update(title=exam["title"], exam=exam, minutes=time_limit(work["minutes"], exam["questions"]),
                        officialMinutes=work["minutes"],
                        folder=work["id"].lower().replace("-", "_") if work["kind"] == "midterm" else "final")
            keyfile = KEYS / (work.get("source", work["id"]) + ".md")
            keys[work["id"]] = dict(md=text(keyfile) if keyfile.is_file() else "", files={})
        else:
            folder = LESSONS / work["folder"]
            item.update(title=work["title"], doc=rel(folder / "project.md"),
                        files={name: text(folder / name) for name in work["files"]},
                        folder="capstone" if work["kind"] == "capstone" else "project_stage_%d" % work["stage"],
                        minutes=60 * work["periods"], limits=work.get("limits", ""))
            md, files = "", {}
            for name in work["key"]:
                path = KEYS / name
                if path.suffix == ".md":
                    md += text(path) + "\n\n"
                else:
                    files[name] = text(path)
            keys[work["id"]] = dict(md=md, files=files)
        if work["id"] == "FINAL":
            item["after"] = "CAPSTONE"
        items.append(item)

    practice = []
    for stage in range(1, 6):
        folder = LESSONS / ("stage_%02d" % stage)
        if (folder / "README.md").is_file():
            practice.append(dict(stage=stage, title="Stage %d workshops" % stage, doc=rel(folder / "README.md"),
                                 kind="doc"))
        if (folder / "drills.html").is_file():
            practice.append(dict(stage=stage, title="Stage %d practice bank" % stage, page=rel(folder / "drills.html"),
                                 kind="page"))
        for page in sorted(folder.glob("p*_[abc].html")):
            form = page.stem.split("_")
            practice.append(dict(stage=stage, title="%s practice form %s" % (form[0].upper(), form[1].upper()),
                                 page=rel(page), kind="page"))
        if (folder / "internal.html").is_file():
            practice.append(dict(stage=stage, title="Stage 4 internal professional exam (optional)",
                                 page=rel(folder / "internal.html"), kind="page"))
    decks = {}
    for path in sorted(LESSONS.glob("week_*/flashcards_week_*.tsv")):
        cards = [line.split("\t", 1) for line in text(path).splitlines()[1:] if "\t" in line]
        decks[int(path.parent.name[-2:])] = cards

    extras = {}
    for name in ("hints", "glossary"):
        path = LESSONS / "src" / (name + ".json")
        extras[name] = json.loads(text(path)) if path.is_file() else ({} if name == "hints" else [])
    fun = []
    manifest = LESSONS / "src" / "fun_projects.json"
    if manifest.is_file():
        for entry in json.loads(text(manifest)):
            path = ROOT / entry["file"]
            fun.append(dict(entry, kind="fun", file=path.name, files={path.name: text(path)}))
    data = dict(
        built=1, fun=fun,
        hints=extras["hints"], glossary=extras["glossary"],
        packs=[name for _, name in PACKS],
        weights=WEIGHTS, bands=BANDS,
        items=items, practice=practice, decks=decks,
        labcheck=text(LESSONS / "labcheck.py"),
    )
    blob = base64.b64encode(zlib.compress(json.dumps(keys, ensure_ascii=False).encode("utf-8"), 9)).decode()
    return ("/* Built by tools/build_dashboard.py. Do not edit by hand. */\nwindow.PU_COURSE = "
            + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n",
            "/* Built by tools/build_dashboard.py. Answer keys, packed so they are not read by accident.\n"
            "   The dashboard shows a key only after that work is submitted. */\nwindow.PU_KEYS_PACKED = \""
            + blob + "\";\n")


def write(path, data):
    if path.is_file() and path.read_text(encoding="utf-8") == data:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".new")
    tmp.write_text(data, encoding="utf-8")
    tmp.replace(path)


if __name__ == "__main__":
    course, keys = build()
    write(APP / "course-data.js", course)
    write(APP / "keys-data.js", keys)
    print("course-data.js %d KB, keys-data.js %d KB" % (len(course) // 1024, len(keys) // 1024))
