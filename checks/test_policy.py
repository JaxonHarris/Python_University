from datetime import date, datetime, timedelta
from unittest import TestCase
from tools.assessment import ACTIVATION, CT, WEIGHTS, assess, letter, mastery, reschedule, weighted
from tools.course_calendar import BREAKS


class PolicyTests(TestCase):
    due = datetime(2026,12,18,23,59,tzinfo=CT)

    def test_period_boundaries(self):
        for delta, expected in [(0,95),(0.000001,90),(86400,90),(86400.000001,85),
                                (90000,85),(604800,65)]:
            stamp = self.due + timedelta(seconds=delta)
            self.assertEqual(assess(self.due, stamp, submitted=stamp, raw=95), ('graded',expected))
        later = self.due+timedelta(days=50)
        self.assertEqual(assess(self.due,later,submitted=later,raw=15)[1],0)

    def test_extension_and_activation(self):
        end = self.due + timedelta(days=4)
        self.assertEqual(assess(self.due,end,extension=end,submitted=end,raw=100)[1],100)
        self.assertEqual(assess(self.due,end,extension=end),('outstanding',None))
        self.assertEqual(assess(self.due,end),('overdue',0))
        self.assertEqual(assess(self.due,end,submitted=end),('ungraded',None))
        self.assertEqual(assess(self.due-timedelta(days=8),ACTIVATION,submitted=ACTIVATION,raw=90)[1],90)

    def test_dst_elapsed(self):
        for due,expected in [(datetime(2027,3,13,12,tzinfo=CT),95),(datetime(2027,11,6,12,tzinfo=CT),90)]:
            later=due+timedelta(days=1)
            self.assertEqual(assess(due,later,submitted=later,raw=100)[1],expected)

    def test_running_grade(self):
        self.assertEqual(sum(WEIGHTS.values()),100)
        self.assertEqual(weighted({'labs':[None]}),(None,0))
        self.assertEqual(weighted({'labs':[90,70,None],'quizzes':[50],'final':[None]}),(70,30))
        self.assertEqual(weighted({'homework':[100,0]}),(50,15))
        self.assertEqual([letter(x) for x in (100,93,92.99,87,83,80,70,60,59.9)],['A','A','A-','B+','B','B-','C','D','F'])
        for bad in (True,101,-1,float('nan')):
            with self.assertRaises(ValueError):letter(bad)

    def test_mastery(self):
        skills=['files','loops']
        history=[('loops',100,100),('files',84.9,79.9)]
        self.assertFalse(mastery(skills,history)[0])
        self.assertFalse(mastery(skills,history[:1])[0])
        history.append(('files',85,None))
        passed,raw,grades=mastery(skills,history)
        self.assertTrue(passed)
        self.assertEqual((raw['files'],grades['files']),(85,79.9))
        self.assertFalse(mastery(skills,history+[('files',80,None)])[0])

    def test_forward_only(self):
        original = [date(2026,12,d) for d in [23,24,28,29,30,31]]
        moved = reschedule(original,set(original[:2]),BREAKS)
        self.assertEqual([new.isoformat() for _,new in moved],
            ['2026-12-28','2026-12-29','2026-12-30','2026-12-31','2027-01-04','2027-01-05'])
        self.assertEqual(original,[old for old,_ in moved])
        with self.assertRaises(ValueError):reschedule(original*2,set(),BREAKS)
