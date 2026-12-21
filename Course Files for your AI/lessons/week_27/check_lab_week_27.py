"""Check your Week 27 lab. From the course folder run:

    python3 lessons/week_27/check_lab_week_27.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(27, "Meridian delivery runs")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqlVv9q2zAQfhXhv+zhhqbtGAQK67a+wWCFxARFuSSituRJcju39N13J9m1Y7du2AwJ8ul+"
    "fPfdneTnyOrKCIgWLNoZXbBdpYTTOrdMFqU2juWmWgsuDrBSK+VVpANzpCIOXKqU7Y2uyk39"
    "qqdLMNxp06qhXbEHh9ak0ggrJVFiHYlEzq1lPyCXD2Dqnyi1cbs/o9fv3EKyWCmGzxZ2jDbW"
    "BshRbCHftXv0GP1o2TVbLuNV9GsVpewiSRmub2k9T7KULenXSi7Drtc8T7Ksc6SN3EvFc3K2"
    "4U4cZkKXdZywHabmBUwqH65nBA+gnI/fE+Z8A+Sm4Pew9i9g4qCZdFqUyAyJQJJvf1c8j5sE"
    "KULKVpGZE0ZvnqSd2ejxiX8N2m3uzetVk2zzivlOxveBWxqmNEMugVXPZEDbI74RULxBGbUS"
    "MCqipxeIx5i6Lt40rBPjvrI3oXZNJW9Ccs3bt5B5NplcLi1SWykbN7GSpOfrS4DeejrN0dI3"
    "FoYlT6fadNoDXqwzwIsRM7QfRjfui+mpJeRb1tHxzm6T1PGu4dICu/EYpVa3xmiDusD3YBgC"
    "2WLxegl5bFidkEOLZzJnBX9wWL1hILdBOXI7E7m26G3ECDxIQeBGnPzH0N1D7Q0/atzukHhL"
    "cPFmr0+QsfSA4k8YPnQ2Lqi3CU42Odzd9HZj3Zfh6qK/m500txR3eY7t6xfzdnHZLq6mh8lV"
    "ZQ6xz2nm74y1VDsdU2vHcywy9hu1XDKoTqMrcuAmnpyXkeeZqIyx8gnoFBu4HRRmyi+otiVS"
    "9nnccVJtoQT8U+N7hqd4HF2Hy6RX6p001qUYSmi1HbYfxzBHgk0ysETsd70emsC+GR0yFPF0"
    "ex6Ou7vB6TwVj+M+akfEjcUvh+VzpHjhvyGOLu9Z734mfZ8tafVzZxz5CToL5g7ALC+wixpR"
    "itNQVjjU+Fly4GoPW3JUWfBxjxzRRhMre0nZJCa6bI4Q0QG2YFrBWUnfIO29Q9igKF0dYBzF"
    "JpOPI4Wz7I1Y9O9PVIvd+iTz+h+ctyfhu+QuGGfuUZ9h45qa+cFh3sh6qnHgrEMQAvfDzLzP"
    "7odgekMygQcQA2tLf+D4DYlY9KMK4KbCZy9/AbaVQlk="
)

lab.check_functions(CHECKS, [
    ("Part 1 · Delivery runs", ["runs"]),
    ("Part 2 · The labeler", ["make_labeler"]),
    ("Part 3 · The report", ["report"]),
])

lab.part("Part 4 · Your tests")
lab.check_tests("DeliveryTests", "test_pending", at_least=5)

lab.part("Part 5 · Decision notes")
lab.tests_run()
lab.text("SORTING", "explain when sorting would change the meaning", low=1, high=3)
lab.matches(
    "CACHE_TRACE",
    [
        ("W", "r1", "miss"),
        ("E", "r1", "miss"),
        ("W", "r1", "hit"),
        ("W", "r2", "miss"),
        ("E", "r1", "miss"),
    ],
    "trace the two-entry cache",
    "A full cache evicts the entry used least recently.",
)
lab.matches(
    "CACHE_INFO",
    (1, 4, 2, 2),
    "record cache_info after the trace",
    "Count the hits and misses in your trace.",
)
lab.text(
    "LABELS_VS_GENERATOR",
    "contrast retaining labels with caching a generator",
    low=2,
    high=3,
)
lab.text("MEMORY_TRADE", "explain one memory trade", low=1, high=2)

lab.finish()
