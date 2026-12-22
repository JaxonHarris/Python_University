"""Stage work that is not in the calendar, in the order the student does it.

Every stage has a midterm and a project. Stages 1 to 4 also get the student ready for a
Python Institute exam: workshops on what it asks, a review session, a timed practice exam
(Form A) and the step where the student books the real exam. STAGE_WORK lists it all once,
in order. build_dashboard.py turns each row into an item for the dashboard.

    after     what has to be finished first: a lesson, a quiz or other stage work
    periods   how many study-day class slots it takes
    needed    a workshop that stays when a student leaves the exams out, because the next
              midterm asks about it
    extra     has no date and is never due: more practice for students who want it
"""

WORKSHOPS = {
    1: "syntax expressions decisions iteration lists collections strings calls recovery modules".split(),
    2: "packages objects text loops matching functions streams review".split(),
    3: "objects errors snapshots exchange models text quality client storage review".split(),
    4: "environments releases diagnostics catalog plugins patterns streams defense workers service".split(),
}

# The four exams, checked at pythoninstitute.org on December 21, 2026. "wait" is how many
# days must pass before a second try, "packs" the packs of the stage that ends with the exam.
EXAMS = {
    1: dict(code="PCEP", name="Certified Entry-Level Python Programmer", exam="PCEP-30-03",
            questions=35, minutes=50, passing=70, wait=7, packs=[1, 4], url="https://pythoninstitute.org/pcep"),
    2: dict(code="PCAP", name="Certified Associate Python Programmer", exam="PCAP-31-04",
            questions=42, minutes=65, passing=72, wait=15, packs=[5, 13], url="https://pythoninstitute.org/pcap"),
    3: dict(code="PCPP1", name="Certified Professional Python Programmer, Software Development", exam="PCPP1-32-102",
            questions=45, minutes=65, passing=72, wait=15, packs=[14, 21], url="https://pythoninstitute.org/pcpp1",
            note="The exam page gives 70 minutes and some other pages say 65. Check the time before you book."),
    4: dict(code="PCPP2", name="Certified Professional Python Programmer, Systems Engineering", exam="PCPP2-32-202",
            questions=50, minutes=90, passing=72, wait=15, packs=[22, 30], url="https://pythoninstitute.org/pcpp2",
            note="PCPP2 is marked Active (Small Market Trial), so first check that you can book it. "
                 "If you cannot, take the course's own internal professional exam instead."),
}

# The guides of each stage: what the Practice page and the review session offer to read.
GUIDES = {
    1: [("garden.md", "The ten workshops"), ("exam.md", "How the PCEP practice exams work"),
        ("practice.md", "Short written check (30 minutes)")],
    2: [("README.md", "The eight workshops"), ("exam.md", "How the PCAP practice exams work"),
        ("verification.md", "Skill checks for every exam objective")],
    3: [("README.md", "The ten workshops"), ("exam.md", "How the PCPP1 practice exams work"),
        ("verification.md", "Skill checks for every exam objective")],
    4: [("README.md", "The ten workshops"), ("exam.md", "How the PCPP2 practice exams work"),
        ("verification.md", "Skill checks for every exam objective")],
}

# The placement test: one short paper for each exam's topics, taken from its Form C. A student
# with `passing` right answers can start with the packs after that exam.
PLACEMENT = dict(questions=15, passing=12, minutes=30)


def workshop(stage, number, after, minutes=30, needed=False):
    """One workshop. The long ones take two study periods."""
    return dict(id="S%d-W%d" % (stage, number), kind="workshop", stage=stage, number=number, after=after,
                periods=2 if minutes > 60 else 1, minutes=minutes, needed=needed,
                doc="%s.md" % WORKSHOPS[stage][number - 1])


def exam_steps(stage, after):
    """Review session, practice exam, real exam. Forms B and C are there for more practice."""
    code = EXAMS[stage]["code"]
    step = dict(stage=stage, cert=code, periods=1)
    return [
        dict(step, id=code + "-REVIEW", kind="certprep", after=after, minutes=60, title=code + " review session"),
        dict(step, id=code + "-A", kind="certpractice", after=code + "-REVIEW", form="A"),
        dict(step, id=code + "-EXAM", kind="certexam", after=code + "-A", minutes=30, title="Take the %s exam" % code),
        dict(step, id=code + "-B", kind="certpractice", after=code + "-A", form="B", extra=True),
        dict(step, id=code + "-C", kind="certpractice", after=code + "-A", form="C", extra=True),
    ]


