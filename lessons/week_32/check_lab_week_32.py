"""Check your Week 32 lab. From the course folder run:

    python3 lessons/week_32/check_lab_week_32.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(32, "Desk feed migration")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqtVduOmzAQ/ZURT6ClUciqL0h5abU/0G77UECVA0OwBDa1zabpav+9YydcEkhUrWpFER7P"
    "nJk5czCvnpadytGLwSuVbCCX7RF400ploEBs7T4VqXCHBTMsr5nWqAef3mSdzrZOcGNQG2ty"
    "Z/CZUYjf21fP9GdNQZwKoFVgCRrNt9bXWJe91S67XzHYQuKn3o/UC6HgufFfUGkuxTYKoVSI"
    "200QhEAen256rIMgu4LdnWHnQZsQctaynJujfa6wLlyKEWBci3VNAT6eAR5DENLgNvV+p56r"
    "ZmzesvIzl03LFM442GEpFVKx/Tx8/0RLeO4jCK4Jowkp8/SrY7UvpGpYzf+ccFe7JMroR3R9"
    "FazVlTT+5m78tKpJyhCS7F7Y3P/UxnXMuZ4k9SxJqZdRn9G7ynFzyOb46xn++p34TihDmqvp"
    "lZzw9Wx41DMoeQAuIHl9uyHOZ9VhcOPsQ7SsO7h0txCD1K+gHoO5PJ0k1/8EPRVzNLwNWXwZ"
    "euCmmtL5hXH7zn9ndYdPSkkVxPNcoziJowVOERcopanYV/dyQpeM11iaEBTfV8Yx7yeZEyxd"
    "EjY6iaPT84Pd9dYH97QLgf2f5nopTYqhFklCnm1O05WbvHqCNe7ydTfkanoPWMea7bC2xwNR"
    "wETRI8egUKoCFRbgqIKGmbyicVVM7NH6dcJoIFeouTZYWMyOEtncI6a19kkz0uhiVSd9LxcV"
    "Q8O15mIPxD0XL2SkilwAKEsVjEzdKOF2XtvYRdqhe2xacwzpc9MyThyQyLu25jkzJ5b0gbXt"
    "QM3dOsbus7e/m/41xg=="
)

lab.check_functions(CHECKS, [
    ("Part 1 · Normalize", ["normalize"]),
    ("Part 2 · Compare the feeds", ["compare"]),
])

lab.part("Part 3 · Your tests")
lab.check_tests("MigrationTests", "test_migration", at_least=3)

lab.part("Part 4 · Results and decision note")
lab.tests_run()
lab.rows(
    "FREE_COUNTS",
    {"OLD A": 2, "NEW A": 2},
    "record the normalized free counts",
    "Call normalize on each row and read the free field of the Snapshot.",
)
lab.words("DIRECTOR_NOTE", "write the note to the director", low=25, high=80)

lab.finish()
