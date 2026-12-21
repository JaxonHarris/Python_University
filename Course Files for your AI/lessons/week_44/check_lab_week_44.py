"""Check your Week 44 lab. From the course folder run:

    python3 lessons/week_44/check_lab_week_44.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab, rounded  # noqa: E402

lab = Lab(44, "Meridian classifier comparison")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqlVFFv0zAQ/iunPCXCKlvZ9lBpQqztBGLiARAvTYWc5NJauHawncFU9b/jc+s0XVsmhKMk"
    "5/Pdd+fP51snVremxGQEiVg12jholXAOrctVrmqjV1BqKbF0QisLO5uxbpVDQyal5NbCmFu0"
    "aXQdfPUfUmWjXIEfFdZAC99r8du1xptalHVcpeHgFipRuvTdbZ68zxMGd154IGEcNZOomUbN"
    "/VaT7XH4SZzJ9MvHCBXlA7SovO/kHmYRMe9PuUyO8ryLwi6HPhTW2qDHc4NSN09pxoB3UrGT"
    "9ube2NNvHQgFsyG7mfcYo0EsDjz/aNz0Z8tlio9cttxh6hhn5Olh00t24Z9LdsWGr2/YVZYd"
    "guiWyO95FlvPF0J5N489ZIRO32uPTX6vLrOXXG27IvfZ6Hru85OoUtf3ObIPuymIoUBfRnV3"
    "UFZYLU7U1Hl21hsG9A6JngsWn09aIbv4ayp7iDzheTIKB7xh3eyBZh1sZP7Nf2FuK60HG6ED"
    "08+oEMqjieqIDLoYB/iHVSax9sdpxGK5LbaUs/WG4nmaOP055VN0e+xUW8C3O9VRzjx7XrO/"
    "hFv2OfjMBfWOb54DnBqjTfbMgUZHUcgzpOnpyJW/ZAlt2/oGNlsniq9CKwvtaHDQcchS8gIl"
    "rUe4ERSasmmbRgqsoNFSlAItcBfunYUhcFXBDfOkNK2ft6pccrXAivBaH4UCd3jJnArrVBqh"
    "Qs/kgKvGPW0D+HYANZcWQeGCO/GIIT7352t/gK5rNP8YeFcPZ0K3CqkE4cPEhkA7awimFgyd"
    "DeyP5lzs+eYPDHzfAQ=="
)

lab.check_functions(CHECKS, [
    ("Part 1 · The evaluation", ["evaluate"]),
])

lab.part("Part 2 · Your tests")
lab.check_tests("ComparisonTests", "test_comparison", at_least=3)

lab.part("Part 3 · Results and advice")
lab.tests_run()
lab.rows(
    "RESULTS",
    {
        "BASE at 2": (1, 0, 0, 1, 4, 0.33, 4),
        "BASE at 6": (1, 0, 0, 1, 4, 0.33, 4),
        "TRIAL at 2": (2, 1, 0, 2, 1, 0.83, 3),
        "TRIAL at 6": (2, 1, 0, 2, 1, 0.83, 7),
    },
    "record both policies at FP costs 2 and 6",
    "Run evaluate(TRUTH, BASE, cost) and evaluate(TRUTH, TRIAL, cost).",
    same=rounded,
)
lab.words("DIRECTOR_ADVICE", "advise the director", low=25, high=100)

lab.finish()
