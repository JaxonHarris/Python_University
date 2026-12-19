import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile
from tools import release
from checks.private_material import needs_private_material


@needs_private_material
class ReleaseTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=release.ROOT)
        self.addCleanup(temp.cleanup)
        self.out=Path(temp.name)
        where=patch.object(release,'OUT',self.out)
        where.start()
        self.addCleanup(where.stop)

    def test_inline_regex_and_real_link(self):
        files={'dashboard/course.js':b'const COURSE = {"rows":[]};',
               'guide.md':b'`[EW]([0-9]+)` [self](guide.md)'}
        release.links(files)
        files['guide.md']+=b' [`missing`](gone.md)'
        with self.assertRaisesRegex(ValueError,'gone.md'):
            release.links(files)

    def test_student_package(self):
        path=release.build('student','synthetic')
        files=release.check(path.read_bytes(),'student')
        self.assertEqual(set(files),release.PUBLIC)
        for name,body in files.items():
            self.assertNotIn(name.split('/')[0],['instructor','archive','releases','submissions','data','checks','tools'])
            self.assertNotRegex(name.lower(),r'keys|answers|gradebook|student_progress|\.zip$')
            self.assertNotRegex(body.decode().lower(),r'jaxon|instructor/|submitted and passed|student_progress.json|gradebook.md|reference solution \(instructor')
        self.assertNotIn(b"class-L001",files['dashboard/record.js'])
        with self.assertRaises(ValueError):release.restore(path)

    def test_private_roundtrip(self):
        path=release.build('private','synthetic')
        expected=release.payload('private')
        self.assertIn('instructor/keys/week_03_keys.md',expected)
        folder=release.restore(path)
        for name,body in expected.items():self.assertEqual((folder/name).read_bytes(),body)
        self.assertNotEqual(folder,release.restore(path))
        self.assertEqual(release.payload('private'),expected)
        with self.assertRaises(FileExistsError):release.build('private','synthetic')
        path.write_bytes(path.read_bytes()+b'bad')
        with self.assertRaises(ValueError):release.restore(path)

    def test_reject_unlisted_and_tampered_entries(self):
        for extra in ['../escape.py','instructor/keys/week_01_keys.md','/tmp/x','START_HERE.md']:
            payload=io.BytesIO()
            with ZipFile(payload,'w') as package:
                package.writestr(extra,'unexpected')
                package.writestr(release.MANIFEST,json.dumps(dict(format=1,kind='student',files={extra:'wrong'})))
            with self.assertRaises(ValueError):release.check(payload.getvalue(),'student')
