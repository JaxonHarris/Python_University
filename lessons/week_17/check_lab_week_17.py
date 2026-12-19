"""Check your Week 17 lab. From the course folder run:

    python3 lessons/week_17/check_lab_week_17.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(17, "Meridian shelf notes")

# Hidden checks for your functions. They are packed so that reading this
# file does not show you test code you are meant to write yourself.
CHECKS = (
    "eNq1Vltr2zAU/iunfrJXYaK0rF2gD2npw2AUGsYeFpuiJEpt6tiZJDcppf9958h3p0lTxgKR"
    "dTn3yye9OjrL1Vw6I3Di1TpTBpQM0iAtF3kaGyO1oa15IrSGu8zIn7ij3erMp+WN0NIbBSng"
    "byGXQAcP60zHJs5S7WqZLKtj+hm5NXAFgbOdjk9Hg4vQfvgkLJcngdMQR7HRSBzFj1GCf1RN"
    "7Ay5x6eB4zWEpMVHI6Uyt39ykbjEyWDqupxdeixwBheBw+6yVHoMXPeS8a92l+Nu4ExQFm3z"
    "r2x41qUODymZkjVTMZqFsMwUuILNPPbAHiBOrekhWhA4pWNWU+Vss6CDSkkdviQ2UqGCfvB2"
    "LFAyFSvpNoJhOh43GihK+Ln2h9ZDJMNpn847Tr4/GnzDJF3TpxDu2899Jfq+Q9B3aSbmTxrr"
    "KPqEU9spCuMhjcMJVQbpuaaPCpzfQcCtakWEtLK0xaQgP8IzZK55O4LJwcqzcXHad2klEkz7"
    "Si52XKJqSLFdqBCwAgrD14mI02KKHg3DehrkyyXndmztDgaivRhft1a8nvLhGRVQSzf9NrGJ"
    "Cpd1PqMmdcmaKxq8Hume7qkbjniYjTrGYtpuh49C23DieGP5rQE7tb6KzQGYCJwvnJ/DaeV6"
    "2AaIQ5ZbqKgtx+7m54wPB3Xff9zfpSONIBx/ZOljWRcd02i/UybdPBRiJyLWUru/RJLLW6Uy"
    "1c9Gz3xs35Oig/9NbMuRtsgyLw3E326NEjeRxFY9BuQFEqh0J3flPqZPyaVE3XNZ0+4gN+Ik"
    "EpbH/jJPkpUw88htweP7Kfqu8UKiHBLWF21q6UFHWZ4swIo5jAHE6T+qLF+jOpVtbF47e/IZ"
    "9+huKO8EsEVzvPkHAPZ9+wma/5cDJWrQbed1scp2W4FV9l64qLAGTWrPBxeqXNnFMcBDoq9o"
    "+AB4KBwYi91IWt5DQahYtBTKRn7bPCU8X69F6lIAOINLkoPmO1S+Gl8+01eHGoPeQPXrxu8+"
    "YIg8ETOZEFHTniMgwfjEwKhrEOkCa/051sRBgczUQipizbExSVGL1QnfGOxVXF79HbVF+47A"
    "RBIyrAyRxALV6KJE5AJKpuSlo7JgO6yuvpbfVSigPievSH8qN6V+bcSLhpa9n1JcX557AlzG"
    "tLCjJm4QBQmUhEQuDZqDlbMv2AyOMsfeQseYgjcIzCOhxBz91rDJ1JM950MOinAYGhj+rE0t"
    "+PXbCNvLTQ9TR2C7XVMpVpXIyhwZ8STTveXRE4TWhG9/AbkkuIk="
)

lab.check_functions(CHECKS, [
    ("Part 1 · The pattern", ["reference_pattern"]),
    ("Part 2 · Highlights", ["highlights"]),
    ("Part 3 · Rename", ["rename"]),
])

lab.part("Part 4 · Your tests")
lab.check_tests("NoteTests", "test_pending", at_least=5)

lab.part("Part 5 · Evidence and explanation")
lab.tests_run()
lab.text(
    "WHY_DIFFERENT_METHODS",
    "explain why validation and scanning need different matching",
    low=2,
    high=4,
)

lab.finish()
