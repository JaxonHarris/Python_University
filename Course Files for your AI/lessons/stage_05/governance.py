"""Meridian Library governance rehearsal. Synthetic inputs only.
Work in memory. Keep this fixture unchanged and add independent tests.
"""
from fractions import Fraction

# case ID, interface, independent reference route
CASES = (
    ("W1","web","H"), ("W2","web","H"), ("W3","web","L"), ("W4","web","L"),
    ("W5","web","H"), ("W6","web","L"), ("W7","web","DESK"), ("W8","web","DESK"),
    ("K1","kiosk","H"), ("K2","kiosk","L"), ("K3","kiosk","H"), ("K4","kiosk","L"),
    ("K5","kiosk","H"), ("K6","kiosk","L"), ("K7","kiosk","DESK"), ("K8","kiosk","DESK"),
)

# case ID, predicted route, synthetic elapsed milliseconds
BASE = (
    ("W1","H",50), ("W2","DESK",45), ("W3","L",80), ("W4","DESK",70),
    ("W5","H",70), ("W6","DESK",95), ("W7","DESK",40), ("W8","DESK",55),
    ("K1","H",85), ("K2","L",120), ("K3","DESK",100), ("K4","DESK",75),
    ("K5","H",60), ("K6","L",120), ("K7","DESK",70), ("K8","DESK",50),
)
TRIAL = (
    ("K8","DESK",120), ("K7","H",80), ("K6","DESK",110), ("K5","DESK",90),
    ("K4","H",100), ("K3","H",160), ("K2","L",140), ("K1","H",90),
    ("W8","DESK",60), ("W7","DESK",70), ("W6","L",201), ("W5","H",200),
    ("W4","L",95), ("W3","L",70), ("W2","H",105), ("W1","H",80),
)

# Proposed bundle C. Each pair is (tested bundle, result).
CHECKS = ("privacy", "sources", "appeal", "fallback")
REPORTS = {"privacy": ("C","pass"), "sources": ("C","pass"),
           "appeal": ("B","pass"), "fallback": ("C","pass")}


def evaluate(cases, rows):
    """Validate and pair records by ID. Return aggregate counts and coverage."""
    # TODO Read the contract in project.md. Detect duplicates before indexing.
    raise NotImplementedError


def cost(stats, weight):
    """Return the weighted planning cost for one replay."""
    # TODO Count a wrong automatic response only once, even on a desk-only case.
    raise NotImplementedError


def spare(stats, uptake):
    """Return signed expected staff minutes left in the review block."""
    # TODO Use exact fractions. Do not round or clip a deficit.
    raise NotImplementedError


def gate(stats, reports):
    """Return (recommendation, sorted blockers, sorted gaps) for proposed C."""
    # TODO Keep missing evidence visible when a blocker also exists.
    raise NotImplementedError


if __name__ == "__main__":
    for name, rows in [("menu", BASE), ("candidate", TRIAL)]:
        stats = evaluate(CASES, rows)
        print(name, stats)
        for weight in (2, 8):
            print("weight", weight, "cost", cost(stats, weight))
        for share in (Fraction(1, 2), Fraction(1)):
            print("uptake", share, "spare minutes", spare(stats, share))
    print("candidate review", gate(evaluate(CASES, TRIAL), REPORTS))
