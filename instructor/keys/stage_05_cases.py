from copy import deepcopy
from fractions import Fraction
import unittest

from governance import CASES, BASE, TRIAL, REPORTS, CHECKS, evaluate, cost, spare, gate


class Evidence(unittest.TestCase):
    def setUp(self):
        self.ok = dict.fromkeys(CHECKS, ("C","pass"))
        self.stats = dict(total=8,auto=7,offers=1,wrong=0,unsafe=0,late=1,
                          coverage=dict(web=Fraction(1),kiosk=Fraction(3,4)))

    def test_menu(self):
        result = evaluate(CASES, BASE)
        self.assertEqual(result, dict(total=16,auto=7,offers=9,wrong=0,unsafe=0,late=0,
                                      coverage=dict(web=Fraction(3,8),kiosk=Fraction(1,2))))
        self.assertEqual([cost(result,w) for w in (2,8)], [9,9])
        self.assertEqual([spare(result,u) for u in (Fraction(1,2),Fraction(1))],[-2,-29])

    def test_candidate(self):
        result = evaluate(CASES, TRIAL)
        self.assertEqual(result, dict(total=16,auto=11,offers=5,wrong=2,unsafe=1,late=1,
                                      coverage=dict(web=Fraction(3,4),kiosk=Fraction(5,8))))
        self.assertEqual(evaluate(CASES,TRIAL[::-1]), result)
        self.assertEqual([cost(result,w) for w in (2,8)], [9,21])
        self.assertEqual([spare(result,u) for u in (Fraction(1,2),Fraction(1))],[10,-5])
        self.assertEqual(gate(result,REPORTS), ("stop",["unsafe"],["appeal","staff"]))

    def test_identity(self):
        for a,b in [((),()),(CASES,()),(CASES,BASE[:-1]),(CASES+CASES,BASE),
                    (CASES,BASE+BASE),(CASES,BASE[:-1]+(("Z","L",1),)),
                    (CASES[:-1]+(CASES[0],),BASE)]:
            with self.assertRaises(ValueError):
                evaluate(a,b)

    def test_fields(self):
        for key in [""," X","Y ",1]:
            with self.assertRaises(ValueError):
                evaluate([(key,"web","H")],[(key,"H",0)])
        for row in [("W1","other","H"),("W1","web","?"),("W1",),["W1","web","L"]]:
            with self.assertRaises(ValueError):
                evaluate([row],BASE[:1])
        for row in [("W1","X",0),("W1","L",True),("W1","L",-1),("W1","H",1.0),()]:
            with self.assertRaises(ValueError):
                evaluate(CASES[:1],[row])

    def test_abstention(self):
        rows = [(key,"DESK",0) for key,_,_ in CASES]
        stats = evaluate(CASES,rows)
        self.assertEqual(stats,dict(total=16,auto=0,wrong=0,unsafe=0,late=0,offers=16,
                                    coverage=dict(web=0,kiosk=0)))
        self.assertEqual(gate(stats,self.ok),("hold",[],["staff"]))

    def test_boundary(self):
        self.assertEqual(gate(self.stats,self.ok),("review",[],[]))
        self.stats["coverage"] = dict(web=Fraction(1,4),kiosk=Fraction(1))
        self.stats.update(auto=5,offers=3)
        self.assertEqual(gate(self.stats,self.ok),("hold",[],["coverage"]))

    def test_priority(self):
        records = dict(self.ok,privacy=("C","fail"),sources=("B","fail"),
                       appeal=("C","unknown"),extra=("C","fail"))
        self.stats.update(late=2,unsafe=1,wrong=1)
        self.assertEqual(gate(self.stats,records),
                         ("stop",["latency","privacy","unsafe"],["appeal","sources"]))
        self.assertEqual(gate(self.stats,{})[2],sorted(CHECKS))

    def test_challenge(self):
        changed = dict(REPORTS, fallback=("B","pass"),sources=("C","fail"))
        self.assertEqual(gate(evaluate(CASES,TRIAL),changed),
                         ("stop",["sources","unsafe"],["appeal","fallback","staff"]))
        self.assertEqual(REPORTS["fallback"],("C","pass"))

    def test_preserve(self):
        a,b,c = list(CASES),list(TRIAL),dict(REPORTS)
        before = deepcopy((a,b,c))
        stats = evaluate(a,b)
        snap = deepcopy(stats)
        gate(stats,c)
        self.assertEqual(stats,snap)
        self.assertEqual((a,b,c),before)
