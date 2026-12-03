import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/project-lifecycle/scripts/plc.py"


class PlcTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def call(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args, "--root", str(self.root)],
            capture_output=True,
            text=True,
        )

    def init(self):
        self.assertEqual(self.call("init").returncode, 0)

    def state(self):
        return json.loads((self.root / ".plc/state.json").read_text())

    def save(self, s):
        (self.root / ".plc/state.json").write_text(json.dumps(s))

    def test_scaffold_and_check(self):
        self.init()
        self.assertEqual(self.call("check").returncode, 0)
        self.assertTrue(
            all(g["verdict"] == "NOT_RUN" for g in self.state()["gates"].values())
        )

    def test_status_reports_project_without_changing_state(self):
        self.init()
        before = (self.root / ".plc/state.json").read_bytes()
        result = self.call("status")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Profile standard", result.stdout)
        self.assertIn("Gate G0 NOT_RUN", result.stdout)
        self.assertIn("Integration graphify unchecked smoke=NOT_RUN", result.stdout)
        self.assertEqual((self.root / ".plc/state.json").read_bytes(), before)

    def test_status_rejects_missing_project_state(self):
        result = self.call("status")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Cannot read PLC status", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_non_overwrite(self):
        self.init()
        p = self.root / "docs/project-brief.md"
        p.write_text("original")
        self.init()
        self.assertEqual(p.read_text(), "original")

    def test_no_native_fake(self):
        self.init()
        p = self.root / ".plc/integrations.json"
        m = json.loads(p.read_text())
        m["tools"]["graphify"]["status"] = "native"
        p.write_text(json.dumps(m))
        self.assertNotEqual(self.call("check").returncode, 0)

    def test_missing_evidence(self):
        self.init()
        s = self.state()
        s["gates"]["G5"]["verdict"] = "PASS"
        self.save(s)
        self.assertNotEqual(self.call("check").returncode, 0)

    def test_false_release(self):
        self.init()
        s = self.state()
        s["project_status"] = "released"
        self.save(s)
        self.assertNotEqual(self.call("check").returncode, 0)

    def test_invalid_json(self):
        self.init()
        (self.root / ".plc/state.json").write_text("{")
        self.assertNotEqual(self.call("check").returncode, 0)

    def test_na_requires_reason(self):
        self.init()
        s = self.state()
        s["gates"]["G2"]["verdict"] = "NA"
        self.save(s)
        self.assertNotEqual(self.call("check").returncode, 0)

    def test_pass_metadata(self):
        self.init()
        (self.root / "evidence.md").write_text("example")
        s = self.state()
        s["gates"]["G0"].update(
            verdict="PASS",
            evidence="evidence.md",
            commit="abcdef123",
            reviewer="example",
        )
        self.save(s)
        self.assertEqual(self.call("check").returncode, 0)

    def test_missing_scaffold(self):
        self.assertNotEqual(self.call("check").returncode, 0)

    def test_path_escape(self):
        self.init()
        s = self.state()
        s["gates"]["G0"].update(
            verdict="PASS",
            evidence="../outside.md",
            commit="abcdef123",
            reviewer="example",
        )
        self.save(s)
        self.assertNotEqual(self.call("check").returncode, 0)


if __name__ == "__main__":
    unittest.main()
