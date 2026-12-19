"""Check your Week 33 lab. From the course folder run:

    python3 lessons/week_33/check_lab_week_33.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab, approx  # noqa: E402

lab = Lab(33, "Reader latency review")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqVVMGO2jAQ/ZVRTknrTWMoVUDqqdofqFa9JFFlgilWHSe1na3oin/vjBMKAUR3DXJkz7x5"
    "zzNjv0Su7W0toxVEW9s20Ai/A9V0rfVQS6VLU5pgcF545byq3dHcSGHIPC57o7yXztNWrYVz"
    "8EU46eLjfvqEE20lq9IAjo3cAhm+W2F+xk7q7dFCg9YpRpHWP/7qhY5d3zTC7uNikWXV+4Jn"
    "1TueJ8WsYoA7yRuRywHJz4HPQvfSwWdAF062LEzVK0IP0IRBPGcwz/iHOUH5cUruyRuw7JI1"
    "oURO8qQMuqrNVaq2rQWvGpSuDBQFHqt4sr2k7wOnmaeLqjoD0PitsNBnWr4KRdX6RmIerW1t"
    "cgEI2sfjBrZrgVZ2WuzdlcA1Vh3T+lJGO+XLaBVKMM8ZlFGjnKOdPGN5Vh1OGG+V0BNQfgPD"
    "ZxPQVW5REfZmTAKwOBhLaI3Q+CNC5+mCcaJlWcKmZz1yxkiILsMfvU7k8YwFyQP8kPxfQzjQ"
    "lYhZ+onldAzG74kYfpcKqFcCNMDvigjs7DXZxCgRg4gK6vBZKF4iI5rwQIT7nP67suSlxVpq"
    "so2dsQIjhUWPB/KAbrkA4cGpP9icfAnCbAC1Yp92Pb0Y9U6YH3JDkXqMTXTHSFF1QLm3uMdr"
    "cJteNp3fA16I0QvaNSbhGd+u1jiw1ORw6vG3EY/tPSEeiruCdUvXqe86reQGRk8GXdtqXNet"
    "tbL2ej8hHLDIVx3+Al10rYY="
)

lab.check_functions(CHECKS, [
    ("Part 1 · The summary", ["summary"]),
    ("Part 2 · The report", ["report"]),
])

lab.part("Part 3 · Your tests")
lab.check_tests("ReviewTests", "test_reports", at_least=3)

lab.part("Part 4 · Reports and advice")
lab.tests_run()
lab.matches(
    "BASE_REPORT",
    {"hit": (38, 10, 10, 10, 0), "miss": (2, 80, 80, 80, 0), "all": (40, 13.5, 10, 80, 0)},
    "record report(BASE)",
    "Run report(BASE) and copy the dictionary it returns.",
    same=approx,
)
lab.matches(
    "TRIAL_REPORT",
    {"hit": (38, 8, 8, 8, 0), "miss": (2, 100, 120, 120, 1), "all": (40, 12.6, 8, 120, 1)},
    "record report(TRIAL)",
    "Run report(TRIAL) and copy the dictionary it returns.",
    same=approx,
)
lab.words("DIRECTOR_ADVICE", "advise the director", low=25, high=100)

lab.finish()
