"""Check your Week 25 lab. From the course folder run:

    python3 lessons/week_25/check_lab_week_25.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(25, "Meridian branch modules")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNq9VktvGjEQ/iujPS0SIlV7Q+ohiThwaA5VeoLVyqyHYMVrU48XiqL8946XJZjX8mjUvYAf"
    "M/PNNy+/JWQrV2DSh2TqbAl+NUcCVc6t8/DDykrjM2+Nzdg0m5VR3iP5sFVoQQQPTphi9sx7"
    "lG5Oe2H5KAg7/bEB/iROgdD/mqeEerrZDV9Y93CBxhN8h1G2d1JYifXBOLkfJ10YJw/rH17t"
    "3yXlka+W4hXzSY0q5etiFQS2yrqxyU7wYwMwIM+losIu0K2OI2WP0fkhDQ15toDph+VuRFjn"
    "qNTgdyX0VqCX50aUmOe1VwHmZWJr164UynOhdTDFRK4VrGmkqiyFYzVZmx6p3FZX52olT9YP"
    "TRrd68JCOIpUnnViHS62nB2GrLBatkfryRpMlVkIraTweNzw0fOrcN3q+p4/pSJS5uXApaXy"
    "s1j3T6EIKb333qlJ5XHgnHWxwE5l9Li47b/Q7HDqkGZtTO9nXeN1k6t3Xy/I1qZGj9Z7m/Ae"
    "q6M4K1vs1+Z6Yj5HIzlMj5fW0w2efXDbFO4Jd/5LtrZDOOPstxuc/WhX2a1Nbi8b/dI2TR7p"
    "ICWtn6HLj06V+uhgSgx0GTCOOFVi2dMR8nHjr0Xa/KovxDSyvbsv19CYfUJaXpsyt6CO2auj"
    "XzMb0DO9SYgc8Wtj9JaE0RfeHdHzobc7gIOAFhPU4VoUrj7gn/AWIRBGAo+mujHaysOkUlpy"
    "5wySFbfGYCmWTLL3LrSYDoPklNXa2JbB/vY/GwQBQRbK+gWwxkFgmIw2NLy/VXgOWzMUTpNS"
    "mVdjlwaCBgIXZgPsjoZbaWka/8XMFIKLUoJDITkHDC65arXikCqk3cvKms9hJ+4GF+NkoSZi"
    "BPyaW/GhxDAIOHkvhpW9/wWCoLgg"
)

lab.check_functions(CHECKS, [
    ("Part 1 · The branch module", ["make_branch"]),
    ("Part 2 · Invalidation", ["invalidate"]),
])

lab.part("Part 3 · Your tests")
lab.check_tests("BranchTests", "test_pending", at_least=5)

lab.part("Part 4 · Design notes")
lab.tests_run()
lab.text("HASATTR_STATE", "explain why hasattr can change state", low=1, high=3)
lab.text("CODES_BINDING", "trace the binding of codes and say who invalidates", low=2, high=4)
lab.text("WILDCARD_AND_ALL", "contrast wildcard imports with explicit access", low=2, high=4)

lab.finish()
