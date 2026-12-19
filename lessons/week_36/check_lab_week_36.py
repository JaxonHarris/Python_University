"""Check your Week 36 lab. From the course folder run:

    python3 lessons/week_36/check_lab_week_36.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(36, "Meridian recovery probe")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqdlMFu2zAMhl+F0MlGjaDp1q0LsFPRPUF3io1BlulGiCJ5opyhKPruE40mcR25XaeDYdEU"
    "yf8zqSdBrvcKxQqE3nXOB+itDgEplLa0ykgiuJWElB3si/v4YFO+Ki3E1WALhOFnlxGa9mDl"
    "xfsF7tEGgu+wzkohvdd7LEVxmRcQ9622mjZxvyx+SBNjDtaj11VenKJN1vj0p+Tpr5P9TV5N"
    "aqujDK6sFNb5nTTR6dUrbXU3vHTe1TFExVAOmhnGL4/K7dGfSffuD2seE7h4TeBmQuBbce/7"
    "qYTl5RsEEiCWaY7Lq7H0GlvnWTcXuVCue8zyCZj429GHu9+9NFmDSpN2ljL2j5FP6C4Y3RFS"
    "gmH1VmAOV7xUkyfIug7tv4N9l8H11PDlrB/+S/ahN1IS4lzMKUiNw/vjcd4Mk3mZzEWipz7P"
    "RDmeuk7y+yCtdXqQ0nM2bhdRgGB6FO+k9ZOwcjfcTsMltBjPHDsaWaPhz8f8K5BAvVJI1PYG"
    "hp8Dyrh4GsIGofYot+gL0Lbr+bZTG2kfsOFofXTirKdoonouYKYIbs/5GlqpDTYv+dmVQAeI"
    "rQ5t5Ak7nsCg1ZY+njg21VzeuqdHYNgE0jYnFJEASq/tw8CAAkOYTVw9/wXnUOJm"
)

lab.check_functions(CHECKS, [
    ("Part 1 · The breaker", ["decisions"]),
])

lab.part("Part 2 · Your tests")
lab.check_tests("RecoveryTests", "test_decisions", at_least=3)

lab.part("Part 3 · Results and report")
lab.tests_run()
lab.matches(
    "EXTENDED_LABELS",
    ["normal", "normal", "skip", "probe", "skip", "normal"],
    "record the labels for the extended trace",
    "Run decisions(SAMPLE + [(\"arrive\", 8), (\"finish\", 9, True), (\"arrive\", 10)]).",
)
lab.matches("SKIPPED", 2, "count skipped visitors", "Count the skip labels.")
lab.matches("ADMITTED", 4, "count admitted calls", "Normal and probe labels are admitted calls.")
lab.matches(
    "UNRESOLVED",
    1,
    "count unresolved calls",
    "An admitted call with no finish event is still in flight.",
)
lab.words("DIRECTOR_REPORT", "write the 100-word report", low=25, high=100)

lab.finish()
