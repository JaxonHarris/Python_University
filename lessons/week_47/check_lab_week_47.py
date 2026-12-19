"""Check your Week 47 lab. From the course folder run:

    python3 lessons/week_47/check_lab_week_47.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(47, "Meridian evidence gate")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqVVMuO2zAM/BVCJxswArS9pdhDW6QfUBS9xEGhWEwsRJG8kryJN8i/l/QrLyPF6hDIEjlD"
    "jiY8ieBqX6CYg9D7yvkItdUxYoi5zW1hZAjwQwYMyXA++00/fJTOcwu0FG6AL/6G6KokoNkM"
    "N7w8vtbao4IXULqIyftLLhSGXS4yddmuL1s5btMrFHcIhHDKxXsu5kkuvlPkmJKLjdSm3Sw+"
    "UR7fdGHfbsMqaqcL+9yGjfjDysX6P/hfKPF8SVzjxnmk0oY+Z4WrmiTNuOJ+f4lmcWZUA/q4"
    "eK2lSbYyYs82ALSZaQZ0zILSzbKtKmt7X/GX7Iqjr/QZeHIH2dWa8sPevNtWVuHh3SiUeiqc"
    "V6AtLJ9pyVKOkrlYop8IeNS6X49ij4n8HlfQY0Btd9Yd7Ai+mt+iP5OZLHSkJx7QzsNB1+u5"
    "E750RrHwrdrHXuc71TxK1TzafTTqcdJId6IIPEYvn1vu563jPtTcxUse3zQe+qZufHPQsbxG"
    "/SU1/9//SFPjwnvn0zt5rwl7ityKDATrEmiULE/Cyn07VNrZMRvHA0cZuUbDd4wzB+6z9hhA"
    "WgVsRYhui+yiDAINJLIvObCqY6DRVJTSblExTE3AzNXCiNU5g0lWRpxgxTf0DQHWQa4N0qdW"
    "aAuEwlmlo3YWNFXE9XyAq7XEBJmzpoE99SejI9aixGIXiKq28Su1DbivYgOVM7powLfyT7Gu"
    "zv8A1f+9tg=="
)

lab.check_functions(CHECKS, [
    ("Part 1 · The evidence gate", ["gate"]),
])

lab.part("Part 2 · Your tests")
lab.check_tests("GateTests", "test_gate", at_least=3)

lab.part("Part 3 · Results and briefing")
lab.tests_run()
lab.matches(
    "SAMPLE_RESULT",
    ("stop", ["export"], ["review"]),
    "record gate(\"B\", REQUIRED, SAMPLE)",
    "Run gate(\"B\", REQUIRED, SAMPLE).",
)
lab.words("DIRECTOR_BRIEF", "brief the director", low=25, high=100)
lab.text("AUTHORIZER", "say who can authorize a simulated trial", low=1, high=2)

lab.finish()
