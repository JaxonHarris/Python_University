"""Check your Week 37 lab. From the course folder run:

    python3 lessons/week_37/check_lab_week_37.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(37, "Meridian reservation ledger")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNq9Ve9P2zAQ/VdO+UKCooqyb5UqVDqzoUFBacqGKEJuclUjXKfYDluF+N931yRdR39Q9mH5"
    "0Cb2+d679872i2fzwiTotcDLprPcOLBPKnP4aaiHuhopdOYcWsdDiZLWQldatH493ojph4eC"
    "1lADPSmOwaIbzHyLalyP8sPfjXQE7RqmkeRaY+L8odea4jQ389bQCyGzuZIuy/WDwmdU7V6u"
    "MXiTRqZpV6HURQlDaRuJyu1aHI3jL0wKhwTSjUQnFhB3Ti8EWJcnj/4ozx8hFj9iuI7OLzvR"
    "LXwTtyE8uTmc92LxRUTB0Ns/qcEEs5nzN+VcQoUUZgvlFh8700+lnhPEea8vopgJXZW04aZz"
    "MRB98E9COAlYszsKE2rKr8dBCLzIZJY/j4L7gM2rvUkmSHUzUAiopiQ3BYY1c7tmGFmOxp1J"
    "ZXEpdaYfnJHayoRtCjauEE+FVH6akb3rovXFhejGcAhn0dVlWRPpQMRfqjJaTK0uosUUX3fB"
    "bEXoXg16sX8YlEBVkQTVGKNLJtRYPqtVFx8Gf0nF/f1gcKbkfK2ZyUI0z0tJQhh6HZa74r+L"
    "7HtL+a2KSdczlf41w6OwuTL1M3OTVaRIZrxLb6QqUBiTm1Xuu/mXmu8Hu09tpx+t7YhAjjcZ"
    "MS5s5fWWLn1P36o0fi20fJaZkiOF72zwwfVn3uDlxuuLmA+HdhO+fxWRWGzq9gHnPfhX0/cl"
    "VYpzHDYXDrwRJ9MOjSlmDtM1gbb0RlRol00/2h3VIRObArcRJP/+V/vTMo/rt3SH3b14Wk4X"
    "t9niimqsbF+OI1lR8WyVvAUSyln6c4XRFtwE2WeDaXVEh0BX1FjRIWbBsGzwZ0dxzoJwGLrO"
    "6d2/0hm2mceie7cQ0bBifX09ZLbiR3TkmPzlCe7CjyGvtMZW9GUMHedgcqUsjCS1u9RpKQql"
    "hUdkpZL8GY3dQuH+9TfLvKCE"
)

lab.check_functions(CHECKS, [
    ("Part 1 · The reservation", ["reserve"]),
])

lab.part("Part 2 · Your tests")
lab.check_tests("LedgerTests", "test_ledger", at_least=3)

lab.part("Part 3 · Results and recovery note")
lab.tests_run()
lab.rows(
    "SEQUENCE_RESULTS",
    {
        "K1 Elm": "reserved",
        "K1 Elm again": "reserved",
        "K2 Iris": "unavailable",
        "K1 Iris": "ValueError",
    },
    "record each call's result",
    "Run the four calls in order on one fresh setup_db().",
)
lab.matches(
    "FINAL_STOCK",
    {"Elm": 1, "Iris": 0},
    "record the stock after those calls",
    "Only one new reservation took a copy.",
)
lab.matches("RECEIPT_ROWS", 2, "count the receipt rows", "Replays and conflicts add no rows.")
lab.words("RECOVERY_NOTE", "explain what the worker can recover", low=25, high=100)

lab.finish()
