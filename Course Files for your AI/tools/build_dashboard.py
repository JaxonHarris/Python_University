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

import drills
from course_calendar import ROOT, read_schedule
from packs import PACKS
from stage_work import EXAMS, GUIDES, PLACEMENT, STAGE_WORK

APP = ROOT / "app"
LESSONS = ROOT / "lessons"
KEYS = ROOT / "instructor" / "keys"

# The warm-up before Lesson 1. It has no calendar row either.
WARM_UP = dict(id="L000", kind="class", n=0, title="Your first Python program", pack=1,
               page="lessons/lesson_000/index.html", guide="lessons/week_01/README.md",
               notes="A warm-up: how to run Python in this course.", minutes=30)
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


def sections(md, heading="##"):
    """The sections of a key file. What comes before the first heading is a note to teachers."""
    return re.split(r"(?m)^(?=%s )" % heading, md)[1:]


def for_student(md):
    """A key as the student sees it after submitting: without the notes on teaching and retesting."""
    return "".join(part for part in sections(md, "##+")
                   if not re.match(r"## .*(recovery|remediation)", part, re.I)).strip() + "\n"


def split_key(md):
    """The homework, lab and quiz sections of a week's key file."""
    out = {"hw": [], "lab": [], "quiz": []}
    for part in sections(md):
        title = part.splitlines()[0].lower()
        kind = "hw" if "hw-" in title else "lab" if "lab" in title else "quiz" if "quiz" in title else None
        if kind:
            out[kind].append(part)
    return out


def week_key(pack, kind, uid=""):
    """The key of one homework, lab or quiz and nothing else, so it gives away no other work."""
    path = KEYS / ("week_%02d_keys.md" % pack)
    if not path.is_file():
        return ""
    parts = split_key(text(path))[kind]
    # Pack 1 has two homework sections. Show only the submitted one.
    own = [part for part in parts if uid and uid in part.splitlines()[0]]
    body = "".join(own or parts)
    # The worked answers of the first practicals are together in one file.
    if pack <= 3 and (KEYS / "opening_practicals.md").is_file():
        title = "## Week %d %s ·" % (pack, {"hw": "homework", "lab": "lab"}.get(kind))
        body += "".join("\n" + part for part in sections(text(KEYS / "opening_practicals.md")) if part.startswith(title))
    return body.strip() + "\n"


def hw_tests(pack):
    """Reference code with unit tests from the homework key, used as hidden checks."""
    path = KEYS / ("week_%02d_keys.md" % pack)
    if not path.is_file():
        return ""
    for block in re.findall(r"```python\n(.*?)```", "".join(split_key(text(path))["hw"]), re.S):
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


def read_hints():
    """lessons/src/hints.md as {item id: {exercise: [three hints]}}. The format is at the top of that file."""
    out = {}
    for item in re.split(r"(?m)^# ", text(LESSONS / "src" / "hints.md"))[1:]:
        uid, _, body = item.partition("\n")
        out[uid.strip()] = exercises = {}
        for exercise in re.split(r"(?m)^## ", body)[1:]:
            label, _, lines = exercise.partition("\n")
            exercises[label.strip()] = [re.sub(r"(?m)^  ", "", hint).strip() for hint in re.split(r"(?m)^- ", lines)[1:]]
    return out


def read_solutions():
    """instructor/solutions/week_NN.md as {item id: [solution]}. The format is in the README.md there."""
    out = {}
    for path in sorted((ROOT / "instructor" / "solutions").glob("week_*.md")):
        for item in re.split(r"(?m)^# (?=(?:HW|LAB)-\d)", text(path))[1:]:
            head, _, body = item.partition("\n")
            uid, _, parts = head.partition(" · ")
            out[uid.strip()] = solutions = []
            for solution in re.split(r"(?m)^## ", body)[1:]:
                title, labels, note, code = re.fullmatch(
                    r"(.*?)\n(?:Labels: (.*?)\n)?(.*?)```python\n(.*?)```\s*", solution, re.S).groups()
                entry = dict(title=title.strip(), note=note.strip(), code=code)
                if parts:
                    entry["parts"] = [int(n) for n in re.findall(r"\d+", parts)]
                for label in (labels or "").split(", ") if labels else []:
                    name, _, lesson = label.partition(" ")
                    entry[name] = lesson or True
                solutions.append(entry)
    return out


def workshop_notes(stage, number):
    """The answer notes of one workshop, without its title."""
    if stage <= 2:
        name = {1: "garden.md", 2: "stage_02_workshops.md"}[stage]
        notes = next(part for part in sections(text(KEYS / name)) if part.startswith("## W%d ·" % number))
    else:
        notes = text(KEYS / ("s%d_w%d.md" % (stage, number)))
    return notes.split("\n", 1)[1].strip() + "\n"


