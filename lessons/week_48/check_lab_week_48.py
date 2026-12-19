"""Check your Week 48 lab. From the course folder run:

    python3 lessons/week_48/check_lab_week_48.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(48, "Meridian trial briefing")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqVVGFvmzAQ/SsnPoHkRoSFNYu0T1P/wDTtS0CTA0di1djMNqRd1f++sxNW0iZdakEi++69"
    "d/ds8xRZ3ZsKoxVEou20cdAr4RxaV6hCVZJbC9+4RRuP67Mf9OOXklWhgEaNDfjAL6cdlza2"
    "KJsx5scAX2G9TNk8S9kX+pun5UvQJ89IBI27+91zGQeSeGBxyih/kSRs/nmZJtcgsjxln+jx"
    "mPz2XczAXlX0f4F1WrI4ZxmbE//tJH8v3G4K+s6F9+snlz3eGaPN1Aw/jnwvdN7qEyf32txL"
    "zes3Xhq9t97OOFuQOaHdPGHjbJHTbGLuBhttkPI9bFbp7jF+r09eD1R5XEQdrRYR8ygiL6Kd"
    "ljXN1+TvTZaXyVUkDRdySmKd7q4l8SB2qP4jBf+zZeFtKYOswUHg3gfT8ozTFK1RVfjG6cti"
    "rbBWqG3Qm6eMzg/LjmKjUcsrPRrrPkV/zOAjeLQ3gCMGkW/P0r1eP0WKt+GGh4s8m9xVnyf5"
    "BqWPhqUVbDQdZ905oZVlwOEPGn0zaNm3CHvEe+Cqphew7dwjdGiErj1PT9xe7sATlc8MziqP"
    "Z/tE+9DUClrxgDW03GyFV+8MVhj2J6jiA68cNMIxEKrrnaWPVbXjaounFRzYLpcwbvqFEsL2"
    "wph0UA7N2goVp37tebXy+S9O/qU2"
)

lab.check_functions(CHECKS, [
    ("Part 1 · The cost total", ["total"]),
    ("Part 2 · The advice", ["advise"]),
])

lab.part("Part 3 · Your tests")
lab.check_tests("TrialTests", "test_trial", at_least=3)

lab.part("Part 4 · Results and briefing")
lab.tests_run()
lab.matches("BASE_TOTAL", 1680, "record total(VOLUMES, BASE)", "Run total(VOLUMES, BASE).")
lab.matches("TRIAL_TOTAL", 1570, "record total(VOLUMES, TRIAL)", "Run total(VOLUMES, TRIAL).")
lab.matches(
    "ADVICE_RESULT",
    ("hold", [50, -25]),
    "record advise(\"pass\", SCENARIOS)",
    "Run advise(\"pass\", SCENARIOS).",
)
lab.words("DIRECTOR_BRIEF", "brief the director", low=25, high=100)

lab.finish()
