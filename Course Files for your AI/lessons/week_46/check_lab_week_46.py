"""Check your Week 46 lab. From the course folder run:

    python3 lessons/week_46/check_lab_week_46.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab, approx  # noqa: E402

lab = Lab(46, "Meridian review history")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqtVVtr2zAU/itCTzYVodvYi6EPa5c97mGMMbBMUW25EchSKskpIeS/7xzZju1c1nRMgaDo"
    "XL7vXLOj3raulDQjtHa2IaVdb4lq1tYFUkm5xt/ccNM/tUaFIH3Ap1IL78mD8NInw/viJ3zh"
    "U5pxQ+BUsiYoeFyLsPKJl7oeRHieQJXckZxTJ19adEwZp+BXPRtOi1Gxto7IjTSBES2epCbK"
    "kDzhtLSmVq6JZv1dVpymLMqck2XoZfEeZcWEAB4ktQBM6cLypRU68UEEmSC3mzyCFimLqOk7"
    "DDmVvhQaHiIBLUX1yOnNJX8XfOWgyqmta+ki97cNJqmMtnBvrzNF3ukh/dfbzGONoMPPzsdR"
    "KyizEVpV/6EZfGyDI4MxfJZPzNlANVbi0DcFm9d0cs7W8dBUo8N5Dw7i4y57VWE1zeIPoXBy"
    "fgndyqVz1qXZKRPfNo1w22TH6W9Osy7o/WlKS9uC4N8z6uyrB0WA+QIwOSSF3uNllk1OH+AN"
    "fcL1a389Kv5+Ai6hTgg/7JEEUf7aUkO0e5jfW4af79bI9Bqb6Luz+vS2FWqzjmA6z8KiXVfY"
    "2Mu7k/IW7Nvd5dkeK/8Ouh/ZB6B7u/iMbCkjFKvpYRvnO2pEE/dy3LCLcYmiWtweKIxTmOE0"
    "uC3RysPIEdRiMBmlbitlngnSgyKUyitronkLHhGkM4eqMXIWr5/UOWIXQQb/BT0eTCOmYhhJ"
    "h41Nxr6eA3bWlyG7Tj6PiDFUsmLksM0ZsHDSW70BHsJUJKwkqZ0oA4R6AbjY/wGtQEFN"
)

lab.check_functions(CHECKS, [
    ("Part 1 · The state machine", ["state"]),
    ("Part 2 · The summary", ["summary"]),
])

lab.part("Part 3 · Your tests")
lab.check_tests("HistoryTests", "test_history", at_least=3)

lab.part("Part 4 · Results and note")
lab.tests_run()
lab.matches(
    "SCENARIO_SUMMARY",
    (4, 3, 2, 0.75),
    "record the summary for the scenario",
    "Build six histories: three corrected, one confirmed, two escalated.",
    same=approx,
)
lab.words("CORRECTIONS_NOTE", "write the 80-word note", low=25, high=80)

lab.finish()