def stage_item(work, pack):
    """The dashboard item for one row of STAGE_WORK, and its answer key."""
    folder = LESSONS / ("stage_%02d" % work["stage"])
    item = {name: work[name] for name in ("id", "kind", "stage", "after", "periods", "title", "minutes", "cert",
                                          "form", "number", "extra", "needed") if work.get(name)}
    item["pack"] = pack
    kind = work["kind"]
    if kind in ("midterm", "final", "certpractice"):
        paper = json.loads(text(LESSONS / "src" / (work.get("source", work["id"]) + ".json")))
        official = work.get("minutes", paper["minutes"])
        item.update(title=paper["title"], exam=dict(questions=paper["questions"]), minutes=official, officialMinutes=official,
                    folder="final" if kind == "final" else work["id"].lower().replace("-", "_"))
        if kind == "certpractice":
            # The same time as the real exam, so it is good practice for it.
            item.update(title=work.get("title") or "%s practice exam · Form %s" % (work["cert"], work["form"]),
                        page=rel(folder / (item["folder"] + ".html" if work.get("form") else "internal.html")))
        else:
            item["exam"]["scope"] = paper["scope"]
            item["minutes"] = time_limit(official, paper["questions"])
        return item, dict(md=for_student(text(KEYS / (work.get("source", work["id"]) + ".md"))), files={})
    if kind == "workshop":
        item["doc"] = rel(folder / work["doc"])
        item["title"] = re.sub(r"^# W(?:orkshop )?(?=\d+ · )", "Workshop ", text(folder / work["doc"]).splitlines()[0])
        return item, dict(md=workshop_notes(work["stage"], work["number"]), files={})
    if kind in ("project", "capstone"):
        item.update(doc=rel(folder / "project.md"), files={name: text(folder / name) for name in work["files"]},
                    folder="capstone" if kind == "capstone" else "project_stage_%d" % work["stage"],
                    minutes=60 * work["periods"], limits=work.get("limits", ""))
        md = "".join(for_student(text(KEYS / name)) + "\n" for name in work["key"] if name.endswith(".md"))
        return item, dict(md=md, files={name: text(KEYS / name) for name in work["key"] if not name.endswith(".md")})
    return item, None


def placement(stage, form, key):
    """One level of the placement test: questions spread evenly over a practice exam, and their part of its key."""
    paper, count = form["exam"]["questions"], PLACEMENT["questions"]
    questions = [paper[(2 * n + 1) * len(paper) // (2 * count)] for n in range(count)]
    parts = re.split(r"(?m)^(?=### )", key["md"])
    md = "".join(part for part in parts if any(part.startswith("### %s " % q["id"]) for q in questions))
    return dict(id="PLACE-%d" % stage, kind="placement", stage=stage, pack=EXAMS[stage]["packs"][0], extra=True, exam=dict(questions=questions),
                title="Placement test · Level %d (%s)" % (stage, EXAMS[stage]["code"]), minutes=PLACEMENT["minutes"], passing=PLACEMENT["passing"],
                folder="placement_%d" % stage), dict(md=md, files={})


def exam_sections(guide):
    """The table in a practice exam guide: which questions belong to which section, and what to review."""
    rows = re.findall(r"(?m)^\| (\d+)–(\d+) \| ([^|]+) \|(?: ([\d.]+%) \|)? (.+) \|$", text(guide))
    return [dict(first=int(first), last=int(last), name=name.strip(), weight=weight,
                 review=[dict(text=label, path=rel((guide.parent / path).resolve())) for label, path in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", links)])
            for first, last, name, weight, links in rows]


def practice_bank(stage):
    """The exercises of a stage's practice bank, one row for each part, and their answers."""
    names = drills.STAGE_SECTIONS[stage]
    answers = {uid: answer.strip() for uid, answer in
               re.findall(r"(?ms)^\*\*(D\d-\d+[ab])\*\* (.*?)(?=^\*\*D\d|^## |\Z)", text(KEYS / ("drills_%02d.md" % stage)))}
    exercises = [dict(id=row["id"] + part, title=row["title"], section=int(row["objective"][0]) - 1, text=row[part],
                      item=row["ref"] if row["ref"].startswith("L") else "S%d-%s" % (stage, row["ref"]))
                 for row in drills.read(stage) for part in "ab"]
    if {e["id"] for e in exercises} != set(answers):
        raise ValueError("drills_%02d: exercises and answers do not match" % stage)
    return dict(sections=names, exercises=exercises), dict(answers=answers)


def build():
    rows = read_schedule()
    items = [dict(WARM_UP)]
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

    pack_of = {item["id"]: item["pack"] for item in items}
    for work in STAGE_WORK:
        pack_of[work["id"]] = pack_of[work["after"]]
        item, key = stage_item(work, pack_of[work["id"]])
        items.append(item)
        if key:
            keys[work["id"]] = key

    for uid, solutions in read_solutions().items():
        keys[uid]["solutions"] = solutions

    exams, guides, banks = {}, [], {}
    for stage, exam in EXAMS.items():
        form = exam["code"] + "-C"
        item, keys["PLACE-%d" % stage] = placement(stage, next(it for it in items if it["id"] == form), keys[form])
        items.append(item)
        exams[exam["code"]] = dict(exam, stage=stage, sections=exam_sections(LESSONS / ("stage_%02d" % stage) / "exam.md"))
        for name, title in GUIDES[stage]:
            doc = "lessons/stage_%02d/%s" % (stage, name)
            guides.append(dict(stage=stage, title=title, doc=doc))
            notes = KEYS / ("s%d_%s" % (stage, name))
            if notes.is_file():
                guides[-1]["notes"] = notes.stem
                keys[notes.stem] = dict(md=for_student(text(notes)), files={})
    for stage in drills.STAGE_SECTIONS:
        banks[stage], keys["BANK-%d" % stage] = practice_bank(stage)
    decks = {}
    for path in sorted(LESSONS.glob("week_*/flashcards_week_*.tsv")):
        cards = [line.split("\t", 1) for line in text(path).splitlines()[1:] if "\t" in line]
        decks[int(path.parent.name[-2:])] = cards

    fun = []
    manifest = LESSONS / "src" / "fun_projects.json"
    if manifest.is_file():
        for entry in json.loads(text(manifest)):
            path = ROOT / entry["file"]
            fun.append(dict(entry, kind="fun", file=path.name, files={path.name: text(path)}))
    data = dict(
        built=1, fun=fun,
        hints=read_hints(), glossary=json.loads(text(LESSONS / "src" / "glossary.json")),
        packs=[name for _, name in PACKS],
        weights=WEIGHTS, bands=BANDS,
        items=items, exams=exams, guides=guides, banks=banks, decks=decks,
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
