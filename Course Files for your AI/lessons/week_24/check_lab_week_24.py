"""Check your Week 24 lab. From the course folder run:

    python3 lessons/week_24/check_lab_week_24.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(24, "Meridian summary diagnosis")

def original_totals(rows, requests):
    output = []
    for code in requests:
        total = 0
        for branch, count in rows:
            if code == branch:
                total = count
        output.append(total)
    return output


# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqdVE1P40AM/StWTok2qkrLCqkSBxZx5QLSHpqomiZuOyKdhPnYVUH897UnE0gb2oXm0E7G"
    "fs/Pju3XyNROFxjNIJLbptYWnJLWorGZylRRCWPgwW23Qu8e6dLEnXnEr7fCYDLLFNBT4grY"
    "sNDYoLCxwWrV2fjR9V8D1zCPs+h3FqVwkaTQnSdJ/uHIwBHFRW3vnp2o4lrLtVR0YIoU5h6U"
    "E3w+yZMTOON1yxccAqcMPNBd6xL1f2VPWtl3fL7qpTDtp6Dx2XG1GBjsWXTf/oU3IugBlriq"
    "NZI7hxsVdbOLibujCRffSLVDcq4/UxinQL9XJ6s1RLaihoV6QV0P6nRCEtfuhrO+bOvlz+Mk"
    "91/kJnyRy0++CG4bu/tWpJbzPnCOv9geLPBX25NM4LFfhe4BDjtKFTiQ387UoxbFE5ZxJY3t"
    "W/lpOBT3znj/nnkXC2lRLxYD2j2tgeHHNVwMPTRapxUY11C7J6N3xmTQ9J3Iw+YP83vG8IXO"
    "D3PQjqJvz+lJMj8VbVIcOFPEEHGJDS2u+WukxNavsP6mGvWWEbtXYokVO70rm0FrxZJKW8k/"
    "qCUVTZQluIYRjsIx/wciyt9SOBXO75Dj0cJWeEJswG5QavAAEKoMWig/qRpHTk4VG6HWWJ4p"
    "haf0mBIBbO2y3nHOBlRtN1KtzwznZ/VYvCVRg/eAQjD3mdWleTpaXG5ZQTtUoyiphpSjoWwq"
    "9ON0NGD+9g823zIL"
)

lab.check_functions(CHECKS, [
    ("Part 1 · The one-pass summary", ["summarize"]),
])

lab.part("Part 2 · Your tests")
lab.check_tests("SummaryTests", "test_pending", at_least=5, fixtures=["original"])

lab.part("Part 3 · The lost update")
lab.tests_run()
lab.text("BREAKPOINT", "sketch a conditional breakpoint", low=1, high=2)
case = lab.value("SMALLEST_FAILING")
if case is not None:
    if case is Ellipsis or case == lab.starter.get("SMALLEST_FAILING"):
        lab.todo("SMALLEST_FAILING: record the smallest case where original goes wrong")
    elif not (isinstance(case, tuple) and len(case) == 2 and all(isinstance(p, list) for p in case)):
        lab.fix("SMALLEST_FAILING should be a pair (rows, requests) of two lists")
    else:
        rows, requests = case
        try:
            right = [sum(c for b, c in rows if b == code) for code in requests]
            wrong = original_totals(rows, requests) != right
        except Exception as error:
            lab.fix("SMALLEST_FAILING could not be checked: %s" % error)
        else:
            if not wrong:
                lab.fix("SMALLEST_FAILING: original gives the right totals for this case",
                        "Look for a branch that delivers twice.")
            else:
                lab.check(len(rows) <= 2 and len(requests) <= 1,
                          "SMALLEST_FAILING: original goes wrong on %d rows and %d request%s"
                          % (len(rows), len(requests), "" if len(requests) == 1 else "s"),
                          "A smaller case exists: two rows and one request are enough.")
lab.text("FIRST_WRONG", "record the first wrong transition", low=1, high=2)
lab.text("THE_FIX", "record the change that fixes it", low=1, high=2)
lab.text(
    "REGRESSION_TEST",
    "describe a regression test with an independent expectation",
    low=1,
    high=3,
)

lab.part("Part 4 · The profile")
lab.matches(
    "REPORT_MS",
    102,
    "the actual report duration in ms",
    "report's cumulative time includes everything it calls.",
)
lab.matches(
    "ORIGINAL_ROW_VISITS",
    192000,
    "row visits made by the original approach",
    "Each of the 240 requests scans all 800 rows.",
)
lab.matches(
    "INDEX_ROW_VISITS",
    800,
    "row visits needed to build the index",
    "The index reads each row once.",
)
lab.matches(
    "REQUEST_LOOKUPS",
    240,
    "dictionary lookups needed to answer the requests",
    "One lookup per request.",
)
lab.text("PROFILE_NOTES", "explain the duration and which work to target first", low=2, high=4)

lab.part("Part 5 · Memory and recommendation")
lab.text("MEMORY_NOTES", "explain an alternative to a leak and plan an experiment", low=3, high=6)
lab.text(
    "RECOMMENDATION",
    "recommend a change, an outcome check and a cost measure",
    low=2,
    high=4,
)

lab.finish()
