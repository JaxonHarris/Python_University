"""HW-012 · Room reservations · 30 minutes, open-book
Due Thu Jan 28, 2027 by 11:59 p.m. CT. Use fictional room labels only.
Submit one file as submissions/hw_012/hw_012.py.
"""


class Room:
    # TODO 1 (6 min) Save label and start with reserved set to False.
    def __init__(self, label):
        pass

    # TODO 2 (8 min) Accept a free room once and set reserved.
    # Return True on success or False without change on a repeat.
    def reserve(self):
        pass

    # TODO 3 (7 min) Release only a reserved room. Use the same
    # success convention. A failed release leaves the room free.
    def release(self):
        pass


# TODO 4 (9 min) Create Bay and Hill. Try reserving Bay twice,
# releasing it twice, then reserving Hill. Print each result and
# both states after each request. Check that only Hill ends reserved.
# In comments predict and explain what changes if Hill instead names
# the same object as Bay. Include one observation from a fresh run.
# Credit /20: setup 4, reserve 4, release 4, trace 5, reasoning 3.
