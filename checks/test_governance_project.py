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
    "lessons/stage_05/governance.py": "d086600cb94fe347c561073f9f86a5bd3c3f2b582c1bd35e5ec88b9f23ceaf68",
    "lessons/stage_05/test_governance.py": "4ef0aa550f41ea71816e99c3aabd4a84d47946117baf20b996114975c8b147ff",
    "instructor/keys/stage_05_governance.py": "8daa19884c6033838c6558a9eabde872fede5d70a35beec3aff67eb96f56d700",
    "instructor/keys/stage_05_cases.py": "4e15cd3ca072707ecf0fe61c8d3f75eddd8ca3dfc1021de0813d91ddd7b7ddf1"
}


@needs_private_material
class GovernanceChecks(TestCase):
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
        self.service = self.base / "governance.py"
        self.service.write_text(self.reference)
        (self.base / "test_governance.py").write_text(public)
        (self.base / "cases.py").write_text(private)

    def launch(self, command, expected=0):
        result = subprocess.run(
            [self.exe, "-B", "-I", "-S", "-c",
             "import sys, os; sys.path.insert(0, os.getcwd()); " + command],
            cwd=self.base, capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, expected, result.stderr)
        self.assertNotIn("resource_tracker", result.stderr)
        return result

    def test_starter(self):
        def contract(source):
            tree = ast.parse(source)
            return {n.name:ast.dump(n.args) for n in tree.body if isinstance(n,ast.FunctionDef)}
        for name, args in contract(self.stub).items():
            self.assertEqual(contract(self.reference)[name], args)
        self.assertEqual(self.stub.count("raise NotImplementedError"),4)
        self.assertEqual(self.stub.split("def evaluate")[0],self.reference.split("def index")[0])
        self.service.write_text(self.stub)
        self.assertEqual(self.launch("import governance").stdout,"")

    def test_replay(self):
        for module, count in [("test_governance",4),("cases",9)]:
            r = self.launch(f"import unittest; unittest.main(module='{module}', verbosity=2)")
            self.assertIn(f"Ran {count} tests",r.stderr)
            self.assertTrue(r.stderr.rstrip().endswith("OK"))
        result = self.launch("import runpy; runpy.run_module('governance',run_name='__main__')")
        self.assertEqual(len(result.stdout.splitlines()),11)
        self.assertIn("('stop', ['unsafe'], ['appeal', 'staff'])",result.stdout)

    def test_faults(self):
        for old, new, case in [
            ("elapsed > 200","elapsed >= 200","test_candidate"),
            ("weight * stats", "2 * stats","test_candidate"),
            ("version != \"C\"","False","test_challenge"),
            ("Fraction(1,4)", "Fraction(1,5)", "test_boundary"),
            ("6 * stats", "5 * stats","test_menu"),
        ]:
            with self.subTest(case=case, old=old):
                self.assertIn(old,self.reference)
                self.service.write_text(self.reference.replace(old,new))
                result = self.launch("import unittest; unittest.main(module='cases', "
                                     f"argv=['cases', 'Evidence.{case}'])",1)
                self.assertIn("FAIL: "+case,result.stderr)
