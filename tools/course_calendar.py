"""Build an offline calendar from the course CSV. No calendar service access."""
import csv
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
import re
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
CAL = ROOT / "calendar"
CT = ZoneInfo("America/Chicago")
BREAKS = {date.fromisoformat(d) for d in
          ("2026-12-25", "2027-01-01", "2027-01-18", "2027-02-15",
           "2027-05-31", "2027-06-18", "2027-06-19", "2027-07-05")}
# Weekend make-up classes the student asked for (missed slots shift forward).
# None are scheduled: L003 moved to Mon Dec 21, 2026 instead of Sat Dec 19.
MAKEUPS = set()


def read_schedule():
    with (CAL / "CALENDAR.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    previous = date.min
    ids = set()
    class_dates = set()
    for row in rows:
        day = date.fromisoformat(row["date"])
        kind = row["type"]
        if day < previous or day in BREAKS or day.weekday() == 6 or day.strftime("%A") != row["day"]:
            raise ValueError(row)
        if kind in ("lab", "quiz") and day.weekday() != 5:
            raise ValueError(row)
        if kind == "class" and ((day.weekday() >= 5 and day not in MAKEUPS) or row["workload"] != "30 min"):
            raise ValueError(row)
        if kind not in ("class", "homework", "lab", "quiz"):
            raise ValueError(row)
        match = re.match(r"(L\d+|HW-\d+|Week \d+)", row["item"])
        ident = kind + "-" + (match[1].replace(" ", "-") if match else row["date"])
        if ident in ids or (kind == "class" and day in class_dates):
            raise ValueError(ident)
        if kind == "class":
            class_dates.add(day)
        ids.add(ident)
        row["id"] = ident
        previous = day
    return rows


def escape(value):
    return value.replace("\\", "\\\\").replace("\n", "\\n").replace(",", "\\,").replace(";", "\\;")


def fold(line):
    physical = bytearray()
    for char in line:
        data = char.encode()
        if len(physical) + len(data) > 75:
            yield bytes(physical)
            physical = bytearray(b" ")
        physical.extend(data)
    yield bytes(physical)


def utc(moment):
    return moment.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def render(rows, stamp):
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Python University//Course//EN",
             "CALSCALE:GREGORIAN", "X-WR-CALNAME:Python University"]
    for row in rows:
        day = date.fromisoformat(row["date"])
        kind = row["type"]
        title = row["item"]
        tentative = "placeholder" in title.lower()
        notes = row["notes"]
        if row["id"] == "class-L001":
            notes = "Historical class. No homework reminder."
        lines.extend(["BEGIN:VEVENT", "UID:pyu-" + row["id"] + "@python-university",
                      "DTSTAMP:" + utc(stamp)])
        if kind in ("class", "homework"):
            start = datetime.combine(day, time(20, 30) if kind == "class" else time(23, 59), CT)
            lines.append("DTSTART:" + utc(start))
            if kind == "class":
                lines.append("DTEND:" + utc(start + timedelta(minutes=30)))
            else:
                title = "Due — " + title
        else:
            lines.extend(["DTSTART;VALUE=DATE:" + day.strftime("%Y%m%d"),
                          "DTEND;VALUE=DATE:" + (day + timedelta(days=1)).strftime("%Y%m%d")])
            if kind == "quiz":
                title += " (after lab)"
        lines.extend(["SUMMARY:" + escape(title),
                      "DESCRIPTION:" + escape(row["workload"] + ". " + notes),
                      "TRANSP:" + ("OPAQUE" if kind == "class" and not tentative else "TRANSPARENT"),
                      "STATUS:" + ("TENTATIVE" if tentative else "CONFIRMED"), "END:VEVENT"])
    lines.append("END:VCALENDAR")
    return b"".join(piece + b"\r\n" for line in lines for piece in fold(line))


if __name__ == "__main__":
    rows = read_schedule()
    content = render(rows, datetime.now(timezone.utc))
    path = CAL / "course.ics"
    tmp = CAL / "course.ics.new"
    with tmp.open("xb") as out:
        out.write(content)
    if tmp.read_bytes() != content or content.count(b"BEGIN:VEVENT") != len(rows):
        raise ValueError("Calendar write failed")
    tmp.replace(path)
    print(len(rows), "events exported")
