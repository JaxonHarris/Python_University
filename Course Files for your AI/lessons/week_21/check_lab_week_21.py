"""Check your Week 21 lab. From the course folder run:

    python3 lessons/week_21/check_lab_week_21.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab, same_text  # noqa: E402

lab = Lab(21, "Meridian release review")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqlVU2L2zAQ/SuDT/HiBvYayKWlhb30ULanOARFnsTqKpJXI21qQv57JfljXefDLStIQPa8"
    "eU9vNONTQtoZjskCEnGotLHglLAWyeYqV1wyIviBbwKPz/4Zzbq387D9wgjTRa7ArwJ3QGh/"
    "VjNCueuehhX2873WBSyhENzGHMtn4zAD47Nog+1OCo6Kml0a+LvEgXFTGV1pYvKCYKcNcC8F"
    "hILV6Zw1LD3te97HdD2A9dr8GdHYJ5r1DCFbmkGr4zbAICvqjeffmOhRB/zGJF05ATnOkeji"
    "AFv0KdDb02uec13Vs3Rk4m3eHnipeoD8+upa+1pjGuJ/pxkbi7+tYU253olHhz4IIqH2V6v2"
    "gnUoWp9xVJ2jsGXzktw2XLiZByz9Lx0FhlUxYwWTd13sVoGyi1/5dOvLiAkjWvDtUr8x6ZDu"
    "HXr1MDAyT6KVeTK+oAEQc0VIJMvgMQBqpDzJ4LtWuL5ix03vsibfMv5fMzKs2E5LOD0MRXrw"
    "ogGfr6P6exzgN83//zaayNBc64AZ3GhvTRIqQX60rU6JYoc45AazbP7XVAnxkm1RhqixoIUf"
    "VL+QWwJbYjwdQQeEo9FqL2tgvrkrz+cTOR8QeC8SJWs/nu6oaSfEhBgmpRdi0Espkb9QBpV0"
    "1HRj2IShHeqvnYWDs8wKrT4kq+3hCVnIeAltqDfs1QmDRSMRdkzIj1nTdNSEhHhjgKkCrHG2"
    "rEFp9emz1hKZoigi841UufCZ4yVTeyymRK3PfwBiT1If"
)

lab.check_functions(CHECKS, [
    ("Part 1 · The decision", ["ready_for_review"]),
])

lab.part("Part 2 · Your tests")
lab.check_tests("ReviewTests", "test_pending", at_least=4, fixtures=["proposal"])

lab.part("Part 3 · AI review and release decision")
lab.tests_run()
cases = lab.value("COUNTEREXAMPLES")
if cases is not None:
    if not isinstance(cases, list) or len(cases) != 2:
        lab.fix("COUNTEREXAMPLES should be a list of two dictionaries")
    elif any(case is Ellipsis for case in cases):
        lab.todo("COUNTEREXAMPLES: give two dictionaries that proposal wrongly accepts")
    else:
        flaws = []
        for number, case in enumerate(cases, 1):
            if not isinstance(case, dict):
                lab.fix("counterexample %d should be a dictionary of checks" % number)
            elif not all(case.values()):
                lab.fix("counterexample %d: proposal rejects it, so it is not a counterexample" % number,
                        "Find inputs where proposal says yes but the contract says no.")
            elif not {"unit", "restore", "license"} <= set(case):
                flaws.append("missing")
                lab.done("counterexample %d: proposal accepts it with a required check missing"
                         % number)
            elif any(value is not True for value in case.values()):
                flaws.append("value")
                lab.done("counterexample %d: proposal accepts a value that is not the Boolean True"
                         % number)
            else:
                lab.fix("counterexample %d is ready for review, so proposal is right about it" % number)
        if len(flaws) == 2:
            lab.check(flaws[0] != flaws[1], "the two counterexamples show different flaws",
                      "Use one with a missing required check and one with a truthy value "
                      "that is not True.")
lab.text("SUGGESTION_SOURCE", "record where the suggestion came from", low=1, high=2)
lab.text("FOLLOW_UP_PROMPT", "write an approved synthetic follow-up prompt", low=1, high=3)
lab.entries("FINDINGS", "record two findings", 2)
lab.text("REPAIR", "describe your repair", low=1, high=3)
lab.text("MANUAL_VS_AGENT", "compare a manual repair with an agent edit", low=2, high=4)
lab.matches(
    "RELEASE_DECISION",
    "hold",
    "give the release decision",
    "A failed restore test means the change is not ready for review.",
    same=same_text,
)
lab.text(
    "ESCALATION",
    "name blockers, assumptions, owners, mitigations, approval and escalation",
    low=3,
    high=6,
)
lab.text("TECH_UPDATE", "write the technical update", low=2, high=5)
lab.text("DESK_NOTE", "write the short note for desk staff", low=1, high=3)

lab.finish()
