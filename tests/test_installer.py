import json
import io
import subprocess
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch
import importlib.util


SCRIPT = Path(__file__).resolve().parents[1] / "skills/project-lifecycle/scripts/plc.py"
INSTALLER = SCRIPT.with_name("installer.py")
ROOT_LICENSE = SCRIPT.parents[3] / "LICENSE"


class InstallerTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def run_cli(self, command, *extra, input_text=None):
        return subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                command,
                "--root",
                str(self.root),
                "--host",
                "codex",
                "--scope",
                "project",
                *extra,
            ],
            capture_output=True,
            text=True,
            input=input_text,
        )

    def test_dry_run_does_not_write(self):
        result = self.run_cli("install", "--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(list(self.root.iterdir()), [])
        self.assertIn("DRY RUN", result.stdout)
        self.assertIn(
            "DEPENDENCIES external=none; PLC core uses Python standard library only",
            result.stdout,
        )
        self.assertIn("WOULD_CREATE SKILL.md", result.stdout)
        self.assertIn("WOULD_CREATE references/governance.md", result.stdout)

    def test_dry_run_reports_conflict_without_changing_existing_skill(self):
        skill = self.root / ".agents/skills/project-lifecycle/SKILL.md"
        skill.parent.mkdir(parents=True)
        skill.write_text("private skill")
        result = self.run_cli("install", "--dry-run")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("CONFLICT", result.stdout)
        self.assertEqual(skill.read_text(), "private skill")
        self.assertEqual(list(skill.parent.iterdir()), [skill])

    def test_install_repeat_and_uninstall_preserve_other_skill(self):
        other = self.root / ".agents/skills/other/SKILL.md"
        other.parent.mkdir(parents=True)
        other.write_text("user content")
        self.assertEqual(self.run_cli("install").returncode, 0)
        self.assertEqual(self.run_cli("install").returncode, 0)
        skill = self.root / ".agents/skills/project-lifecycle/SKILL.md"
        self.assertTrue(skill.is_file())
        self.assertEqual(self.run_cli("uninstall").returncode, 0)
        self.assertFalse(skill.exists())
        self.assertEqual(other.read_text(), "user content")

    def test_installed_skill_contains_repository_license(self):
        self.assertEqual(self.run_cli("install").returncode, 0)
        target = self.root / ".agents/skills/project-lifecycle"
        self.assertEqual((target / "LICENSE").read_bytes(), ROOT_LICENSE.read_bytes())
        self.assertEqual(self.run_cli("uninstall").returncode, 0)
        self.assertFalse(target.exists())

    def test_conflicting_skill_is_preserved(self):
        skill = self.root / ".agents/skills/project-lifecycle/SKILL.md"
        skill.parent.mkdir(parents=True)
        skill.write_text("private skill")
        result = self.run_cli("install")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(skill.read_text(), "private skill")

    def test_modified_owned_file_survives_uninstall(self):
        self.assertEqual(self.run_cli("install").returncode, 0)
        skill = self.root / ".agents/skills/project-lifecycle/SKILL.md"
        skill.write_text("my edit")
        result = self.run_cli("uninstall")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(skill.read_text(), "my edit")

    def test_uninstall_preserves_file_changed_after_initial_verification(self):
        spec = importlib.util.spec_from_file_location("installer_under_test", INSTALLER)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.install(self.root, "codex", "project")
        target = self.root / ".agents/skills/project-lifecycle"
        original_verify_tree = module.verify_tree

        def concurrent_edit(path, inventory):
            original_verify_tree(path, inventory)
            (path / "SKILL.md").write_text("concurrent user edit")

        with patch.object(module, "verify_tree", side_effect=concurrent_edit):
            with self.assertRaises(ValueError):
                module.uninstall(self.root, "codex", "project")
        self.assertEqual((target / "SKILL.md").read_text(), "concurrent user edit")
        self.assertTrue((target / ".plc-install.json").is_file())

    def test_unknown_host_rejected_without_write(self):
        result = subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "install",
                "--root",
                str(self.root),
                "--host",
                "unknown",
                "--scope",
                "project",
            ],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_update_keeps_backup_and_uninstall_keeps_backup(self):
        self.assertEqual(self.run_cli("install").returncode, 0)
        target = self.root / ".agents/skills/project-lifecycle"
        inventory = target / ".plc-install.json"
        state = json.loads(inventory.read_text())
        state["version"] = "1.0.0"
        inventory.write_text(json.dumps(state))
        result = self.run_cli("update")
        self.assertEqual(result.returncode, 0, result.stderr)
        backup = target.with_name("project-lifecycle.backup")
        self.assertEqual(
            json.loads((backup / ".plc-install.json").read_text())["version"], "1.0.0"
        )
        self.assertEqual(self.run_cli("uninstall").returncode, 0)
        self.assertTrue(backup.is_dir())

    def test_uninstall_dry_run_lists_owned_files_without_removing(self):
        self.assertEqual(self.run_cli("install").returncode, 0)
        result = self.run_cli("uninstall", "--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(
            "DEPENDENCIES external=none; PLC core uses Python standard library only",
            result.stdout,
        )
        self.assertIn("WOULD_REMOVE SKILL.md", result.stdout)
        self.assertTrue(
            (self.root / ".agents/skills/project-lifecycle/SKILL.md").is_file()
        )

    def test_update_dry_run_reports_dependencies_without_writing(self):
        self.assertEqual(self.run_cli("install").returncode, 0)
        target = self.root / ".agents/skills/project-lifecycle"
        before = {
            path.relative_to(target).as_posix(): path.read_bytes()
            for path in target.rglob("*")
            if path.is_file()
        }
        result = self.run_cli("update", "--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(
            "DEPENDENCIES external=none; PLC core uses Python standard library only",
            result.stdout,
        )
        after = {
            path.relative_to(target).as_posix(): path.read_bytes()
            for path in target.rglob("*")
            if path.is_file()
        }
        self.assertEqual(after, before)
        self.assertFalse(target.with_name("project-lifecycle.backup").exists())

    def test_update_dry_run_reports_existing_backup_conflict(self):
        spec = importlib.util.spec_from_file_location("installer_under_test", INSTALLER)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.install(self.root, "codex", "project")
        target = self.root / ".agents/skills/project-lifecycle"
        backup = target.with_name("project-lifecycle.backup")
        backup.mkdir()
        before = {
            path.relative_to(target).as_posix(): path.read_bytes()
            for path in target.rglob("*")
            if path.is_file()
        }
        files = module.source_files()
        files["SKILL.md"] += b"\nchanged"
        output = io.StringIO()
        with patch.object(module, "source_files", return_value=files):
            with (
                redirect_stdout(output),
                self.assertRaisesRegex(ValueError, "Backup already exists"),
            ):
                module.update(self.root, "codex", "project", dry_run=True)
        self.assertIn("CONFLICT", output.getvalue())
        self.assertIn("BLOCKED", output.getvalue())
        self.assertIn("WOULD_REPLACE SKILL.md", output.getvalue())
        after = {
            path.relative_to(target).as_posix(): path.read_bytes()
            for path in target.rglob("*")
            if path.is_file()
        }
        self.assertEqual(after, before)
        self.assertEqual(list(backup.iterdir()), [])

    def test_update_dry_run_reports_unmanaged_file_conflict(self):
        self.assertEqual(self.run_cli("install").returncode, 0)
        target = self.root / ".agents/skills/project-lifecycle"
        private = target / "my-notes.txt"
        private.write_text("keep")
        result = self.run_cli("update", "--dry-run")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("CONFLICT", result.stdout)
        self.assertEqual(private.read_text(), "keep")
        self.assertFalse(target.with_name("project-lifecycle.backup").exists())

    def test_uninstall_dry_run_reports_unmanaged_file_conflict(self):
        self.assertEqual(self.run_cli("install").returncode, 0)
        target = self.root / ".agents/skills/project-lifecycle"
        private = target / "my-notes.txt"
        private.write_text("keep")
        result = self.run_cli("uninstall", "--dry-run")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("CONFLICT", result.stdout)
        self.assertEqual(private.read_text(), "keep")
        self.assertTrue((target / "SKILL.md").is_file())

    def test_inventory_traversal_cannot_delete_sibling(self):
        self.assertEqual(self.run_cli("install").returncode, 0)
        target = self.root / ".agents/skills/project-lifecycle"
        sibling = target.parent / "private.txt"
        sibling.write_text("keep")
        inventory = target / ".plc-install.json"
        state = json.loads(inventory.read_text())
        state["files"]["../private.txt"] = "0" * 64
        inventory.write_text(json.dumps(state))
        self.assertNotEqual(self.run_cli("uninstall").returncode, 0)
        self.assertEqual(sibling.read_text(), "keep")

    def test_update_restores_original_after_install_failure(self):
        spec = importlib.util.spec_from_file_location("installer_under_test", INSTALLER)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.install(self.root, "codex", "project")
        target = self.root / ".agents/skills/project-lifecycle"
        original = (target / "SKILL.md").read_bytes()
        with patch.object(
            module, "promote", side_effect=OSError("simulated promotion failure")
        ):
            with self.assertRaises(OSError):
                module.update(self.root, "codex", "project")
        self.assertEqual((target / "SKILL.md").read_bytes(), original)
        self.assertFalse(target.with_name("project-lifecycle.backup").exists())

    def test_uninstall_refuses_symlinked_subdirectory(self):
        self.assertEqual(self.run_cli("install").returncode, 0)
        target = self.root / ".agents/skills/project-lifecycle"
        external = self.root / "external"
        external.mkdir()
        original_dir = target / "templates"
        original_dir.rename(external / "templates")
        try:
            original_dir.symlink_to(external / "templates", target_is_directory=True)
        except (OSError, NotImplementedError):
            if sys.platform != "win32":
                self.skipTest("directory symlinks unavailable")
            created = subprocess.run(
                [
                    "cmd",
                    "/c",
                    "mklink",
                    "/J",
                    str(original_dir),
                    str(external / "templates"),
                ],
                capture_output=True,
                text=True,
            )
            if created.returncode:
                self.skipTest("directory symlinks and junctions unavailable")
            self.addCleanup(original_dir.rmdir)
        result = self.run_cli("uninstall")
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue((external / "templates/feature-spec.md").is_file())

    def test_update_refuses_unmanaged_file_without_moving_it(self):
        self.assertEqual(self.run_cli("install").returncode, 0)
        target = self.root / ".agents/skills/project-lifecycle"
        private = target / "my-notes.txt"
        private.write_text("keep")
        result = self.run_cli("update")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(private.read_text(), "keep")
        self.assertFalse(target.with_name("project-lifecycle.backup").exists())

    def test_uninstall_refuses_empty_unmanaged_directory_before_deleting(self):
        self.assertEqual(self.run_cli("install").returncode, 0)
        target = self.root / ".agents/skills/project-lifecycle"
        (target / "personal").mkdir()
        result = self.run_cli("uninstall")
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue((target / "SKILL.md").is_file())
        self.assertTrue((target / "personal").is_dir())

    def test_update_refuses_downgrade_and_preserves_install(self):
        self.assertEqual(self.run_cli("install").returncode, 0)
        target = self.root / ".agents/skills/project-lifecycle"
        inventory = target / ".plc-install.json"
        state = json.loads(inventory.read_text())
        state["version"] = "2.0.0"
        inventory.write_text(json.dumps(state))
        result = self.run_cli("update")
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue((target / "SKILL.md").is_file())
        self.assertFalse(target.with_name("project-lifecycle.backup").exists())

    def test_project_install_requires_existing_root(self):
        missing = self.root / "missing-project"
        result = subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "install",
                "--root",
                str(missing),
                "--host",
                "codex",
                "--scope",
                "project",
            ],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(missing.exists())

    def test_interrupted_update_restores_backup_on_next_update(self):
        self.assertEqual(self.run_cli("install").returncode, 0)
        target = self.root / ".agents/skills/project-lifecycle"
        backup = target.with_name("project-lifecycle.backup")
        original = (target / "SKILL.md").read_bytes()
        target.rename(
            backup
        )  # State after interruption between old rename and promotion.
        result = self.run_cli("update")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual((target / "SKILL.md").read_bytes(), original)
        self.assertFalse(backup.exists())

    def test_killed_update_restores_previous_installation(self):
        self.assertEqual(self.run_cli("install").returncode, 0)
        target = self.root / ".agents/skills/project-lifecycle"
        original = (target / "SKILL.md").read_bytes()
        marker = self.root / "promotion-started"
        code = """
import importlib.util, pathlib, sys, time
spec = importlib.util.spec_from_file_location('installer_under_test', sys.argv[1])
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
def pause(stage, target):
    pathlib.Path(sys.argv[3]).write_text('ready')
    time.sleep(30)
module.promote = pause
module.update(pathlib.Path(sys.argv[2]), 'codex', 'project')
"""
        child = subprocess.Popen(
            [sys.executable, "-c", code, str(INSTALLER), str(self.root), str(marker)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        try:
            deadline = time.monotonic() + 8
            while (
                not marker.exists()
                and child.poll() is None
                and time.monotonic() < deadline
            ):
                time.sleep(0.05)
            self.assertTrue(
                marker.exists(), f"update did not reach promotion: {child.poll()}"
            )
        finally:
            if child.poll() is None:
                child.kill()
            child.communicate(timeout=5)
        backup = target.with_name("project-lifecycle.backup")
        self.assertFalse(target.exists())
        self.assertTrue((backup / "SKILL.md").is_file())
        recovered = self.run_cli("update")
        self.assertNotEqual(recovered.returncode, 0)
        self.assertIn("recovered previous installation", recovered.stderr)
        self.assertEqual((target / "SKILL.md").read_bytes(), original)
        self.assertFalse(backup.exists())
        self.assertTrue(target.with_name("project-lifecycle.staging").is_dir())

    def test_stale_staging_directory_is_preserved(self):
        staging = self.root / ".agents/skills/project-lifecycle.staging"
        staging.mkdir(parents=True)
        (staging / "my-file.txt").write_text("keep")
        result = self.run_cli("install")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual((staging / "my-file.txt").read_text(), "keep")
        self.assertFalse(staging.with_name("project-lifecycle").exists())

    def test_install_refuses_interrupted_update_backup(self):
        self.assertEqual(self.run_cli("install").returncode, 0)
        target = self.root / ".agents/skills/project-lifecycle"
        backup = target.with_name("project-lifecycle.backup")
        target.rename(backup)
        result = self.run_cli("install")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(target.exists())
        self.assertTrue((backup / "SKILL.md").is_file())

    def test_interactive_install_decline_does_not_write(self):
        if sys.platform == "win32":
            self.root = Path(str(self.root).upper())
        result = self.run_cli("install", "--interactive", input_text="n\n")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(str(self.root.resolve()), result.stdout)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_interactive_install_accepts_explicit_yes(self):
        result = self.run_cli("install", "--interactive", input_text="yes\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(
            (self.root / ".agents/skills/project-lifecycle/SKILL.md").is_file()
        )


if __name__ == "__main__":
    unittest.main()
