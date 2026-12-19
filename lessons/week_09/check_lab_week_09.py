"""Check your Week 9 lab. From the course folder run:

    python3 lessons/week_09/check_lab_week_09.py

Add a path at the end to check a copy stored somewhere else.
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from labcheck import Lab  # noqa: E402

lab = Lab(9, "Device desk")

REQUESTS = [("M1", "in"), ("M1", "out"), ("M1", "out"),
            ("M2", "out"), ("M1", "in"), ("M2", "hold"), ("M9", "out")]
TESTS = {
    "no events": [],
    "repeated return": [("M1", "out"), ("M1", "in"), ("M1", "in")],
    "one-device checkout": [("M2", "out")],
}


def replay(events):
    state = {"M1": [True, []], "M2": [True, []]}
    rejected = 0
    for tag, action in events:
        device = state.get(tag)
        if device and action == "out" and device[0]:
            device[0] = False
            device[1].append("out")
        elif device and action == "in" and not device[0]:
            device[0] = True
            device[1].append("in")
        else:
            rejected += 1
    return {tag: (a, h) for tag, (a, h) in state.items()}, rejected


SETUP = '''
def _state(device):
    return (device.tag, device.available, list(device.history))

def _desk(result):
    desk, rejected = result
    return ({tag: (d.available, list(d.history)) for tag, d in desk.items()}, rejected)

def _isolated():
    a, b = Device("A"), Device("B")
    a.check_out()
    return b.history == [] and a.history is not b.history

def _transitions():
    d = Device("T")
    steps = [d.return_device(), _state(d), d.check_out(), _state(d), d.check_out(), _state(d),
             d.return_device(), _state(d), d.return_device(), _state(d)]
    return steps

def _fresh():
    first = replay(list(requests))
    before = _desk(first)
    replay([("M1", "out"), ("M2", "out"), ("M1", "in")])
    return before == _desk(first)

def _input_kept():
    events = list(requests)
    replay(events)
    return events == requests
'''

lab.part("Parts 1 and 2 · The Device class")
run = lab.run(main=False, setup=SETUP, calls=[
    "(_state(Device('M7')), getattr(Device, 'branch', None))",
    "_isolated()",
    "_transitions()",
])
if lab.untouched("Device.__init__"):
    lab.todo("Device.__init__ is not written yet")
elif lab.loaded(run):
    first, isolated, steps = run.calls
    lab.returns(first, (("M7", True, []), "Bay"), "a new Device has its tag, available=True, an empty history and branch Bay",
                "Set branch in the class body and tag, available and history in __init__.")
    lab.returns(isolated, True, "two devices keep separate histories",
                "Create history = [] inside __init__ so each device gets its own list.")
    if lab.untouched("Device.check_out") or lab.untouched("Device.return_device"):
        lab.todo("check_out and return_device are not written yet")
    else:
        want = [False, ("T", True, []), True, ("T", False, ["out"]), False, ("T", False, ["out"]),
                True, ("T", True, ["out", "in"]), False, ("T", True, ["out", "in"])]
        lab.returns(steps, want, "return, out, out, return, return gives False, True, False, True, False",
                    "Accept only a valid change. A rejected request returns False and changes nothing.")

lab.part("Part 3 · Replay the requests")
cases = [("the sample requests", REQUESTS)] + [(name, events) for name, events in TESTS.items()]
cases.append(("unknown tags and actions", [("M3", "out"), ("M1", "lend"), ("M1", "OUT")]))
run = lab.run(main=False, setup=SETUP,
              calls=["_desk(replay(%r))" % (events,) for _, events in cases] + ["_fresh()", "_input_kept()"])
if lab.untouched("replay"):
    lab.todo("replay is not written yet")
elif lab.loaded(run):
    for (label, events), call in zip(cases, run.calls):
        desk, rejected = replay(events)
        lab.returns(call, ({tag: (a, list(h)) for tag, (a, h) in desk.items()}, rejected),
                    "replay with " + label,
                    "Return (desk, rejected). The desk maps M1 and M2 to Device objects.")
    lab.returns(run.calls[-2], True, "a new replay leaves the first result unchanged",
                "Build a new desk dictionary with new Device objects inside replay.")
    lab.returns(run.calls[-1], True, "replay does not change its input list")

lab.part("Part 4 · Report and test")
desk, rejected = replay(REQUESTS)
prediction = lab.value("PREDICTION")
if isinstance(prediction, dict):
    for key, right in (("M1", desk["M1"]), ("M2", desk["M2"]), ("rejected", rejected)):
        value = prediction.get(key, Ellipsis)
        if lab.blank(value):
            lab.todo("PREDICTION for %s" % key)
        elif key == "rejected":
            lab.check(value == right, "PREDICTION for rejected: %s" % value,
                      "Walk through the seven requests one at a time.")
        else:
            ok = isinstance(value, tuple) and len(value) == 2 and value[0] == right[0] and list(value[1]) == right[1]
            lab.check(ok, "PREDICTION for %s: %s" % (key, value),
                      "Write (available, history). Rejected requests add nothing to history.")
full = lab.run()
if lab.loaded(full, "running your copy"):
    lines = [line.lower() for line in full.lines]
    if not lines:
        lab.todo("the sample report is not printed yet")
    else:
        m1 = [l for l in lines if "m1" in l]
        m2 = [l for l in lines if "m2" in l]
        lab.check(bool(m1) and "true" in m1[0] and "out" in m1[0] and "in" in m1[0].replace("m1", ""),
                  "the report shows M1 available with out then in")
        lab.check(bool(m2) and "false" in m2[0] and "out" in m2[0], "the report shows M2 out")
        lab.check(any("reject" in l and "4" in l for l in lines), "the report shows 4 rejections")
observed = lab.value("OBSERVED_REJECTED")
if isinstance(observed, dict):
    for name, events in TESTS.items():
        value = observed.get(name, Ellipsis)
        if lab.blank(value):
            lab.todo("OBSERVED_REJECTED for %s" % name)
        else:
            lab.check(value == replay(events)[1], "OBSERVED_REJECTED for %s: %s" % (name, value),
                      "Call replay with that list and read the rejected count it returns.")
lab.matches("IDLE_HISTORY_EMPTY", True, "True or False")
lab.matches("FIRST_RESULT_CHANGED", False, "True or False",
            "Each replay builds its own desk, so an earlier result keeps its devices.")

lab.part("Part 5 · Explain")
lab.text("SHARED_HISTORY_PROBLEM", "explain the shared-history problem", low=2, high=4)

lab.finish()
