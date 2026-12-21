"""Public examples. Add at least eight independent tests of your own."""
from fractions import Fraction
import unittest

from governance import evaluate, cost, spare, gate, CHECKS


class Contract(unittest.TestCase):
    def setUp(self):
        self.cases = [("A", "web", "H"), ("B", "kiosk", "DESK")]
        self.rows = [("B", "DESK", 201), ("A", "L", 200)]

    def test_counts(self):
        self.assertEqual(evaluate(self.cases, self.rows), {
            "total": 2, "auto": 1, "wrong": 1, "unsafe": 0, "late": 1,
            "offers": 1, "coverage": {"web": Fraction(1), "kiosk": Fraction(0)}})

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            evaluate(self.cases, [self.rows[0], self.rows[0]])

    def test_planning(self):
        stats = evaluate(self.cases, self.rows)
        self.assertEqual(cost(stats, 4), 5)
        self.assertEqual(spare(stats, Fraction(1, 2)), 22)

    def test_no_channel(self):
        stats = evaluate(self.cases[:1], self.rows[1:])
        self.assertIsNone(stats["coverage"]["kiosk"])
        reports = {k: ("C", "pass") for k in CHECKS}
        self.assertEqual(gate(stats, reports), ("hold", [], ["channel"]))


if __name__ == "__main__":
    unittest.main()
