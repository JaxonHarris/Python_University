"""Instructor evidence. Copy beside the reference named pipeline.py."""
from multiprocessing import active_children
import unittest
from unittest.mock import patch
import pipeline as p
from test_pipeline import Contract


def silent(index, shard, output):
    return


def extra(index, shard, output):
    output.put((index, tuple(p.process(job) for job in shard)))
    output.put((index, ()))


def wrong(index, shard, output):
    output.put((index, ()))


def swapped(index, shard, output):
    output.put((1 - index, tuple(p.process(job) for job in shard)))


def nonzero(index, shard, output):
    output.put((index, tuple(p.process(job) for job in shard)))
    raise SystemExit(3)


class Evidence(unittest.TestCase):
    def test_boundaries(self):
        for n in [True, False, -1, 0, 501, "4", 4.0]:
            with patch.object(p, "archive", side_effect=AssertionError):
                self.assertEqual(p.process(p.Job("A", "W", n, "once")),
                                 p.Reply("A", "invalid", 0, 0))
        for n in [1, 500]:
            self.assertEqual(p.process(p.Job("A", "W", n, "ok")), p.Reply("A", "stored", n, 1))

    def test_attempts(self):
        for mode, count in (("ok", 1), ("once", 2), ("down", 2)):
            job = p.Job("A", "W", 1, mode)
            with patch.object(p, "archive", wraps=p.archive) as spy:
                result = p.process(job)
                self.assertEqual(spy.call_count, count)
                self.assertEqual([call.args[1] for call in spy.call_args_list],
                                 list(range(1, count + 1)))
                self.assertEqual(result.attempts, count)

    def test_unexpected(self):
        with patch.object(p, "archive", side_effect=LookupError):
            with self.assertRaises(LookupError):
                p.process(p.SAMPLE[0])

    def test_settings(self):
        for settings in [dict(workers=0), dict(workers=True), dict(workers=4),
                         dict(timeout=0), dict(timeout=61), dict(timeout=float("nan"))]:
            with self.assertRaises(ValueError):
                p.run((), **settings)

    def test_manifest(self):
        job = p.SAMPLE[0]
        for jobs in [(job, job), (job._replace(code=""),), (job._replace(mode="x"),),
                     (job._replace(branch="S"),), (job._replace(code=3),), (tuple(job),)]:
            with patch.object(p, "get_context", side_effect=AssertionError):
                with self.assertRaises(p.BatchError):
                    p.run(jobs)

    def test_forged(self):
        job = p.Job("K", "W", 1, "ok")
        row = p.Reply("K", "stored", 1, 1)
        for bad in [row._replace(pages=True), row._replace(attempts=True),
                    row._replace(code="X"), row._replace(attempts=2),
                    row._replace(status="failed"), row._replace(pages=2), tuple(row)]:
            with self.assertRaises(p.BatchError):
                p.summary((job,), (bad,))

    def test_duplicate(self):
        jobs = p.SAMPLE
        rows = tuple(map(p.process, jobs))
        with self.assertRaises(p.BatchError):
            p.reconcile(jobs, rows[:-1] + rows[:1])
        with self.assertRaises(p.BatchError):
            p.reconcile(jobs, rows + rows[:1])

    def test_independent(self):
        with patch.object(p, "process", side_effect=AssertionError), patch.object(
                p, "archive", side_effect=AssertionError):
            self.assertEqual(p.reconcile((p.SAMPLE[3],), (p.Reply("J02", "failed", 0, 2),)),
                             (p.Reply("J02", "failed", 0, 2),))

    def test_fanout(self):
        jobs = p.workload()
        one = p.run(jobs, 1)
        self.assertEqual(one, p.run(jobs, 3))
        self.assertEqual(p.summary(jobs, one),
                         {"stored": 500, "invalid": 250, "failed": 250,
                          "pages": {"E": 1000, "W": 1750}})
        self.assertFalse(active_children())

    def test_failures(self):
        for target in [silent, extra, wrong, nonzero]:
            with self.subTest(target=target.__name__), patch.object(p, "worker", target):
                with self.assertRaises(p.BatchError):
                    p.run(p.SAMPLE, 1, timeout=0.5 if target is silent else 8)
                self.assertFalse(active_children())

    def test_swap_and_recover(self):
        with patch.object(p, "worker", swapped):
            with self.assertRaises(p.BatchError):
                p.run(p.SAMPLE, 2)
        self.assertFalse(active_children())
        rows = p.run(p.SAMPLE, 2)
        self.assertEqual(p.summary(p.SAMPLE, rows),
                         {"stored": 3, "invalid": 1, "failed": 1, "pages": {"E": 12, "W": 12}})
        self.assertFalse(active_children())

    def test_fewer_jobs(self):
        self.assertEqual(p.run(p.SAMPLE[:1], 3), (p.Reply("J03", "stored", 12, 1),))


if __name__ == "__main__":
    unittest.main()
