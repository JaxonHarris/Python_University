"""Check your Week 39 lab. From the course folder run:

    python3 lessons/week_39/check_lab_week_39.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab, same_text  # noqa: E402

lab = Lab(39, "Meridian release review")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqtVVFvmzAQ/iuWX2okhNJJrbRIfei6Tdr79hTQ5MAl9QK2Zxu6Ksp/3x0xTUJop2wjUsBn"
    "33ffd3ccW+5N60rgc8ZVY40L7Ic3OsdfXLZahQA+kKmspffsQXrwYrBnX/GPTMk81wyvClbM"
    "Q/hmhYd6NVjponUG7I5Vqgzi/i7nq7auc56yD/jsrSyBFg8vG8nIV6LvdjMXXXo9myVsZRzb"
    "pB1TOkJnKkDjRbIb+S2P/G4u8HPotxBX25xv4Dnn85zfI8GcO/BtHXoDPoLroOrtHZre7a7S"
    "o3NxMykof0N6OnB9CsYJchBap/FIqbwyWuzZpVF8vC/j3SXHkFSK71Yq589Ql4CCKe0RLyuN"
    "fRbJAHu6XJ4uXVyeVcKjsvDpZyvrPeogCR1z/qQq0BPlO3IatEVpUVkUlkbOY4Dlos9sQVpe"
    "mud6dnsZOx+MPSd3it3qjTZPqCF9P/sf6PKAPhFtaH3q6r8LNmqE0uAxuYbpV3CP+VnWHkRp"
    "GiuDWtYgFsWbZR535Wnl0JkIPZq6mshtZo0VveLL9E3Dydfh4J8jjTLpoARlw/lbRUMkwK9A"
    "UwSLuaXJlfNFsb9vd3R/c3K0WnZS1RJTn/PdVXGEfRhAmbQWdCUEhZqaK8mE14UNehSNkoc7"
    "SJ2Teo+fhcWWa9n0H4h+8GeHSUPHkD/UtDm0x5zdsMYzSyR8ym5pIXXFnpzRa9Yf94w4pJg5"
    "2waPX5jyUeo1VITXohdFfcHjxS5lkxyGJj+hcejnPuqBVaO8V8gAOhpOJTCs35ePnlHhTwIf"
    "EMj8ZxpDh7ySjUbW2CoNVBQwCmWDT5+I12QXu99lUWHM"
)

lab.check_functions(CHECKS, [
    ("Part 1 · Compatible receipts", ["compatible"]),
    ("Part 2 · The decision", ["decision"]),
])

lab.part("Part 3 · Your tests")
lab.check_tests("ReleaseTests", "test_release", at_least=3)

lab.part("Part 4 · Results and advice")
lab.tests_run()
lab.matches(
    "NEW_RECEIPT_COMPATIBLE",
    False,
    "check a receipt that uses outcome",
    "previous() looks for the result field.",
)
lab.matches(
    "DECISION_WITH_NEW_RECEIPTS",
    "stop",
    "give the decision with otherwise complete evidence",
    "Incompatible receipts come before the timing rule.",
    same=same_text,
)
lab.words("LEAD_ADVICE", "advise the lead", low=25, high=100)

lab.finish()
