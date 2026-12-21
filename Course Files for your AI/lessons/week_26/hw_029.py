"""HW-029 · Receipt chain · 30 minutes, open-book
Due Mon Apr 12, 2027 by 11:59 p.m. CT.
Submit submissions/hw_029/hw_029.py with tests and a trace in comments.
Use synthetic nonempty string codes. Keep the base classes unchanged.
"""
import unittest


class Base:
    def render(self, code):
        return code


class Stamp(Base):
    def render(self, code):
        return "OK " + super().render(code)


class Frame(Base):
    def render(self, code):
        # TODO (6 min) Enclose the NEXT implementation's result in
        # square brackets. Delegate once. Never name the next class.
        raise NotImplementedError


class Desk(Frame, Stamp):
    pass


class Kiosk(Stamp, Frame):
    pass


class ReceiptTests(unittest.TestCase):
    # TODO (12 min) Desk().render("B7") must give "[OK B7]".
    # Predict Kiosk and Frame independently and test all three.
    # Add a second code that exposes an accidental hard-coded result.
    def test_pending(self):
        self.fail("Write your cases")


# TODO (12 min) In comments give the MRO of Desk and Kiosk and trace
# each render call. Explain why calling Base.render directly in Frame
# could pass a Frame-only test but break a combined class. State why
# a runtime-checkable protocol cannot prove the text is correct.

if __name__ == "__main__":
    unittest.main()
