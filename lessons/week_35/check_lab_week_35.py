"""Check your Week 35 lab. From the course folder run:

    python3 lessons/week_35/check_lab_week_35.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(35, "Meridian readiness review")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqVVEuP2jAQ/iujnGIpoIXSC1JPbQ+99NQbRJVxJsUlsVmPvYgi/ntnsskuWUCrtSLHj5nv"
    "m6dPGfkUDGZLyGy79yFCcjZGpLh2a2caTQRfNSHlw/n0F09ypJZrBzwqrEEufhv/hEH/wZyw"
    "qYdbGbUPYCsqgBAdWAcrFom5KmBV8pSfZmdezvt1MZfd7OKGj0pVXgDKEJIpm4chfn9MuskD"
    "Plk85B1RZU2c1sG3OzxSLrQMts78bp0VM6VUMca6GixrnfHtvsGIrPPTO+wmpSQuI7d9iiyJ"
    "dOV2QEpNJPgCp9lyYJ8/PLBj84v9jPefZB9tiwzW092xcSGSAf+iiVi9iMJnOU5u5/zBDafn"
    "V4B7wZI09GYyyOuKwVpLxEiLYrK44fRGN9qZG05z+NnhDlc7roUF+6vGpbDRFWcIjSXru3JA"
    "l1qunIj5SnzT1ZGJL1db31Td4tmoUr2pheAPwjrOelcIl2FXY6WuKoX+2VC26i3sAL2yJaNf"
    "Z2gsvUFGRBYUlanx+2OuPlCyoiWRHwJTSJjmEzHrXRhWLXr+92T7Phylh3WyAjJJLPFLsDpl"
    "Trfdm9C1/nTU3SLZ6A02cv/swBKchxh0XVsDHFXOUquj2WIFP74RWP5emknUE4MKT6+eldzk"
    "NzmH1rrJiWzPEWptm8Rhp6hjItCugo2PWyBbIYGvgTMPLX2Idijum7QaOGaTgI+JReFgXeUP"
    "/GPKfxg4DPxtA+Jg2B3m8vwfxOus9w=="
)

lab.check_functions(CHECKS, [
    ("Part 1 · The review", ["review"]),
])

lab.part("Part 2 · Your tests")
lab.check_tests("ReviewTests", "test_window", at_least=3)

lab.part("Part 3 · Results and briefing")
lab.tests_run()
lab.matches(
    "FAILURE_RANGE",
    (1, 2),
    "give the best and worst failure counts",
    "The missing request could be good or bad.",
)
lab.matches(
    "BALANCE_RANGE",
    (1, 0),
    "give the balance for each case",
    "400 requests at 99.5 percent allow two bad ones.",
)
lab.matches(
    "TODAY_RESULT",
    ("incomplete", None, None),
    "record what review returns today",
    "One expected ID has no result.",
)
lab.words("DIRECTOR_BRIEF", "brief the director", low=25, high=100)

lab.finish()
