"""Exercise pinned instructor files in an isolated synthetic project."""

import ast
from hashlib import sha256
import json
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase
from tools.course_calendar import ROOT
from checks.private_material import needs_private_material


PINS = {
    "lessons/stage_03/circulation.py":
        "fe439a69e3a9da58449edbc4290c5556df0f6cbeb737840ff8e144f7736494f4",
    "lessons/stage_03/test_circulation.py":
        "89af469f473247d5bad9a636d3b26a251146f8ea1d45f6a2e8535d5564e5b0fa",
    "instructor/keys/stage_03_circulation.py":
        "0261cf7f29eadb522b124d4b3a56fa7694e67508682f36c6a34661e221d35177",
    "instructor/keys/stage_03_cases.py":
        "f095f8102970e826980506a3b1b0aac9b46055d2fa0f5b683867edb56a19aed0",
}


@needs_private_material
class ProjectChecks(TestCase):
    def setUp(self):
        from pathlib import Path
        contents = []
        for path, expected in PINS.items():
            raw = (ROOT / path).read_bytes()
            self.assertEqual(sha256(raw).hexdigest(), expected, path)
            contents.append(raw.decode())
        self.stub, tests, self.reference, suite = contents
        folder = TemporaryDirectory(dir=ROOT)
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name)
        self.service = self.base / "circulation.py"
        self.service.write_text(self.reference)
        (self.base / "test_circulation.py").write_text(tests)
        (self.base / "cases.py").write_text(suite)

    def launch(self, command, expected=0):
        result = subprocess.run(
            [sys.executable, "-B", "-I", "-S", "-c",
             "import sys; sys.path.insert(0,'.'); " + command],
            cwd=self.base, capture_output=True, text=True, timeout=8)
        self.assertEqual(result.returncode, expected, result.stderr)
        return result

    def test_starter(self):
        def signatures(source):
            return {node.name:ast.dump(node.args) for node in ast.parse(source).body
                    if isinstance(node, ast.FunctionDef)}
        model = signatures(self.reference)
        for name, signature in signatures(self.stub).items():
            self.assertEqual(model[name], signature)
        self.assertEqual(self.stub.count("raise NotImplementedError"), 4)
        self.assertEqual(self.launch("import circulation").stdout, "")

    def test_demo(self):
        command = "import runpy; runpy.run_module('circulation',run_name='__main__')"
        first = self.launch(command)
        self.assertEqual(first.stderr, "")
        self.assertEqual(first.stdout, self.launch(command).stdout)
        lines = first.stdout.splitlines()
        statuses = [200,200,409,403,200,409]
        self.assertEqual(lines[:6], [f"status {s}" for s in statuses])
        self.assertEqual(lines[6], "books [('BK-01', 1), ('BK-02', 1)]")
        self.assertEqual(lines[7], "history [('BK-01', 'lend'), ('BK-01', 'return')]")
        self.assertEqual([json.loads(row) for row in lines[8:]],
                         [dict(event="circulation", status=s,
                               level="INFO" if s==200 else "WARNING") for s in statuses])

    def test_contract_and_faults(self):
        command = "import unittest; unittest.main(module='cases', verbosity=2)"
        result = self.launch(command)
        self.assertIn("Ran 13 tests", result.stderr)
        for old, new, reason in [
            ('db.execute("BEGIN")','pass','test_rollback'),
            ('if key in data:', 'if False:', 'test_malformed'),
            ('role == "reader" and', 'False and', 'test_roles'),
            ('logging.ERROR', 'logging.WARNING','test_rollback'),
            ('available <= capacity', 'available <= capacity + 1', 'test_state'),
        ]:
            with self.subTest(reason=reason):
                self.assertIn(old, self.reference)
                self.service.write_text(self.reference.replace(old,new))
                report = self.launch(command, 1)
                self.assertIn("FAIL: "+reason, report.stderr)
                self.assertIn("Ran 13 tests", report.stderr)
