import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INSTALLER = ROOT / "scripts" / "install_skill.py"


class InstallTests(unittest.TestCase):
    def test_project_install_contains_runtime_assets(self):
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            result = subprocess.run(
                [sys.executable, str(INSTALLER), "--project", str(project)],
                check=True, capture_output=True, text=True,
            )
            target = project / ".agents" / "skills" / "circle-design"
            self.assertIn("Installed circle-design", result.stdout)
            for item in (
                "SKILL.md",
                "references/anti-slop.md",
                "references/deep-index.md",
                "references/appendix-patterns.md",
                "references/domains/saas-dashboard.md",
                "references/stacks/react.md",
                "references/components/dialog.md",
                "playbooks/landing-page.md",
                "checklists/production.md",
                "prompts/critique-prompts.md",
                "scripts/generate_deep_dives.py",
                "templates/design-plan.md",
                "assets/catalog/libraries.jsonl",
                "scripts/query_catalog.py",
                "examples/platen/index.html",
            ):
                with self.subTest(item=item):
                    self.assertTrue((target / item).exists(), item)

    def test_existing_target_requires_force(self):
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / "circle-design"
            target.mkdir()
            first = subprocess.run(
                [sys.executable, str(INSTALLER), "--target", str(target)],
                capture_output=True, text=True,
            )
            self.assertNotEqual(first.returncode, 0)
            self.assertIn("Target already exists", first.stderr + first.stdout)
            second = subprocess.run(
                [sys.executable, str(INSTALLER), "--target", str(target), "--force"],
                check=True, capture_output=True, text=True,
            )
            self.assertIn("Installed circle-design", second.stdout)


if __name__ == "__main__":
    unittest.main()
