"""Run from the project root with python3 -B -m unittest discover -s checks."""
from datetime import date, datetime, timedelta, timezone
import re
import unittest
from tools.course_calendar import CAL, CT, read_schedule, render, utc


class CalendarTests(unittest.TestCase):
    def test_deployed_export(self):
        data = (CAL / "course.ics").read_bytes()
        self.assertTrue(all(len(line) <= 75 for line in data.split(b"\r\n")))
        self.assertNotIn(b"\n", data.replace(b"\r\n", b""))
        text = data.replace(b"\r\n ", b"").decode()
        stamp = re.search(r"DTSTAMP:(\d{8}T\d{6}Z)", text)[1]
        self.assertEqual(data, render(read_schedule(), datetime.strptime(stamp, "%Y%m%dT%H%M%SZ").replace(tzinfo=timezone.utc)))
        self.assertNotIn("HW-001", text)
        self.assertEqual(len(set(re.findall(r"UID:(.+)", text))), len(read_schedule()))

    def test_central_time(self):
        for date_string, expected in [("2026-12-24", "20261225T023000Z"), ("2027-03-12", "20270313T023000Z"), ("2027-03-15", "20270316T013000Z"), ("2027-06-01", "20270602T013000Z")]:
            self.assertEqual(utc(datetime.fromisoformat(date_string + "T20:30").replace(tzinfo=CT)), expected)

    def test_summer_breaks(self):
        from tools.course_calendar import BREAKS
        days = {"2027-05-31", "2027-06-18", "2027-06-19", "2027-07-05"}
        self.assertTrue({date.fromisoformat(d) for d in days} <= BREAKS)
        self.assertFalse(days.intersection(row["date"] for row in read_schedule()))

    def test_dates(self):
        rows = read_schedule()
        days = [date.fromisoformat(row['date']) for row in rows if row['type']=='class']
        self.assertEqual([d.day for d in days[:12]], [14,16,21,22,23,24,28,29,30,31,4,5])
        current = date(2026,12,17)
        self.assertEqual([r['id'] for r in rows if r['type']=='class'],
                         [f'class-L{n:03}' for n in range(1,len(days)+1)])
        self.assertGreaterEqual(days[-1],date(2027,2,19))
        self.assertEqual(days[-1],date(2027,7,20))
        while current <= days[-1]:
            expected = current >= date(2026,12,21) and current.weekday() < 5 and current.isoformat() not in {
                '2026-12-25','2027-01-01','2027-01-18','2027-02-15',
                '2027-05-31','2027-06-18','2027-07-05'}
            self.assertEqual(current in days, expected, current)
            current += timedelta(days=1)
        for i,day in enumerate(['2026-12-26','2027-01-02','2027-01-09','2027-01-16'],1):
            self.assertEqual([r['type'] for r in rows if r['date']==day], ['lab','quiz'])
            self.assertGreater(date.fromisoformat(day),days[i*3-1])

    def test_events(self):
        text = (CAL/'course.ics').read_bytes().replace(b'\r\n ', b'').decode()
        blocks = text.split('BEGIN:VEVENT\r\n')[1:]
        self.assertEqual(len(blocks),len(read_schedule()))
        for row, block in zip(read_schedule(), blocks):
            fields = dict(line.split(':',1) for line in block.split('END:VEVENT')[0].splitlines())
            if row['type'] in ('quiz','lab'):
                self.assertEqual(fields['DTSTART;VALUE=DATE'], row['date'].replace('-',''))
                self.assertEqual(fields['TRANSP'],'TRANSPARENT')
            else:
                def local(key):
                    return datetime.strptime(fields[key],'%Y%m%dT%H%M%SZ').replace(tzinfo=timezone.utc).astimezone(CT)
                self.assertEqual(local('DTSTART').date().isoformat(),row['date'])
                if row['type']=='class':
                    self.assertEqual(local('DTSTART').strftime('%H:%M'),'20:30')
                    self.assertEqual(local('DTEND')-local('DTSTART'),timedelta(minutes=30))
                else:
                    self.assertEqual(local('DTSTART').strftime('%H:%M'),'23:59')
