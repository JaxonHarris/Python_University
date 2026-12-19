"""Check your Week 40 lab. From the course folder run:

    python3 lessons/week_40/check_lab_week_40.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(40, "Meridian field review")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqdVMGK2zAQ/RWhkw0ihO0t0EO7bOmlUMrSSxyKYo8TsbLkauSkIeTfq5Ht2PG6abc+GHs0"
    "M2/mzdOcOdrG5cBXjJfOViy3WkPulTXIVFVb59mjbYwHl5nMdC71qT8rAGr6p8PO1BjlPaAn"
    "U64lInuUCJj09sVzeJEpXWWGhaeAktHBj1KBLjBB0GV/Ro9rNCB7z84ZL6TSp4yvkvC9ddLk"
    "+4yLjB8UKo8Zv4h5e/jEvSp98EgvQ2K7RXAHKNrc3r6Aib7GergJGkK2UFoHIaBvPElieaLP"
    "laaDMzWyCASA808/G6kTBwcFxy7i2s0QK1iynm1gI9ajsrpKN/+D9QfiInRAuZ9z2qvo+Ehp"
    "1jejjI6vJhl8u2kqw9bni5jOVNIMEXySppfNKJCeo/L7cUnfpCJZfZe6gSfnrEsnAVE78yy0"
    "EH9nb1xejOmLmzA6YjD+RRonlOycbeoZddsjiXudZPyjPMWpfPiScUo3WL5eLZ+V1hOnW9Nm"
    "RqyEsYhqvdczVlLrvkwKEezZNUAgD+Jd+sbQT1JjjF2Kh3+PDQxeQZdieX9GEeeqQC4YJ6Ix"
    "7LL1mRtZxa0Wl89itF/IT8staDpt57xilUJUZsekKRj88k6y1lkwDDsNChEUWzcew3bL99Ls"
    "oKA0TUhNaF0aviFFzyFH/c0CN+bF2KNh4WYok4etq9CD8d01caRxNkj8TaAtpTeoY65XbGvD"
    "jYo/ofXQKlS1P7WNilaX892OswT4zeU32HMLZw=="
)

lab.check_functions(CHECKS, [
    ("Part 1 · Field review", ["review"]),
    ("Part 2 · Small groups", ["small_groups"]),
])

lab.part("Part 3 · Your tests")
lab.check_tests("ReviewTests", "test_review", at_least=3)

lab.part("Part 4 · Results and note")
lab.tests_run()
lab.matches(
    "BY_BRANCH",
    (0, 2),
    "record small_groups(ROWS, False)",
    "Run small_groups(ROWS, False).",
)
lab.matches(
    "WITH_SHIFT",
    (2, 3),
    "record small_groups(ROWS, True)",
    "Run small_groups(ROWS, True).",
)
lab.words("STAFFING_NOTE", "write the 80-word note to the staffing lead", low=25, high=80)

lab.finish()
