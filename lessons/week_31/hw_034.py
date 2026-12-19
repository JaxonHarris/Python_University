"""HW-034 · Room display policy · 30 minutes, open-book
Due Fri Apr 30, 2027 by 11:59 p.m. CT.
Submit submissions/hw_034/hw_034.py with tests and notes in comments.

A study room has seats and bookings. The desk needs one of three labels.
Use synthetic values only. No printing or reading inside the rule.
"""
import unittest


def room(seats, booked):
    # TODO (12 min) Require exact integers, 0 <= booked <= seats.
    # Raise ValueError otherwise. Return "closed" for zero seats, "full"
    # for positive capacity with no vacancies and "space" otherwise.
    # Example with 4 seats and 3 bookings gives "space".
    raise NotImplementedError


class RoomTests(unittest.TestCase):
    # TODO (13 min) Check each label, overbooking and a Boolean count.
    def test_boundary(self):
        self.fail("Write your own assertions")


# TODO (5 min) Explain where a change to the sign language belongs and why.
if __name__ == "__main__":
    unittest.main()
