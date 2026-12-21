"""Check your Week 22 lab. From the course folder run:

    python3 lessons/week_22/check_lab_week_22.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(22, "Two-branch rebuild audit")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqlVU1v2zAM/SuETzZgBGh3C7BDMHSnnopih9ZBIdu0I8yWPH10CYL895GyM9uN26CbDjGk"
    "R/LxURRzjKz2psBoDZFsO20ceCWdQ+sylanK6BYK3R1gAEvEjvcMFo2wFja+lO6R7G189lzx"
    "9puwmKwzBbRKrICBl2InVI02tthUZ5AX71cUDY27++VFE5eyqtCgKsj4mEX7jBLMotssSukj"
    "+t2XLDqlQGg+QwfbG0KTdKS4WM9xiMQurbRWqjqLkhTiEI9PvcJ9h4XD8gzse6BXwafbhAsx"
    "k6hNiealaFCoS5kUDr5yyoVwotH138RPEyNJcXqrJ8aJ1zAvO6+49nGScBabAbRvwdMHdRV8"
    "WzFbc4g+LvNRRK7Hhg++i8Yi7be96Cc+ezS+P1pQXOg2lwrL/5Z7P1V0nN/kxCPHShskl3Mz"
    "xoOgXknyT/KvNMr9tDDxRNBC++wX2qcv3Lt5zQSkg8LLSmPbucP1x9OrfFv2m/BcBtXHUxKu"
    "84JCqlfRyMu7/C3dbsr0IKSlt/lDNB7vjNFmasxrTGInjFtOIVP0jZjXEv58jJRowygah8pq"
    "OjfYuhE5NmwzGRFrGK4ghbHqIFQJw1Ol0tL0orP8AIGDAnnKn1mngaItT5R305i87VkqQesa"
    "ciNUsaNunpOlEDxAK4IkjU1fYjnLIPhf4T6/siVi45WTLQbFnSh+ihqhNLJy4HSNbocmJeLO"
    "O0v1GUry6QRC8y2xKz0qr+Ur/ZLYYA0G+V/j01RDEy6RUWhCUTltDqEptXcw9DmY0JQwNuUi"
    "8/b0B5AYMQY="
)

lab.check_functions(CHECKS, [
    ("Part 1 · Differences", ["differences"]),
    ("Part 2 · The audit", ["audit"]),
])

lab.part("Part 3 · Your tests")
lab.check_tests("RebuildTests", "test_pending", at_least=5)

lab.part("Part 4 · Trace and decision record")
lab.tests_run()
lab.matches(
    "BRANCH_RESULTS",
    [
        ("Hill", True, [("render", "changed")]),
        ("Lake", False, [("draft", "unexpected"), ("render", "missing")]),
    ],
    "record audit(EXPECTED, RUNTIME, BRANCHES)",
    "Run audit on the supplied data and copy the list it returns.",
)
lab.text("HOLD_REASONS", "explain each hold", low=2, high=4)
lab.text("REBUILD_PLAN", "plan a clean rebuild from reviewed inputs", low=2, high=5)
lab.text(
    "TOOL_COMPARISON",
    "compare two tool workflows and name who verifies the artifact",
    low=2,
    high=4,
)
lab.text("SERVICE_TEST", "propose a service test labels cannot replace", low=1, high=3)

lab.finish()
