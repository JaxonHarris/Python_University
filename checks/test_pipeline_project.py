"""Run reviewed synthetic fixtures in a fresh isolated practice directory."""
import ast
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase

from tools.course_calendar import ROOT
from checks.private_material import needs_private_material


PINS = {
    "lessons/stage_04/pipeline.py":
        "6d00f9885f7f4cf491df65038e901a15002e383a7a441e7b4da6d1c5d6d7056d",
    "lessons/stage_04/test_pipeline.py":
        "df44d35fc7a2a17d75fed8e55321453ff12d93667ca4bce65f0a68e28917c496",
    "instructor/keys/stage_04_pipeline.py":
        "20a6e705dda76107c30b7fd2450b04a66f1b27ec93719d4ca5bcc3edf9e2ba8f",
    "instructor/keys/stage_04_cases.py":
        "f610dbe065177de3d246e8a8f5e2fa5d2b20c3fc5ef282ff1db0628f3c38a1c1",
}


@needs_private_material
class PipelineChecks(TestCase):
    def setUp(self):
        self.exe = sys.executable if sys.version_info >= (3, 12) else os.environ.get("COURSE_PY312")
        if not self.exe:
            self.skipTest("Set COURSE_PY312 to Python 3.12")
        contents = []
        for path, expected in PINS.items():
            data = (ROOT / path).read_bytes()
            self.assertEqual(sha256(data).hexdigest(), expected, path)
            contents.append(data.decode())
        self.stub, public, self.reference, private = contents
        folder = TemporaryDirectory(dir=ROOT)
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name)
        self.service = self.base / "pipeline.py"
        self.service.write_text(self.reference)
        (self.base / "test_pipeline.py").write_text(public)
        (self.base / "cases.py").write_text(private)

    def launch(self, command, expected=0):
        result = subprocess.run(
            [self.exe, "-B", "-I", "-S", "-c",
             "import sys, os; sys.path.insert(0, os.getcwd()); " + command],
            cwd=self.base, capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, expected, result.stderr)
        self.assertNotIn("resource_tracker", result.stderr)
        return result

    def test_stub(self):
        def signatures(source):
            return {n.name: ast.dump(n.args) for n in ast.parse(source).body
                    if isinstance(n, ast.FunctionDef)}
        model = signatures(self.reference)
        for name, signature in signatures(self.stub).items():
            self.assertEqual(model[name], signature)
        self.assertEqual(self.stub.count("raise NotImplementedError"), 5)
        self.service.write_text(self.stub)
        self.assertEqual(self.launch("import pipeline").stdout, "")

    def test_process_contract(self):
        result = self.launch("import unittest; unittest.main(module='cases', verbosity=2)")
        self.assertIn("Ran 17 tests", result.stderr)
        self.assertTrue(result.stderr.rstrip().endswith("OK"))
        result = self.launch("import pipeline; pipeline.benchmark()")
        self.assertEqual([s.split()[0] for s in result.stdout.splitlines()], ["1", "3"])
        for line in result.stdout.splitlines():
            self.assertGreater(float(line.split()[4]), 0)
        demo = subprocess.run([self.exe, "-I", "-S", "-B", str(self.service)], cwd=self.base,
                              timeout=20, capture_output=True, text=True)
        self.assertEqual(demo.returncode, 0, demo.stderr)
        self.assertEqual(len(demo.stdout.splitlines()), 6)
        self.assertEqual(demo.stdout.splitlines()[-1],
                         "{'stored': 3, 'invalid': 1, 'failed': 1, 'pages': {'E': 12, 'W': 12}}")

    def test_fault_detection(self):
        for old, new, name in [
            ("except Busy:", "except Exception:", "test_unexpected"),
            ("type(row.pages) is not int", "False", "test_forged"),
            ("for attempt in (1, 2):", "for attempt in (1, 2, 3):", "test_attempts"),
            ("if child.exitcode != 0:", "if False:", "test_failures"),
        ]:
            with self.subTest(name=name):
                self.assertIn(old, self.reference)
                self.service.write_text(self.reference.replace(old, new))
                result = self.launch("import unittest; unittest.main(module='cases', "
                                     f"argv=['cases', 'Evidence.{name}'])", 1)
                self.assertIn("FAIL: " + name, result.stderr)
