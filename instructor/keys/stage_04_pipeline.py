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


def validate(jobs):
    seen = set()
    for job in jobs:
        if (not isinstance(job, Job) or type(job.code) is not str
                or not job.code or job.code in seen
                or job.branch not in ("E", "W") or job.mode not in ("ok", "once", "down")):
            raise BatchError("invalid manifest")
        seen.add(job.code)


def process(job: Job) -> Reply:
    if type(job.pages) is not int or not 1 <= job.pages <= 500:
        return Reply(job.code, "invalid", 0, 0)
    for attempt in (1, 2):
        try:
            pages = archive(job, attempt)
        except Busy:
            continue
        return Reply(job.code, "stored", pages, attempt)
    return Reply(job.code, "failed", 0, 2)


def reconcile(jobs, replies) -> tuple[Reply, ...]:
    validate(jobs)
    remaining = {job.code: job for job in jobs}
    checked = []
    for row in replies:
        if (not isinstance(row, Reply) or type(row.code) is not str
                or row.code not in remaining or type(row.pages) is not int
                or type(row.attempts) is not int or type(row.status) is not str):
            raise BatchError("bad reply")
        job = remaining.pop(row.code)
        if type(job.pages) is not int or not 1 <= job.pages <= 500:
            expected = ("invalid", 0, 0)
        elif job.mode == "down":
            expected = ("failed", 0, 2)
        else:
            expected = ("stored", job.pages, 2 if job.mode == "once" else 1)
        if row[1:] != expected:
            raise BatchError("outcome disagrees with manifest")
        checked.append(row)
    if remaining:
        raise BatchError("missing reply")
    return tuple(sorted(checked, key=lambda r: r.code))


def worker(index, shard, output):
    output.put((index, tuple(process(job) for job in shard)))


def run(jobs, workers=2, timeout=10.0) -> tuple[Reply, ...]:
    if (type(workers) is not int or not 1 <= workers <= 3
            or type(timeout) not in (float, int) or not 0 < timeout <= 60):
        raise ValueError("bad run settings")
    validate(jobs)
    if not jobs:
        return ()
    context = get_context("spawn")
    output = context.Queue()
    children = []
    shards = [jobs[i::workers] for i in range(min(workers, len(jobs)))]
    pending = set(range(len(shards)))
    rows = []
    deadline = monotonic() + timeout

    def left():
        delay = deadline - monotonic()
        if delay <= 0:
            raise BatchError("deadline expired")
        return delay

    try:
        for index, shard in enumerate(shards):
            child = context.Process(target=worker, args=(index, shard, output))
            child.start()
            children.append(child)
        while pending:
            try:
                packet = output.get(timeout=left())
            except Empty as exc:
                raise BatchError("missing envelope") from exc
            if type(packet) is not tuple or len(packet) != 2:
                raise BatchError("bad envelope")
            index, replies = packet
            if type(index) is not int or index not in pending or type(replies) is not tuple:
                raise BatchError("bad shard")
            pending.remove(index)
            rows.extend(reconcile(shards[index], replies))
        for child in children:
            child.join(left())
            if child.exitcode != 0:
                raise BatchError("worker exit")
        try:
            output.get_nowait()
        except Empty:
            return reconcile(jobs, rows)
        raise BatchError("extra envelope")
    finally:
        for child in children:
            if child.is_alive():
                child.terminate()
            child.join()
            child.close()
        output.close()
        output.join_thread()


def summary(jobs, replies) -> dict:
    rows = reconcile(jobs, replies)
    branches = {job.code: job.branch for job in jobs}
    result = {"stored": 0, "invalid": 0, "failed": 0, "pages": {"E": 0, "W": 0}}
    for row in rows:
        result[row.status] += 1
        result["pages"][branches[row.code]] += row.pages
    return result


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
