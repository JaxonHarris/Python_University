"""Check your Week 45 lab. From the course folder run:

    python3 lessons/week_45/check_lab_week_45.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(45, "Meridian monitoring review")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNqdlMGO2jAQhl/F8smWXATsVmWReqraY0+9EVQ5yWSxCHZqOwWK8u4dJyabiOwurZFINDP5"
    "5p8Z2xfqTG0zoGtCC2sOpLAy88poR9ShMtaTb9GQ4C+aaq28B+eDKSulc+SLdODY1T77gX/B"
    "xNeJJrhyKEhw/ExNrXNpz8xBWVy9YRXGEilSUcoUSpETpcmGsaVYzrlgj+0joRZ+KzgmVFw1"
    "sYVYzDm6es7U6jmfxGPLcV6mJQw5D8HzPqcTEnFTnA93CpqLxdOgMFdJ62Bc2Me7MK2exVOL"
    "m+Rwvl2PMaH1MxwaWP/1Vy1LdjA4N2PZJaFHSBO6lo3o39OGb+L7VrA4Hs7D6EeTPSjnlH6+"
    "GaxMHWhPPpOeyBIag1Hod6MhKN8r4/aTzuaF9bpyFNxw0eXi93zQi5mL+Sj/IrR0UH80/B/8"
    "BhayDVk3TTzdNnDUu5VYjfWu2hQv4eko/LpT+/CHZQAM4wGPHuBHcpaZ6sy4SOPLHZXiieVi"
    "NNnbI/H+cRiu0U6YhDVvCesUdTVhHBWEhsY6vN42F6rlob3o2ttqNrqQQmS7uYM/lrcmcMK8"
    "ROoc21SaI/E7C25nytwJHFpmIYBaf3fySIY4zIawGj0h6xVGtw12akpC3O/TCqKT7OHcJfoD"
    "1hBvvCz/Oc1pOoXfAXF1VZUKcnJUOjdHLE/pqvYOr/psJ/Uz5K8k2zZ/Aee72nM="
)

lab.check_functions(CHECKS, [
    ("Part 1 · The monitor", ["monitor"]),
])

lab.part("Part 2 · Your tests")
lab.check_tests("MonitorTests", "test_monitor", at_least=3)

lab.part("Part 3 · Results and explanation")
lab.tests_run()
lab.rows(
    "CHANNEL_RESULTS",
    {"web": ("stable", "0"), "kiosk": ("stable", "0")},
    "record monitor(BEFORE, AFTER)",
    "Run monitor(BEFORE, AFTER) and write each delta with str().",
)
lab.matches(
    "POOLED_BEFORE",
    (16, 100),
    "record the pooled referrals before",
    "Add offers and totals across channels.",
)
lab.matches(
    "POOLED_AFTER",
    (34, 100),
    "record the pooled referrals after",
    "Add offers and totals across channels.",
)
lab.words("EXPLANATION", "explain the pooled and channel findings", low=25, high=100)

lab.finish()
