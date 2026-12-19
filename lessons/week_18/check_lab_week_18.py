"""Check your Week 18 lab. From the course folder run:

    python3 lessons/week_18/check_lab_week_18.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(18, "Meridian display and export")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqtVmGP2jgQ/SsjV4JkN6LsfujpgF2JW610rdSu1KtOJ5HoZBIDPpw4tZ0WRPnvN3YSEghF"
    "29VGuxB7PDNvnp/H7IiWhYoZGQHhaS6VgZVJRZiFWTX8T8usNSwybgzTxk7FgmoNjxtr+IJz"
    "2qutAzt8oJr5ozADfBK2AGv4l6W52XqaiUVtsk9K1brIA0iooXAHzIX0ZpHfLLEuA8zHlHn8"
    "WlDhVT4hmRTifvIWP0Jyab0tZCAkTbRn0/jBIXwDbkNj0wFnESUcDYYbwe768EAXYTEcst+h"
    "ByH5g25DAv1grmgWr+5C8tT/kwtxBGZ+HCIkPZrm45A0TpPpMXzFYqkSjX4zGswDGjUmqfiS"
    "Z1RYmxrEMt96PiykAgU8qx2jDrnH3FbLWhk3aEQcgt+3C7Q4ofe1kGaMhZYvAD/gqfdmc/vb"
    "2FY6eYs+IWkibQ+RnLsL8QN6woynvaUZd9Zf3tqQXG+ut/iPw0u7/D7zQnJAjty6Xf4VQdTE"
    "XnKqeDtde5DQgjOBAU81JNenCpgaPD1tBTgdtVLbHZ3TxO7pbLcPdiFxriEZoXNI3Ezp7Kb+"
    "sVMug1wH0qyYurvxoxYE+3znZtWu6TPlmmnvbyoK9qiUVP6Jg33q04hxEU/n0Hyzzq9W8Zpt"
    "bcVyfQKkzcZNAJ9kxgIUGf7ZL/v5RRUsOgP/RTWf1L27usJPxDZCDPsOBYJlS7PqclCKpcND"
    "SK7eDVs04Ph2+BNRa1uphxxz1Cir5Oc/U9Z1BaVX5M9uImx79egs8aXxNWWD3JVBHX/l6wxf"
    "o2u3fY7N5i4xij6sWLx+zl3CDUs7nHf4cKtapwdzfqS5xt49VaaUz+EY1e187wfnNeGesreV"
    "QVxzw0DY4NCzam3+r8DpTy0C5GIS3/dP0dR3yXMATas+Pa+6tG24sW24Z9s1YsTaiSVSY6rZ"
    "jmQ0db8DWhf6oLmz7WJB50zYJeXejoBm4IwguDagDYaHJf/GNMyxBUEi4yJlGSZA5wIlYxNV"
    "ziTaB3Apqb2LzyZ1luYnAwoqYQl8+OvpE+JJIJOQFoYaLrMXpC3799m835XMlnj7Qsq15viK"
    "Itag7FmA5ii8IGfZQc/mtC3PbHMk1JY2FzRbQ7n8NRJXfesoc91qXMIaxruhG94OIV5RhfQz"
    "pSFHWQeA7QlSqRgsKBfHG12HspM/AXQ47oPDiT5CYydGLgfTMc1xnwUHJphV1VEu5xnto/3/"
    "aKVmxg=="
)

lab.check_functions(CHECKS, [
    ("Part 1 · Validation", ["validate"]),
    ("Part 2 · One list item", ["item"]),
    ("Part 3 · The export", ["export"]),
])

lab.part("Part 4 · Your tests")
lab.check_tests("ExportTests", "test_pending", at_least=5)

lab.part("Part 5 · Evidence and explanation")
lab.tests_run()
lab.text(
    "ESCAPING_EXPLANATION",
    "explain which output escaping before storage would damage",
    low=2,
    high=4,
)

lab.finish()
