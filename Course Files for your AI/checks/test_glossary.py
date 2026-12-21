"""The course glossary the dashboard shows as tap-to-see definitions."""
import json
from pathlib import Path
import re
from unittest import TestCase

ROOT = Path(__file__).resolve().parents[1]


class Glossary(TestCase):
    def test_entries(self):
        entries = json.loads((ROOT/'lessons/src/glossary.json').read_text())
        self.assertGreater(len(entries), 100)
        seen = set()
        for e in entries:
            with self.subTest(term=e.get('term')):
                self.assertEqual(set(e), {'term','aliases','short','long','example','first_lesson','match'})
                self.assertTrue(e['short'] and e['long'] and e['example'])
                self.assertLessEqual(len(e['short'].split()), 20)
                self.assertRegex(e['first_lesson'], r'^L(0\d\d|1[0-4]\d)$')
                self.assertIn(e['match'], ('text','code'))
                self.assertNotRegex(re.sub(r'`[^`]*`','',e['long']), r'<[a-z]')
                for name in [e['term']]+e['aliases']:
                    self.assertNotIn(name.lower(), seen, 'used twice')
                    seen.add(name.lower())
