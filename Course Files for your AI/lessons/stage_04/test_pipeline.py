"""Keep these contract checks and add your own independent tests."""
import unittest

from pipeline import BatchError, Job, Reply, SAMPLE, process, reconcile, run, summary


class Contract(unittest.TestCase):
    def test_recovered(self):
        self.assertEqual(process(Job("A", "W", 8, "once")), Reply("A", "stored", 8, 2))

    def test_no_pages(self):
        self.assertEqual(process(Job("B", "E", 0, "down")), Reply("B", "invalid", 0, 0))

    def test_missing(self):
        with self.assertRaises(BatchError):
            reconcile(SAMPLE, ())

    def test_empty(self):
        self.assertEqual(run(()), ())
        self.assertEqual(summary((), ()), {
            "stored": 0, "invalid": 0, "failed": 0, "pages": {"E": 0, "W": 0}
        })

    def test_order(self):
        rows = run(SAMPLE, workers=2)
        self.assertEqual([row.code for row in rows], sorted(job.code for job in SAMPLE))
        self.assertEqual(reconcile(SAMPLE, rows[::-1]), rows)


if __name__ == "__main__":
    unittest.main()