STAGE_WORK = [
    # Stage 1
    dict(id="S1-M1", kind="midterm", after="QUIZ-02", periods=1, minutes=45, stage=1),
    dict(id="PROJ-1", kind="project", after="QUIZ-04", periods=2, stage=1,
         files=["workload.py"], key=["stage_01_keys.md"],
         title="Stage 1 project · The chair's workload report"),
    *[workshop(1, n, "PROJ-1") for n in range(1, 11)],
    *exam_steps(1, "S1-W10"),
    # Stage 2
    dict(id="S2-M1", kind="midterm", after="QUIZ-10", periods=1, minutes=45, stage=2),
    *[workshop(2, n, "QUIZ-13") for n in range(1, 9)],
    dict(id="PROJ-2", kind="project", after="QUIZ-13", periods=4, stage=2,
         files=["meridian_lib.py", "test_meridian_lib.py", "inventory.csv"],
         key=["stage_02_project.md", "stage_02_inventory.py"],
         title="Stage 2 project · Meridian Library inventory"),
    *exam_steps(2, "PROJ-2"),
    # Stage 3
    workshop(3, 1, "L048", 110, needed=True),
    workshop(3, 2, "L048", 110, needed=True),
    dict(id="S3-M1", kind="midterm", after="QUIZ-17", periods=1, minutes=45, stage=3),
    workshop(3, 3, "L054", 90),
    workshop(3, 4, "L054", 90),
    workshop(3, 5, "L057", 110),
    workshop(3, 6, "L057", 110),
    workshop(3, 7, "L057", 110),
    workshop(3, 8, "L060", 110),
    workshop(3, 9, "L060", 110),
    workshop(3, 10, "QUIZ-21", 90),
    dict(id="PROJ-3", kind="project", after="QUIZ-21", periods=5, stage=3,
         files=["circulation.py", "test_circulation.py"],
         key=["stage_03_project.md", "stage_03_circulation.py", "stage_03_cases.py"],
         title="Stage 3 project · Secure internal circulation service"),
    *exam_steps(3, "PROJ-3"),
    # Stage 4
    workshop(4, 1, "L066", 90, needed=True),
    workshop(4, 2, "L069", 90, needed=True),
    workshop(4, 3, "L072", 110, needed=True),
    workshop(4, 4, "L075", 100, needed=True),
    workshop(4, 5, "L078", 110, needed=True),
    workshop(4, 6, "L078", 100, needed=True),
    dict(id="S4-M1", kind="midterm", after="QUIZ-26", periods=1, minutes=45, stage=4),
    workshop(4, 7, "L081", 100),
    workshop(4, 8, "L084", 100),
    workshop(4, 9, "L087", 120),
    workshop(4, 10, "L090", 110),
    dict(id="PROJ-4", kind="project", after="QUIZ-30", periods=6, stage=4,
         files=["pipeline.py", "test_pipeline.py"],
         key=["stage_04_project.md", "stage_04_pipeline.py", "stage_04_cases.py"],
         title="Stage 4 project · Meridian archive pipeline",
         limits="This project starts several Python processes. The dashboard's built-in Python "
                "cannot start processes, so write and submit it here and your AI runs the full tests "
                "when it grades."),
    *exam_steps(4, "PROJ-4"),
    dict(id="S4-F1", kind="certpractice", cert="PCPP2", after="PCPP2-A", periods=1, stage=4, extra=True,
         title="Internal professional exam"),
    # Stage 5
    dict(id="S5-M1", kind="midterm", after="QUIZ-40", periods=1, minutes=45, stage=5),
    dict(id="CAPSTONE", kind="capstone", after="QUIZ-49", periods=8, stage=5,
         files=["governance.py", "test_governance.py"],
         key=["stage_05_project.md", "stage_05_governance.py", "stage_05_cases.py"],
         title="Stage 5 capstone · Meridian AI governance review"),
    dict(id="FINAL", kind="final", source="S5-F1", after="CAPSTONE", periods=3, minutes=90, stage=5),
]
