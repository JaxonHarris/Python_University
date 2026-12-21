"""Pure course-policy calculations. Callers supply synthetic or authorized inputs."""
from datetime import datetime, timedelta, timezone
from math import isfinite
from zoneinfo import ZoneInfo

UTC = timezone.utc
CT = ZoneInfo("America/Chicago")
ACTIVATION = datetime(2026, 12, 14, tzinfo=CT)
WEIGHTS = dict(homework=15, quizzes=10, labs=20, midterms=15, projects=15, final=15, capstone=10)
BANDS = [(93,'A'),(90,'A-'),(87,'B+'),(83,'B'),(80,'B-'),(70,'C'),(60,'D'),(0,'F')]


def score(value):
    if type(value) not in (int, float) or not isfinite(value) or not 0 <= value <= 100:
        raise ValueError('Expected a percentage between 0 and 100')
    return value


def instant(value):
    if not isinstance(value, datetime) or value.utcoffset() is None:
        raise ValueError('Provide an aware timestamp')
    return value.astimezone(UTC)


def assess(due, now, *, submitted=None, raw=None, extension=None):
    """A missing overdue item gets a provisional zero. Ungraded work stays separate."""
    deadline = max(instant(due), instant(ACTIVATION))
    if extension is not None:
        if instant(extension) < instant(due):
            raise ValueError('An extension cannot shorten a deadline')
        deadline = max(instant(extension), deadline)
    moment = instant(now)
    if submitted is None:
        if raw is not None:
            raise ValueError('No grade without submission')
        return ('overdue', 0) if moment > deadline else ('outstanding', None)
    when = instant(submitted)
    if when > moment:
        raise ValueError('Submission in the future')
    if raw is None:
        return 'ungraded', None
    diff = max(when - deadline, timedelta(0))
    periods, remainder = divmod(diff, timedelta(hours=24))
    deduction = min(30, 5 * (periods + bool(remainder)))
    return 'graded', max(0, score(raw) - deduction)


def weighted(categories):
    """Return a running mean and its represented weight. Omit only missing grades."""
    points = weight = 0
    for key, values in categories.items():
        if key not in WEIGHTS:
            raise ValueError(key)
        marks = [score(mark) for mark in values if mark is not None]
        if marks:
            points += WEIGHTS[key] * sum(marks) / len(marks)
            weight += WEIGHTS[key]
    return (points / weight if weight else None), weight


def letter(mark):
    value = score(mark)
    return next(label for minimum, label in BANDS if value >= minimum)


def mastery(required, attempts):
    """An attempt is (skill, raw, original adjusted grade or None) in time order."""
    latest, original = {}, {}
    for skill, raw, grade in attempts:
        latest[skill] = score(raw)
        if grade is not None:
            original.setdefault(skill, score(grade))
    ready = bool(required) and all(latest.get(s, -1) >= 85 for s in required)
    return ready, latest, original


def reschedule(slots, unavailable, holidays):
    """Shift missed sessions forward without modifying original dates or merging slots."""
    if list(slots) != sorted(set(slots)):
        raise ValueError('Expected unique ascending lesson dates')
    shifted = []
    for day in slots:
        if shifted:
            day = max(day, shifted[-1] + timedelta(days=1))
        while day.weekday() > 4 or day in holidays or day in unavailable:
            day += timedelta(days=1)
        shifted.append(day)
    return list(zip(slots, shifted))
