"""Check your Week 30 lab. From the course folder run:

    python3 lessons/week_30/check_lab_week_30.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(30, "Meridian request context")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNrFVktv2zAM/iuETzbget3zUKCHYdth12LYJQ4KxWYaoY7kSXKyrMh/HynJi5PYRbMd5pNN"
    "k/w+PqWnxOrOVJjcQCLXrTYOhN2pSupSlWpp9BoqrRz+dBthLESVT0H0XZiBVrvrf9eILX/z"
    "zyjqlHQOrWNR1Qhrex/fSGjT/nfx1epGOKw/BhL895OwmN2UCujx3Mj/EirRus5garFZ5oRe"
    "Yw6ibW+tE66zvT4/FlHBLczmAxGxQ5I9lYnbtVhS9GWycq4tk5zeDP7oCPhe1vyHfe8Ptgtc"
    "asPG3knBcaYZh9UrHDhaVHWKG1RuyKfnVBDdg8KRh62QDrZGtCnp5AEpB4MVyg3e47p1u9x7"
    "z4ZhNsuCEovGffnRiSaNVoHvQNEgJU55Cj3ogTIX4Z4qXnXGEC2f3iF5g7ZrnKXwA8nYLMWD"
    "cCs0Xr3oS1Mmd6/LJMvhVPqGpANCxC8W0KeCukzBL9mms0XwQDEEo3ne45/n8yT44CmH2bEe"
    "P2dFL8hpq5XFgprHuNADoY9Y6c31NQtWKGo0XjLilJ+UaPphUe4qIHjm3OWv2kZI5ZPBWj+v"
    "YotdcYuF9s3m+/wisgtd7wLX8BY7dZ5NVJUMnY4TM8yf049+QGLJC4uOiqQ7h4YID/TM7iTr"
    "oQVOq/v2yGq0Oj3UA0FlHME52lIq0TSniL0hxUKmnvlUuEshm24k3IPawrB9ejxdca5uLo3g"
    "7t1Z2EZIi3DXKSfX+MUYbVLuBusgcjuy2Eq3GuLcsbVNh+bZi/L/zvedibm5qAZW1oHUaEbj"
    "BJxlVDc1tc9YX5OIfh6FqY184NKObd8XDOL45B1PJ0GGMRORQ9hCf8SLKOY1NB/b7P35lfZk"
    "J/Y7LecXdU9fJ1r2A48TGhdNPEVRJvsjenGH3k50x3t2QMSfa42e5MjhMbFoZ9fz2aAI84k6"
    "+Wd2XprTquRT3cT0s8kNp/Rkj/5T0f6iUff/rcAfXlDgiaKF0oyl/UNMO336DWZ5zp4SJdb+"
    "5ji8yxUnVwg2acQCG1bkO80NuK2GiGFBOCBdhEcaOqBLhDSgtwq+frZs2dEOZCxvmdARCc+h"
    "xiNuDHKF0BrcSN1ZWEhVS/VA5+Ua6UtUjyCWdACB7aoK7V8Ax4U+Aoy8uC1h61bQJQlBqNqz"
    "6UlIC5F2fTluLN4ILi9lyiH5XusN0ubTfEGDaEDZbh3fs7Shz8txD5M2Ai3AT0VoVH+u0dEC"
    "A/1TrPn+N9RS9nw="
)

lab.check_functions(CHECKS, [
    ("Part 1 · The context wrapper", ["wrap"]),
])

lab.part("Part 2 · Your tests")
lab.check_tests("ContextTests", "test_pending", at_least=5)

lab.part("Part 3 · Tracing and logging")
lab.tests_run()
lab.matches(
    "RETAINED_BYTES",
    70000,
    "compute the retained bytes",
    "Only the kept traces count: traces x spans x bytes per span.",
)
lab.entries("MISSED_COSTS", "name two costs the estimate misses", 2)
lab.text("ID_VS_TRACE", "explain why a request ID is not a full trace", low=1, high=3)
lab.text("PARENT_CHECK", "propose a check for lost parent context", low=1, high=3)
lab.text(
    "SLOW_DESTINATION",
    "recommend how to handle a slow destination and a full queue",
    low=2,
    high=4,
)

lab.finish()
