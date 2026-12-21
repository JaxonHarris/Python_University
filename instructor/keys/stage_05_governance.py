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


def index(items, allowed, time=False):
    result = {}
    if not items:
        raise ValueError
    for item in items:
        if type(item) is not tuple or len(item) != 3:
            raise ValueError
        key, a, b = item
        if type(key) is not str or not key or key != key.strip() or key in result:
            raise ValueError
        if a not in allowed:
            raise ValueError
        if time:
            if type(b) is not int or b < 0:
                raise ValueError
        elif b not in ("H","L","DESK"):
            raise ValueError
        result[key] = a, b
    return result


def evaluate(cases, rows):
    channels = ("web", "kiosk")
    expected = index(cases, channels)
    observed = index(rows, ("H","L","DESK"), True)
    if expected.keys() != observed.keys():
        raise ValueError
    counts = dict.fromkeys(channels, 0)
    routed = counts.copy()
    wrong = unsafe = late = 0
    for key, (channel, truth) in expected.items():
        result, elapsed = observed[key]
        counts[channel] += 1
        late += elapsed > 200
        if result != "DESK":
            routed[channel] += 1
            wrong += result != truth
            unsafe += truth == "DESK"
    auto = sum(routed.values())
    coverage = {c: Fraction(routed[c], counts[c]) if counts[c] else None for c in channels}
    return dict(total=len(cases), auto=auto, wrong=wrong, unsafe=unsafe, late=late,
                offers=len(cases)-auto, coverage=coverage)


def cost(stats, weight):
    return stats["offers"] + weight * stats["wrong"]


def spare(stats, uptake):
    return 35 - 10 - 6 * stats["offers"] * uptake


def gate(stats, reports):
    blockers, gaps = [], []
    for name in CHECKS:
        version, result = reports.get(name, ("",""))
        if version != "C" or result not in ("pass","fail"):
            gaps.append(name)
        elif result == "fail":
            blockers.append(name)
    if stats["unsafe"]:
        blockers.append("unsafe")
    if stats["late"] > 1:
        blockers.append("latency")
    web, kiosk = (stats["coverage"][c] for c in ("web","kiosk"))
    if web is None or kiosk is None:
        gaps.append("channel")
    elif abs(web - kiosk) > Fraction(1,4):
        gaps.append("coverage")
    if spare(stats, Fraction(1)) < 0:
        gaps.append("staff")
    status = "stop" if blockers else "hold" if gaps else "review"
    return status, sorted(blockers), sorted(gaps)


if __name__ == "__main__":
    for name, rows in [("menu", BASE), ("candidate", TRIAL)]:
        stats = evaluate(CASES, rows)
        print(name, stats)
        for weight in (2, 8):
            print("weight", weight, "cost", cost(stats, weight))
        for share in (Fraction(1, 2), Fraction(1)):
            print("uptake", share, "spare minutes", spare(stats, share))
    print("candidate review", gate(evaluate(CASES, TRIAL), REPORTS))
