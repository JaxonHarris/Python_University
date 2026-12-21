"""Check your Week 43 lab. From the course folder run:

    python3 lessons/week_43/check_lab_week_43.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(43, "Meridian evidence desk")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqtVMGO0zAQ/ZWRT4kwVVtgu4rEBQTi1NNyaiLkdabFamoH29mlWu2/M3aTdtOkUBA+tLEz"
    "eW/ezPM8MWcaK5FlwNbW7KAUHr3aIahdbayP+1znut02WnmPzocjWQnn4KNw6JLufHJHP+Eo"
    "zXINtEpcg0P/tU4cVuvuNKywn5RiD+8jSTKfzhf8hs9n6VkM6rIXs+CDEGseHcWski3P2Qex"
    "zxn9y8o4pTf0fGcb5B0f70ApZHabTac5S2FtLGxBaVjlbDmPny9nOSuKILTTEQR+c9LUOBDT"
    "JnBK5hUhHd+GlRDimwj8RVXV1QkuDgnyIdjbiNGJtegbq901Ykew3vWwTnl9FpX7PVhxArtH"
    "qiJSFUIBJlSmffKiT/izRukxtJIYhXaPaCNbi8RXh5LzQwOK8xaT19D6Tz8aUSWVMdumTgLP"
    "aNpdwinvWK9EW2XZ61nxHzBjaoeCpAMLBSu7gYWCBcN1CCbsXYhpeix8kfV7d0nL0YejUqIK"
    "asJOufZkaTTyVZFeUaYxaFGWFp3rVekS/lktpNHrSkk/Ph6ik0Rdk/Qk+PTmgk//eH/+UdhY"
    "+ymPLum+MsaBBU2OhunqiWmxi2M1DsjJaXaEsErcYxVeHrgzMLra0xUR0nMgvdY8YMlBNtai"
    "9qCNVxIdSNNoCiCHCL0HY0u0Aa0hgsDZorHimcMofzTeOH/jnSoR/HeMk9YROpEY2lvwplYS"
    "lIO2oX/F2dVqlLZUTmwsIoEeRW7UA4KAl98NyYrnX+WjIIw="
)

lab.check_functions(CHECKS, [
    ("Part 1 · The lookup", ["lookup"]),
])

lab.part("Part 2 · Your tests")
lab.check_tests("EvidenceTests", "test_evidence", at_least=3)

lab.part("Part 3 · Results and messages")
lab.tests_run()
lab.matches(
    "BAY_RESULT",
    ("answer", "18:00", ["N1", "N2"]),
    "record the Bay closing lookup",
    "Run lookup(NOTICES, \"Bay\", \"closing\", DAY).",
)
lab.text("VISITOR_MESSAGE", "write the visitor message with the supporting IDs", low=1, high=2)
lab.matches(
    "CONFLICT_RESULT",
    ("conflict", None, []),
    "record the lookup with a conflicting notice",
    "An eligible notice with a different value makes a conflict.",
)
lab.text("FALLBACK_MESSAGE", "write the fallback message", low=1, high=2)
lab.words("OWNER_NOTE", "write the 80-word note to the owner", low=25, high=80)

lab.finish()
