import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / 'skills/project-lifecycle/scripts/plc.py'


class DoctorTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def call(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *args, '--root', str(self.root)],
                              capture_output=True, text=True)

    def test_version_reports_current_development_version(self):
        result = self.call('version')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('1.1.0-dev', result.stdout)

    def test_integrations_report_five_pinned_sources_without_native_claim(self):
        result = self.call('integrations')
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(set(data), {'spec-kit', 'superpowers', 'graphify', 'unslop', 'ponytail'})
        self.assertTrue(all(len(item['revision']) == 40 for item in data.values()))
        self.assertTrue(all(item['status'] != 'native' for item in data.values()))
        self.assertTrue(all(item['host_compatibility'] for item in data.values()))
        self.assertTrue(all(item['fallback'] for item in data.values()))
        self.assertTrue(all(item['update_policy'] for item in data.values()))

    def test_doctor_reports_missing_install_and_never_calls_it_verified(self):
        result = self.call('doctor', '--host', 'codex', '--scope', 'project')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('NOT_INSTALLED', result.stdout)
        self.assertIn('NOT_VERIFIED', result.stdout)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_doctor_after_install_is_still_not_host_smoke(self):
        result = self.call('install', '--host', 'codex', '--scope', 'project')
        self.assertEqual(result.returncode, 0, result.stderr)
        result = self.call('doctor', '--host', 'codex', '--scope', 'project')
        self.assertIn('FILES_OK', result.stdout)
        self.assertIn('NOT_VERIFIED', result.stdout)

    def test_malformed_project_integration_state_has_controlled_error(self):
        path = self.root / '.plc/integrations.json'
        path.parent.mkdir()
        path.write_text('{"tools": {"graphify": "not-an-object"}}')
        result = self.call('integrations')
        self.assertEqual(result.returncode, 1)
        self.assertIn('ERROR:', result.stderr)
        self.assertNotIn('Traceback', result.stderr)


if __name__ == '__main__':
    unittest.main()
