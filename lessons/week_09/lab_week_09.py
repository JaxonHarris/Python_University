"""Device desk · Sat Feb 13, 2027 before quiz · open-book, 60–90 min
Submit submissions/lab_week_09/lab_week_09.py with your trace and
reasoning in comments. All tags are synthetic. Keep visitor data out.
"""
requests = [("M1", "in"), ("M1", "out"), ("M1", "out"),
            ("M2", "out"), ("M1", "in"), ("M2", "hold"), ("M9", "out")]


class Device:
    # TODO 1 (10 min) Give the class a shared branch name "Bay".
    # Each instance needs a tag, available=True and its own empty history.
    def __init__(self, tag):
        pass

    # TODO 2 (15–20 min) Borrow only if available, return only if out.
    # On acceptance change availability, append "out" or "in" to the
    # device history and return True. On rejection return False and
    # preserve every attribute and history entry.
    def check_out(self):
        pass

    def return_device(self):
        pass


def replay(events):
    # TODO 3 (20–30 min) Start a new desk on every call with a dictionary
    # mapping M1 and M2 to separate Device objects. Dispatch each pair
    # in order. Unknown tags or actions count as rejected with no changes.
    # Return (desk, rejected_count). Do not change the input list.
    pass


# TODO 4 (15–30 min) Call replay and print each tag, availability,
# history and the total rejections. Predict the sample before running.
# Check that M1 ends available and M2 stays out. Try no events, a
# repeated return, and a one-device checkout. Verify the idle history
# stays empty and a new replay cannot change the first result.
# Explain why putting history in the class body would break your checks.
# Credit /40: setup and isolation 8, transitions 10, routing and count 10,
# test evidence 8, explanation and clear synthetic report 4.
