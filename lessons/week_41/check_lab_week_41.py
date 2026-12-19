"""Check your Week 41 lab. From the course folder run:

    python3 lessons/week_41/check_lab_week_41.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(41, "Meridian retention review")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqtVdtu2zAM/RVBTzagBUn6sM5AH4ahPzAUe4mDQrXpRIAte7p08Qz/+0j5kqRJi66bHgKL"
    "Ig8PqUOl47b2JgOeMF6YumK5dOBUBUxVTW1c2AtGlhxKJ1Od6uCX1U07+wA0tKfD0eS1cg6s"
    "I1NWSmvZN2nBRpN98YA/ZIqTVDNcORSMDh4poY0slMV0RCszgPac3bEu5V9TnpBbtF6ub8Va"
    "rD/H/dH1CYraAHqOMQuiFsVHB8JeICUw7v6nl2WUe3hUuY3GAEQ8Q7+NY4FBLor/AeQLgQzc"
    "+4/C3IjVB1GWYvzahNjt+1Cm6KGjMd3l2VUp/SxLlV9cFnqjblrLlGabTyvxYDyI1WK5PfGh"
    "9Uu5/WnW71KRRn7I0sO9MbWJXwSE7GNpXS8ox8v2HAP+Gn1GTvnhTGE3Yh332MNXU1HBTpod"
    "OItKQb1BKD0KohGIJ6nTgo3QvRjU9F/68QxGFW00pQ/ZRddf3hYeqCuThRVPnMNwBX700RhV"
    "SdOmXKQ8k9kewpfVsrH72qHXqXJAD9FzUDLUPocmAzQaWkqQcjg4I2d7f22Ap3cliojkUBml"
    "enMOx368iBh6f2S3PGG26umKTgqj7UivfzPXZZZ5VN7PrxuU0c9AJA1E4IJxujiLb/Om41pW"
    "4ZUO7+ji+FSSWymfoKTDUcLJyEMwOMjMlS1pWzBZODCClSAbmk8mdc5+g6nDsBKOR2jKNuHw"
    "LUnhWupx9K8lD7BDlQkb/ViD+5qUVnjn8XID9eAJVeNael4tM6R3dpT7VUpoG8BfJzco/Yzb"
    "xCervaYhrZS1Su8CA6/h0EBGfy9lnUmnao0eSjceOXmd7aXeQX5GZmaw7f8Amz9SkQ=="
)

lab.check_functions(CHECKS, [
    ("Part 1 · Due for review", ["due_ids"]),
    ("Part 2 · Verify the copies", ["verify"]),
])

lab.part("Part 3 · Your tests")
lab.check_tests("ReviewTests", "test_dry_run", at_least=3)

lab.part("Part 4 · Results and report")
lab.tests_run()
lab.matches(
    "COUNTS",
    {"primary": 0, "cache": 1},
    "record the counts verify returns",
    "Only observed locations in scope get a count, including zero.",
)
lab.matches(
    "MISSING_LOCATIONS",
    ["snapshot"],
    "record the missing locations as a sorted list",
    "A location in scope with no observation is missing.",
)
lab.matches(
    "UNEXPECTED_LOCATIONS",
    [],
    "record the unexpected locations as a sorted list",
    "Only observed locations outside the scope are unexpected.",
)
lab.words("DRY_RUN_REPORT", "write the 80-word report", low=25, high=80)

lab.finish()
