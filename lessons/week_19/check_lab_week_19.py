"""Check your Week 19 lab. From the course folder run:

    python3 lessons/week_19/check_lab_week_19.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(19, "Shelf helper review")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqlVNtu2zAM/RXBL1UAL2iAbcAM9KnoD2TDXuIgUGw6EWpLniQnaYv++0jZni+J06DTg2FS"
    "hzzSIcW3wOrKJBBELJBFqY1jwrpYxaqxKiWdg9qV5MJatoSDhOMv9Fne7s7JfBQWZlGsGK4U"
    "MkYbm0JaK9WOW8izdpOWg5NjD4x3Hlp3FJdJYx2fRaxEujhWdxcwm9LIg3DwAUw/EyAOluAq"
    "o5hgudhCPo+DCfw2F6oJQdckDHWYOOCs+6UbzxEAxj39qUTOM6lSlMJyuvssZCu+CJHDXzcO"
    "0MG/ku3PQPaQ+Pri3yiUzoWR6xlVa1AGm+gSbi1CXedHYdLoggBtXrvXxybj1RJUDgyKNZEJ"
    "NQ569UmQdF77rlBLpXzO/y3A+iY0HaZFj2V9UU6cznQ9SrfvJ1wKacHynx79ZIw2fTStHpnv"
    "Q6OfQaFxTqlgJ5w8wK2kv0VewUVOu0fwxspX4F8W50SQ7jB8zJJpwxJdKRcyOJWQOEixHGw1"
    "TM3vqR1tIfK819k927drAamsitrxfegYpfsxhi/u6343O2gci76jC1+PLt2pZKstTS3ub/Pg"
    "v2OFLvZFT7Y6qFMCeYOQBSSfxYm6eguUKPxs7Q3NeX8uEtzPJAK1TRCxZpcJldYziaU6sc7Q"
    "LsldD22mTQqGUlRYaSL8lyJYv4fsCr2fB1Pk4PY6tSFTiMTyZpVKnNTK+uNAUbqX5gCfo/av"
    "YIpb5NhhWOn2isZ3Mes9nU+Rtq9mQNtVMsLR00Lq9m6Ju+cz4O1CP2L2z2iSdqupHWWKTDpj"
    "IBKyXoG5vQEcsHk6zbp+/wsEblo0"
)

lab.check_functions(CHECKS, [
    ("Part 1 · The static check", ["findings"]),
    ("Part 2 · The shelf contract", ["shelf_size"]),
])

lab.part("Part 3 · Your tests")
lab.check_tests("ReviewTests", "test_pending", at_least=5)

lab.part("Part 4 · Review notes")
lab.tests_run()
lab.rows(
    "DECISION_TABLE",
    {
        -1: (True, "skipped", "skipped", "ValueError"),
        0: (False, False, False, "small"),
        4: (False, False, False, "small"),
        5: (False, True, False, "medium"),
        9: (False, True, False, "medium"),
        10: (False, True, True, "large"),
        11: (False, True, True, "large"),
    },
    "fill in the decision table",
    "Walk each count through the three if statements in order.",
)
lab.matches(
    "CHANGED_FAILS_AT",
    10,
    "record the count whose assertion failed",
    "Only one count sits exactly on that threshold.",
)
lab.text("CHANGED_REPORT", "say which test failed and what it reported", low=1, high=2)
lab.text("STATIC_LIMIT", "one limitation of the static check", low=1, high=2)
lab.text("COVERAGE_LIMIT", "one limitation of decision coverage", low=1, high=2)
lab.text("CHANGED_LIMIT", "one limitation of the changed comparison", low=1, high=2)

lab.finish()
