# INSTRUCTOR COPY · completed lab with model answers. Keep it private.
"""Device desk · Sat Feb 20, 2027 before quiz · open-book, 60–90 min
Submit submissions/lab_week_09/lab_week_09.py with your trace and
reasoning in the answer spaces. All tags are synthetic. Keep visitor data out.
"""
# HOW TO DO THIS LAB
#   1. Copy this file to submissions/lab_week_09/lab_week_09.py and
#      work only in that copy.
#   2. Do Parts 1 to 5 in order. Every place you type is marked TODO.
#      Answers go in the ANSWER spaces, which are ordinary Python values.
#   3. Check your work as often as you like. From the course folder run
#          python3 lessons/week_09/check_lab_week_09.py
#      It runs your copy and lists each part as done, fix or to do.
#   4. Submit when nothing is left to fix or to do.

requests = [("M1", "in"), ("M1", "out"), ("M1", "out"),
            ("M2", "out"), ("M1", "in"), ("M2", "hold"), ("M9", "out")]


# =====================================================================
# PARTS 1 AND 2 · THE DEVICE CLASS (25–30 min)


class Device:
    # YOUR CODE, Part 1 (10 min): give the class a shared branch
    # name "Bay". Each instance needs a tag, available=True and its own
    # empty history.
    branch = "Bay"

    def __init__(self, tag):
        self.tag = tag
        self.available = True
        self.history = []

    # YOUR CODE, Part 2 (15–20 min): borrow only if available,
    # return only if out. On acceptance change availability, append "out"
    # or "in" to the device history and return True. On rejection return
    # False and preserve every attribute and history entry.
    def check_out(self):
        if not self.available:
            return False
        self.available = False
        self.history.append("out")
        return True

    def return_device(self):
        if self.available:
            return False
        self.available = True
        self.history.append("in")
        return True


# =====================================================================
# PART 3 · REPLAY THE REQUESTS (20–30 min)


def replay(events):
    # YOUR CODE: start a new desk on every call with a dictionary
    # mapping M1 and M2 to separate Device objects. Dispatch each pair
    # in order. Unknown tags or actions count as rejected with no changes.
    # Return (desk, rejected_count). Do not change the input list.
    desk = {tag: Device(tag) for tag in ["M1", "M2"]}
    rejected = 0
    for tag, action in events:
        accepted = False
        if tag in desk:
            if action == "out":
                accepted = desk[tag].check_out()
            elif action == "in":
                accepted = desk[tag].return_device()
        if not accepted:
            rejected += 1
    return desk, rejected


# =====================================================================
# PART 4 · REPORT AND TEST (15–30 min)
# ANSWER: predict the sample BEFORE running. Give each device as
# (available, history), for example (False, ["out"]).

PREDICTION = {
    "M1": (True, ["out", "in"]),
    "M2": (False, ["out"]),
    "rejected": 4,
}

# YOUR CODE: call replay(requests) and print each tag, its
# availability and its history on one line, then the total rejections,
# for example
#   M1 True ['out', 'in']
#   Rejected 4
desk, rejected = replay(requests)
for tag, device in desk.items():
    print(tag, device.available, device.history)
print("Rejected", rejected)


# Now call replay with each list below and record the rejected count.
#   "no events"            []
#   "repeated return"      [("M1", "out"), ("M1", "in"), ("M1", "in")]
#   "one-device checkout"  [("M2", "out")]
# ANSWER: replace each ... with the rejected count you observed.
OBSERVED_REJECTED = {
    "no events": 0,
    "repeated return": 1,
    "one-device checkout": 0,
}
IDLE_HISTORY_EMPTY = True   # after the one-device checkout, is M1's history empty? True or False
FIRST_RESULT_CHANGED = False   # does a second replay change the first result's devices? True or False


# =====================================================================
# PART 5 · EXPLAIN (5–10 min)
# ANSWER: why would putting history = [] in the class body (shared
# by every Device) break your checks? 2 to 4 sentences.

SHARED_HISTORY_PROBLEM = """
A list in the class body is created once and shared by every Device, so
appending "out" for M2 would also appear in M1's history. The idle-history
check would fail because M1 would show entries it never made. Worse, the
list would survive between replays, so a second replay would change the
first result's histories too.
"""


# Credit /40: setup and isolation 8, transitions 10, routing and count 10,
# test evidence 8, explanation and clear synthetic report 4.
