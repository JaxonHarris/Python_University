"""Check your Week 28 lab. From the course folder run:

    python3 lessons/week_28/check_lab_week_28.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(28, "Meridian release evidence review")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqtVs1u2zAMfhXCJxtwAnTbYSuww1B0D7B2pzgYFIlJhNqSJ8nZgqDvPlG2aye20zSdDoFF"
    "ieTHjz/KIbK6MhyjW4hkUWrjoFLSObQuU5laG10A1+UemkOBWNKeDnnOrIX7nRSoOD56FRu3"
    "ynPa3jGLyW2mwC+Ba7DofpaxxXzdSmnRfo5/S+QOBXyFQ5xFAu1TFqWQRR+yKEnBizgzwtay"
    "T61MqubWjZc8n5jkOTJF9ryuLsocHWY+zEdTIanoEhXtF8tnCqbFSOB/WUb3R5CiugjgxxM4"
    "hl+AI4seftzNfGzLnqrA0g51v7PcDoNodVa41ga9VpusOD7iOA2BpAQrDQ6S5IQ6n1c07v53"
    "xfKY6x0atsExG0naKQ5WvLgka8sUFkPylmchCeTSSq1eC+ssuiza6lyQywWl0xNJZbyfSdUx"
    "TXAKaa1Um3pTN8uspp0ElWrd+7ydBf0q2CZvyaAaQyGPt81lrPS281APSdprkf73a5QZ3En8"
    "E0gL0Z4gxaJ0+zchdTUWdz2kXhaD+5ljZoOuSccJQGeYstLJ3WRzH0+jWWj2s2PmDYX53vhe"
    "SnEstHXONsOgxibPzeTkuK6mmiq+KqSmofpNNxqcVMJHbgcBrpi4ZDxm0d23h/vZ5zqN4fvL"
    "8aC9NnQPIPz8n2HTO2pmzBmr3RrlcTCvArFeHBGllmg5RIoV4e0/esXnvUeQ7udshTndat8C"
    "YEpAS9AtuC2Crcoyl75lOCPupSorZ/1/Cb5laoOCzFQWg9cXMyRsrfhkpHAWTyitIzgdgvqt"
    "x0YJNhotOA31uDryfbm/ME0m/JEzOoZ62ABl117pp5tJU86guwI6DAGt3uWSZsWkM1UVaCSH"
    "ppLIF90HQaQq7fxBpdy1nptGnvDe1S/wLfInGyqNyhdaTfB4VtptwXrjkwQsn/8BA1hkgw=="
)

lab.check_functions(CHECKS, [
    ("Part 1 · Coverage", ["coverage"]),
    ("Part 2 · The decision", ["decision"]),
])

lab.part("Part 3 · Your tests")
lab.check_tests("EvidenceTests", "test_pending", at_least=5)

lab.part("Part 4 · Decision record and messages")
lab.tests_run()
lab.matches(
    "SAMPLE_DECISION",
    ("hold", ["dependency-incomplete", "missing", "source-open", "unexpected"]),
    "record the decision for the supplied case",
    "Run decision on the supplied data and copy the pair it returns.",
)
lab.text("DEPENDENCY_PATH", "describe the affected dependency path", low=1, high=2)
lab.text("OWNERS_AND_RETEST", "name owners and a successful retest", low=2, high=4)
lab.text("MAINTAINER_MESSAGE", "draft the message for maintainers", low=2, high=5)
lab.text("LEAD_MESSAGE", "draft the message for the release lead", low=2, high=4)
lab.text(
    "WHY_NOT_AUTHORIZE",
    "explain why a passing report cannot authorize distribution",
    low=1,
    high=3,
)

lab.finish()
