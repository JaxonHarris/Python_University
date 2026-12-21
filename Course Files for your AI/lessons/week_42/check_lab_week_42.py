"""Check your Week 42 lab. From the course folder run:

    python3 lessons/week_42/check_lab_week_42.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(42, "Meridian FAQ routing baseline")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqVVE2PmzAQ/Ssjn4jkRum26gFp1UO70krdqlJ3ewIUOTAEtMamNjSqVvvfO7ZDIEsSpRww"
    "jOfjzXsevzCre5Mji4GVRjeQ6/Yv1E2rTQcFYuv+U5WqvalXddeh7ZzJ+w+GZaPz5yHwO307"
    "j1wKa+GLsGijg+MTvZxpEacK6CmwBLexNrqnNbIoy2HPPe5/SXnQdHe/eyEj7xclKbv/8evn"
    "Y8p4ykC3qGq1JfenukELKcsWnN73KVtck6oRrU/k1xD6cBRaagOd2FqoFSRJximGHN1SEYHW"
    "B88MIRuf5N/vZXzMfPSQq0GFu3n45/2n7io09J3FxynO9OYw+3a+3j1+8x29Yd2KppU4Yz13"
    "osEtJJ7oA2pPKJ8yVtQG867Wau/w8NZhbHnAcKr5aOx86unMuwqVF/gMgnlYNhbYICmH1Mhw"
    "mCPf2aVDgX+E7AVx5z2555EojG74in9c/EekFM2mELCOR/opzYrSfLqYJkQH5HPB0Bht5mNi"
    "UBRoqFE3fJGtC1xjWZI0t4kXJTB34CibADB6d5C6OiH1GV32xzNInl1DiyvEA9BA6A1/f5GJ"
    "4LvMhZTrXPeq4/DhKgFoQsc6jvGVq8M4MMehpesueWFKNP7i8xfUcnIHOT8pNijdrjfFIGTt"
    "ZYGNFOqZ1l49K71TIFRBt6YqZU1jQFdQWxnn6HL0bqVSIQfLXjmcrBpmcF7V5x56ioEm388l"
    "yNp2fk9QeSnfOVXARxi+n9xe5ZVQWyxO4CDLkPQ8pnDMjjCNSATsjKZeQ02oLXh1sAhsECb6"
    "1CpHaGnbITqCMamevf4DUCcMkw=="
)

lab.check_functions(CHECKS, [
    ("Part 1 · The router", ["route"]),
    ("Part 2 · Evaluation", ["evaluate"]),
])

lab.part("Part 3 · Your tests")
lab.check_tests("RoutingTests", "test_routes", at_least=3)

lab.part("Part 4 · Results and recommendation")
lab.tests_run()
lab.matches(
    "RULE_COUNTS",
    (2, 0, 4),
    "record evaluate(CASES, route)",
    "Run evaluate(CASES, route).",
)
lab.matches(
    "DESK_COUNTS",
    (0, 0, 6),
    "record evaluate for an always-DESK router",
    "Use a router that always returns \"DESK\".",
)
lab.text("FALLBACK_MESSAGE", "write the fallback message", low=1, high=2)
lab.words("RECOMMENDATION", "write the 80-word recommendation", low=25, high=80)

lab.finish()
