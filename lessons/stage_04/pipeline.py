"""Meridian archive batch. Run with Python 3.12 as a standalone file."""
from multiprocessing import get_context
from queue import Empty
from statistics import median
from time import monotonic, perf_counter
from typing import NamedTuple


class Job(NamedTuple):
    code: str
    branch: str
    pages: int
    mode: str


class Reply(NamedTuple):
    code: str
    status: str
    pages: int
    attempts: int


class Busy(Exception):
    """Only this simulated fault permits a retry."""


class BatchError(Exception):
    """An incomplete or inconsistent batch cannot be reported."""


SAMPLE = (
    Job("J03", "W", 12, "ok"),
    Job("J01", "E", 5, "once"),
    Job("J04", "W", 0, "ok"),
    Job("J02", "E", 8, "down"),
    Job("J05", "E", 7, "ok"),
)


def archive(job: Job, attempt: int) -> int:
    """Trusted simulation. The only effect is a return value or exception."""
    if job.mode == "down" or (job.mode == "once" and attempt == 1):
        raise Busy(job.code)
    return job.pages


def workload(size=1000):
    """Reproducible benchmark fixture with four equally frequent cases."""
    return tuple(Job(f"R{i:04d}", ("E", "W")[i % 2],
                     (4, 7, 0, 9)[i % 4], ("ok", "once", "ok", "down")[i % 4])
                 for i in range(size))


def process(job: Job) -> Reply:
    """TODO 1. Reject invalid pages before calling archive. Retry only Busy."""
    raise NotImplementedError


def reconcile(jobs, replies) -> tuple[Reply, ...]:
    """TODO 2. Check identities and outcomes independently. Sort by code."""
    raise NotImplementedError


def worker(index, shard, output):
    """TODO 3. Send one (index, tuple_of_replies) envelope."""
    raise NotImplementedError


def run(jobs, workers=2, timeout=10.0) -> tuple[Reply, ...]:
    """TODO 4. Validate, spawn, collect under one deadline and clean up."""
    raise NotImplementedError


def summary(jobs, replies) -> dict:
    """TODO 5. Reconcile first. Report counts and accepted pages by branch."""
    raise NotImplementedError


def benchmark():
    jobs = workload()
    baseline = reconcile(jobs, tuple(process(job) for job in jobs))
    for count in (1, 3):
        times = []
        for _ in range(3):
            start = perf_counter()
            result = run(jobs, workers=count)
            elapsed = perf_counter() - start
            if result != baseline:
                raise BatchError("output changed")
            times.append(elapsed)
        seconds = median(times)
        print(count, "workers", round(seconds, 4), "seconds",
              round(len(jobs) / seconds, 1), "records/s")


if __name__ == "__main__":
    result = run(SAMPLE)
    for row in result:
        print(row)
    print(summary(SAMPLE, result))
