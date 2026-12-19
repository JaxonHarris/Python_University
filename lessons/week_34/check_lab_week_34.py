"""Check your Week 34 lab. From the course folder run:

    python3 lessons/week_34/check_lab_week_34.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(34, "Meridian queue limits")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqVVE1v2zAM/SuETjZmBG1zC7DD4rbArlt3io1BkenWqyy5+ljXFf3vEyXbSZsUSwXYpiTy"
    "vUeK8jOz2huBbAWs6wdtHHjVOYfWVapSrdE9CC0lCtdpZWH0afDBIzkIya2Fklu02RS4uAkv"
    "WspXlYIwGmyBNn7Kru+czSzKdtqjQfNFwEHjrh48l5ntei+5w2xTsYrVBVzkBWSbYKQnz08M"
    "/rKO4WdzeFiqWAEVSxsfhKLAck9QNsKd55O0CDy5EfabCmy9se6gAFvuxB1a+BwFrssEcZk+"
    "r9/1KXJHPBK2JzNOEmwSnMROKZ1aixl8mRc7/4PxlpaoLpJJ+S13Ypb5aQc7E/+/SEcKzyVX"
    "Ag9KL3Q/SHTYFGDwV2hzsgZUTaduw3m87oByZLu6HpvgqNpSezVK3jhotQFXwCN0akdWw6eZ"
    "LpgjH0ETCcEH6EDFSLsNl3PzzBTv4zWNl22xd5/IT/ItStqdBK/gLxoNduACC8A/XAQpnQOu"
    "GpDYOv0bDTxqc0/RPiASyRzN6pcCjlLGBn6Hcf3j2/cb4A6SLjiPbMsipD54+rGIO65usfko"
    "ZTq6d0gxJPIEXy8h1NCCH6jOMV35BFph0JL0HiOsX/4BUueE2A=="
)

lab.check_functions(CHECKS, [
    ("Part 1 · The queue", ["simulate"]),
])

lab.part("Part 2 · Your tests")
lab.check_tests("QueueTests", "test_queue", at_least=3)

lab.part("Part 3 · Results and decision note")
lab.tests_run()
lab.matches(
    "BURST_AT_1",
    ([("A", 1), ("D", 1)], ["B", "C"], []),
    "record simulate(BURST, 1)",
    "Run simulate(BURST, 1) and copy the result.",
)
lab.matches(
    "BURST_AT_3",
    ([("A", 1), ("B", 2), ("C", 3), ("D", 3)], [], []),
    "record simulate(BURST, 3)",
    "Run simulate(BURST, 3) and copy the result.",
)
lab.matches(
    "EITHER_MEETS_BOTH",
    False,
    "say whether either limit meets both goals",
    "Compare the rejected lists and the longest waits.",
)
lab.words("DIRECTOR_NOTE", "report both limits to the director", low=25, high=100)

lab.finish()
