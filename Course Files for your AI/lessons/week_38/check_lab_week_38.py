"""Check your Week 38 lab. From the course folder run:

    python3 lessons/week_38/check_lab_week_38.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(38, "Meridian incident timeline")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqVVNtuozAQ/RWLJ5CsiEv7sJH2YbfafkHfAK0cmCTWgp3apmlU9d93xiZA06RSUYLsuZ0z"
    "xx7eIqsH00C0ZpHsD9o4NijpHFhXqUo1nbCWPQgLNj7bV0/4IlOyrhTDp4UtI8dfZ0QDsYVu"
    "e3bRY/TRsp+sjAte8Cr6VUX4BtVWUcJZnPMct7+9Uf8LtoJnU6B1wrhgzvjdZJYKbfUMsoGt"
    "NoAwhLZq9OEUJ7OXKK2wEzDuz/MgutjJHjqpIKbwUBQRylClLGo+rvJpldb1dwo+hIJf5vjQ"
    "kXlCan8Q8yhViwGf5BSYgn3GWcrv/S/z2tzzLE39P19gjkVIfsE39VUyT2ZA2tDoFzDQUt1z"
    "WvIV+zGGh8qLSGwnnLlUrCxrCqhDFMb5xbiP83QinSZk26CrXvR6AfwoOntJ1Yw8L9QjitKd"
    "PqlH5IRnNgp49wOxuZcTl4tdEDdPvsmH+sLDCNnY1Q0Nr6bOsEhieaRFqBNxFlF3Fqe1fIuU"
    "6P3c+vFczRNIYZ3YQEfO88Vcs164Zi/VjsELKOePh5xMmxYMx+1hoOFv9kLtoKUiA9YlqKlI"
    "VL9zdhV4vA0foKfu1gxeReO6E3NHzfBgdgra6W4KnFsDz4M0F6hT/m3Y8ZhvwaIc261s+Nx7"
    "owfqXaiWuT14PgfA759yrJO9dDcJ1O//AT1Pk44="
)

lab.check_functions(CHECKS, [
    ("Part 1 · The timeline", ["timeline"]),
    ("Part 2 · Recovery", ["recovered"]),
])

lab.part("Part 3 · Your tests")
lab.check_tests("IncidentTests", "test_incident", at_least=3)

lab.part("Part 4 · Results and update")
lab.tests_run()
lab.matches(
    "TIMELINE_A",
    [(5, 1, "A", "start"), (9, 3, "A", "timeout")],
    "record timeline(EVENTS, \"A\")",
    "Run timeline(EVENTS, \"A\") and copy the list.",
)
lab.matches(
    "RECOVERED_AT_10",
    True,
    "record recovered(10, WINDOWS)",
    "Check both windows against every rule.",
)
lab.words("UPDATE", "write the 100-word update", low=25, high=100)

lab.finish()
