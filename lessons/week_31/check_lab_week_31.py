"""Check your Week 31 lab. From the course folder run:

    python3 lessons/week_31/check_lab_week_31.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(31, "Branch availability service")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqlVU1r4zAQ/SuDTw64oeneDL1sKSwsu4eltzoERR43IorkleSmJuS/70ix44+YJmV9MLY0"
    "n2+eng6R1ZXhGKUQiV2pjYNKCefQukxlqjB6d16Y7zTfQmP1i769BZfMWnhiFm18Nnyhl1+a"
    "pZkCenIswG+sCoEyt7FFWbR7/im0AZUAfpTIHeYgFLzGD0kW2ZJxzKJZAvE9/RaVlKe/uwX9"
    "Vmqr9F75lS7W1BO/mAqHDhBn0SKLxou/tRoaLtNhaKP38AiHLFLaUWUp1ehYUVAkyCKW55iH"
    "RfxwhmXRcegsClAgLJAv+EzpZdkU/5UaNUjBl5RJDU3WSFghrZPdnOuyjmdDg9M4ycAPKDbo"
    "KqNW70xW+EguI2ODpazJNhe2lKwmSL6z2rdyijIZek7zRuNWnEmJ+Uorjqu9cJvWeexEo25c"
    "nv9WTMYhZ+IRXBum+CbA1aQNYAZYWyocr4bT+6RBZZapMd2YkJXBS8INUbIixxUWBWV8fBE7"
    "1JV7NkabeNbLfpG5A+2H8LQ8ozZurt3uuusRrN/gVYBPkXoefr1f2R8m/EH8iXVoYDYi2MWc"
    "L9pvPan1SziFyrFEeil3BdEB7w4tn9NFv1t2E/HWN1mxOZfITPzZvNZXSXfWm+Osk7Znf5Kf"
    "Nsi3twhc8BFFPSlxgatDkeuwgYdjqKVTvN7efdhr5e9zsYOB590iuA5ErrfthXFs8JXwQUQn"
    "MvxPzMX8/tOav/nNRn7p66MpoEVurNjdGbHV2g/Oa0YQwwn5vWDNeaDeoZseEYSoE/mZW6ri"
    "9RAptgu3aLgK573bzttJtkbpdxsqp8D1rpToMGiwQBsIgu9oatjSOQNdkEmlXEI8KSt/K/MN"
    "U2+Y+3AVpfBZ23DRkhCYLqFRwOki3EnsLLyJd4QG7wS02yAV43XAQml0yd7ogHwtcU8rpnMj"
    "45vmAqIbkQFN127oqHMntGKmviFd72jOB6dvkLFdTCEwJAF/jIARxk3Dg0znEMvj8vgPDDPQ"
    "+w=="
)

lab.check_functions(CHECKS, [
    ("Part 1 · The rule", ["classify"]),
    ("Part 2 · The display", ["display"]),
])

lab.part("Part 3 · Your tests")
lab.check_tests("DisplayTests", "test_display", at_least=3)

lab.part("Part 4 · Results and decision note")
lab.tests_run()
lab.rows(
    "STATES",
    {
        "free 2": "space",
        "free 0": "full",
        "free -1": "unknown",
        "free True": "unknown",
        "no free field": "unknown",
        "timeout": "unknown",
    },
    "record the state your display gives for each case",
    "Call display with a reader that returns each row, or raises TimeoutError.",
)
lab.words("DIRECTOR_NOTE", "write the note to the director", low=25, high=80)

lab.finish()
