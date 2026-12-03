import importlib.util
import tempfile
import unittest
from pathlib import Path


VALIDATOR = Path(__file__).resolve().parents[1] / "scripts/validate_repository.py"


class RepositoryValidationTest(unittest.TestCase):
    def module(self):
        spec = importlib.util.spec_from_file_location(
            "repository_validation", VALIDATOR
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def test_local_links_resolve_relative_to_source_and_ignore_web_urls(self):
        module = self.module()
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "docs").mkdir()
            (root / "target.md").write_text("# Target\n", encoding="utf-8")
            page = root / "docs/page.md"
            page.write_text(
                "[OK](../target.md#section) [Web](https://example.org/path)",
                encoding="utf-8",
            )
            self.assertEqual(module.markdown_link_errors(root, [page]), [])
            page.write_text("[Missing](../gone.md)", encoding="utf-8")
            self.assertEqual(len(module.markdown_link_errors(root, [page])), 1)

    def test_template_checker_rejects_empty_and_headingless_template(self):
        module = self.module()
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            templates = root / "skills/project-lifecycle/templates"
            templates.mkdir(parents=True)
            (templates / "status.md").write_text("", encoding="utf-8")
            self.assertTrue(module.template_errors(root))
            (templates / "status.md").write_text("# Status\n", encoding="utf-8")
            self.assertEqual(module.template_errors(root), [])


if __name__ == "__main__":
    unittest.main()
