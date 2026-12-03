import json
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
import importlib.util
import io
from contextlib import redirect_stdout


SCRIPT = Path(__file__).resolve().parents[1] / "skills/project-lifecycle/scripts/plc.py"
DIAGNOSTICS = SCRIPT.with_name("diagnostics.py")


class DoctorTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def call(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args, "--root", str(self.root)],
            capture_output=True,
            text=True,
        )

    def diagnostics_module(self):
        scripts = str(SCRIPT.parent)
        if scripts not in sys.path:
            sys.path.insert(0, scripts)
        spec = importlib.util.spec_from_file_location(
            "diagnostics_under_test", DIAGNOSTICS
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def test_probe_distinguishes_missing_working_and_broken_executable(self):
        module = self.diagnostics_module()
        with patch.object(module.shutil, "which", return_value=None):
            self.assertEqual(module.probe_binary("graphify")["state"], "MISSING")
        result = subprocess.CompletedProcess(
            ["graphify", "--version"], 0, "graphify 0.9.126\n"
        )
        with (
            patch.object(module.shutil, "which", return_value="/tmp/graphify"),
            patch.object(module.subprocess, "run", return_value=result) as run,
        ):
            found = module.probe_binary("graphify")
        self.assertEqual(found["state"], "INVOKED")
        self.assertEqual(found["version"], "0.9.126")
        self.assertEqual(run.call_args.args[0], ["/tmp/graphify", "--version"])
        dev = subprocess.CompletedProcess(
            ["specify", "version"], 0, "CLI Version 1.4.8.dev0\nPython 3.11.18\n"
        )
        with (
            patch.object(module.shutil, "which", return_value="/tmp/specify"),
            patch.object(module.subprocess, "run", return_value=dev),
        ):
            self.assertEqual(module.probe_binary("spec-kit")["version"], "1.4.8.dev0")
        result = subprocess.CompletedProcess(["graphify", "--version"], 1, "")
        with (
            patch.object(module.shutil, "which", return_value="/tmp/graphify"),
            patch.object(module.subprocess, "run", return_value=result),
        ):
            broken = module.probe_binary("graphify")
        self.assertEqual(broken["state"], "FAILED")
        self.assertEqual(broken["exit_code"], 1)

    def test_probe_timeout_is_bounded_and_not_native(self):
        module = self.diagnostics_module()
        with (
            patch.object(module.shutil, "which", return_value="/tmp/specify"),
            patch.object(
                module.subprocess,
                "run",
                side_effect=subprocess.TimeoutExpired("specify", 5),
            ),
        ):
            result = module.probe_binary("spec-kit")
        self.assertEqual(result["state"], "TIMED_OUT")
        self.assertIsNone(result["version"])

    def test_doctor_exits_nonzero_for_broken_discovered_cli(self):
        self.assertEqual(
            self.call("install", "--host", "codex", "--scope", "project").returncode, 0
        )
        module = self.diagnostics_module()

        def broken(name):
            return {
                "state": "FAILED" if name == "graphify" else "MISSING",
                "version": None,
                "executable": "/tmp/graphify" if name == "graphify" else None,
                "exit_code": 1 if name == "graphify" else None,
            }

        output = io.StringIO()
        with (
            patch.object(module, "probe_binary", side_effect=broken),
            redirect_stdout(output),
        ):
            status = module.doctor(self.root, "codex", "project")
        self.assertEqual(status, 1)
        self.assertIn("graphify NOT_VERIFIED cli=FAILED", output.getvalue())
        self.assertIn("inspect or reinstall", output.getvalue())

    def test_version_reports_current_development_version(self):
        result = self.call("version")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("1.1.0-dev", result.stdout)

    def test_integrations_report_five_pinned_sources_without_native_claim(self):
        result = self.call("integrations")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(
            set(data), {"spec-kit", "superpowers", "graphify", "unslop", "ponytail"}
        )
        self.assertTrue(all(len(item["revision"]) == 40 for item in data.values()))
        self.assertTrue(all(item["status"] != "native" for item in data.values()))
        self.assertTrue(all(item["host_compatibility"] for item in data.values()))
        self.assertTrue(all(item["fallback"] for item in data.values()))
        self.assertTrue(all(item["update_policy"] for item in data.values()))
        self.assertTrue(
            all(
                isinstance(item.get("capabilities"), list) and item["capabilities"]
                for item in data.values()
            )
        )
        self.assertTrue(all(item.get("reason") for item in data.values()))

    def test_lock_rejects_missing_capabilities(self):
        module = self.diagnostics_module()
        data = json.loads(module.LOCK.read_text(encoding="utf-8"))
        del data["upstreams"]["graphify"]["capabilities"]
        altered = self.root / "upstreams.lock.json"
        altered.write_text(json.dumps(data), encoding="utf-8")
        with patch.object(module, "LOCK", altered):
            with self.assertRaisesRegex(ValueError, "capabilities: graphify"):
                module.lock()

    def test_lock_rejects_non_object_json(self):
        module = self.diagnostics_module()
        altered = self.root / "upstreams.lock.json"
        altered.write_text("[]", encoding="utf-8")
        with patch.object(module, "LOCK", altered):
            with self.assertRaisesRegex(ValueError, "Invalid upstream lock schema"):
                module.lock()

    def test_doctor_reports_missing_install_and_never_calls_it_verified(self):
        result = self.call("doctor", "--host", "codex", "--scope", "project")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("NOT_INSTALLED", result.stdout)
        self.assertIn("NOT_VERIFIED", result.stdout)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_doctor_after_install_is_still_not_host_smoke(self):
        result = self.call("install", "--host", "codex", "--scope", "project")
        self.assertEqual(result.returncode, 0, result.stderr)
        result = self.call("doctor", "--host", "codex", "--scope", "project")
        self.assertIn("FILES_OK", result.stdout)
        self.assertIn("NOT_VERIFIED", result.stdout)

    def test_doctor_rejects_unmanaged_file_inside_installation(self):
        self.assertEqual(
            self.call("install", "--host", "codex", "--scope", "project").returncode,
            0,
        )
        target = self.root / ".agents/skills/project-lifecycle"
        (target / "personal.txt").write_text("keep", encoding="utf-8")
        result = self.call("doctor", "--host", "codex", "--scope", "project")
        self.assertEqual(result.returncode, 1)
        self.assertIn("NOT_INSTALLED_OR_INVALID", result.stdout)
        self.assertNotIn("PLC FILES_OK", result.stdout)
        self.assertEqual((target / "personal.txt").read_text(encoding="utf-8"), "keep")

    def test_malformed_project_integration_state_has_controlled_error(self):
        path = self.root / ".plc/integrations.json"
        path.parent.mkdir()
        path.write_text('{"tools": {"graphify": "not-an-object"}}')
        result = self.call("integrations")
        self.assertEqual(result.returncode, 1)
        self.assertIn("ERROR:", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_non_object_project_integration_state_has_controlled_error(self):
        path = self.root / ".plc/integrations.json"
        path.parent.mkdir()
        path.write_text("[]", encoding="utf-8")
        result = self.call("integrations")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Invalid project integration state", result.stderr)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
