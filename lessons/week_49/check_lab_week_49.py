"""Check your Week 49 lab. From the course folder run:

    python3 lessons/week_49/check_lab_week_49.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(49, "Meridian decision rehearsal")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNq1VMFuozAQ/ZWRTyChfECkvWy1+wW9BRQ5ZghWjM16TLtVlH/fMYQE0rBtKtUHhPzseW/e"
    "jOcoyHVeoViD0E3rfIDO6hCQQm5zq4wkgidJSMm4v3rmT9xK17kFXiVWEIFtW/NuQmiqEYrL"
    "u1eCH3DMBSnXYi7WSS6ecpHlopLa5CLlP9m2KM2A/eyxlpkHrJLG7KQ6TG+e0dOVZoeV88hE"
    "kW/FTG9JekWjqBXfQR9+/emkSTzWKD3LHSL+loYwi1fTDHiPgmt5e3MRXcT/UWWRPhD62XfT"
    "yB6Vaxq05dazZyz5yzQcMhuyTudub6aeFWzJralfFq+cDVLbrWT5SEoaGf6jf1a7Ppmbhmk0"
    "kbb7dy3zuWodT4Oo2pkyiljmzq760vShzoR5a87A0zfYOJE/dfTGxo+KPZP5vSrvmsy1uFNt"
    "jy8aX5fmQ6lVWFXeNQd8o+TaUdlSP2VwOw3eO4N/g5cf2cIvCKQK+gVBW9j0LvQdVkxUfsa/"
    "IcjsrceMz73ZWyIyENEM4oG7OQorm3709hN2dR2i8ZiROzQRHFnW0HrXOpIGuCSj5P48ZUBB"
    "GoTRn4xTabtAPM1VLe0eyxiy45OR+BJSFKcM7so4P80FIWcUVI3qQL0c0k1ngrToOoLoccfz"
    "7UHSwa8FTs4MYqEjL9dp50J9Sb6zHmN7lqMivbc8FxeTLk7/AFh7QJQ="
)

lab.check_functions(CHECKS, [
    ("Part 1 · The rehearsal", ["rehearse"]),
])

lab.part("Part 2 · Your tests")
lab.check_tests("RehearsalTests", "test_decision", at_least=3)

lab.part("Part 3 · Results and briefing")
lab.tests_run()
lab.matches(
    "ACTIVE_RESULT",
    ("recommend_restore", ["scope"], ["appeal"]),
    "record rehearse(\"C\", True, SAMPLE)",
    "Run rehearse(\"C\", True, SAMPLE).",
)
lab.words("BRIEFING", "rehearse the 100-word briefing", low=25, high=100)
lab.matches(
    "REVISED_RESULT",
    ("contain_and_escalate", ["scope"], ["appeal", "fallback"]),
    "record the result once the fallback report covers B",
    "Change SAMPLE[\"fallback\"] to (\"B\", \"pass\") in a copy and run it again.",
)
lab.text("UPDATED_ADVICE", "update the advice", low=3, high=6)

lab.finish()
