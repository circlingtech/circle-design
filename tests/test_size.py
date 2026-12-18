import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXT_SUFFIXES = {".md", ".json", ".jsonl", ".py", ".html", ".css", ".yml", ".yaml", ".txt", ".gitignore"}
TEXT_NAMES = {"LICENSE"}


class SizeTests(unittest.TestCase):
    def test_skill_has_at_least_15000_lines(self):
        total = 0
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
                continue
            if path.suffix not in TEXT_SUFFIXES and path.name not in TEXT_NAMES:
                continue
            try:
                total += len(path.read_text(encoding="utf-8").splitlines())
            except UnicodeDecodeError:
                continue
        self.assertGreaterEqual(total, 15000, f"Only {total} substantive lines found")

    def test_deep_dive_library_exists(self):
        expected = [
            "references/deep-index.md",
            "references/appendix-patterns.md",
            "references/appendix-glossary.md",
            "references/appendix-anti-patterns.md",
            "references/appendix-questions.md",
            "references/domains/saas-dashboard.md",
            "references/stacks/react.md",
            "references/components/dialog.md",
            "playbooks/landing-page.md",
            "checklists/production.md",
            "prompts/critique-prompts.md",
        ]
        for item in expected:
            with self.subTest(item=item):
                self.assertTrue((ROOT / item).exists(), item)

    def test_generated_appendices_are_contextual(self):
        boilerplate = (
            "write one sentence explaining why this brief needs it",
            "name the information it fails to encode",
            "Record the evidence that this decision was made deliberately.",
            "What evidence would answer it?",
            "Dummy",
        )
        numbered = re.compile(r"^\d+\. ")
        specs = {
            "references/appendix-patterns.md": (540, 500),
            "references/appendix-anti-patterns.md": (540, 500),
            "references/appendix-questions.md": (540, 500),
            "references/appendix-glossary.md": (0, 300),
        }
        for item, (min_entries, min_unique) in specs.items():
            with self.subTest(item=item):
                text = (ROOT / item).read_text(encoding="utf-8")
                for phrase in boilerplate:
                    self.assertNotIn(phrase, text)
                lines = text.splitlines()
                entries = sum(1 for line in lines if numbered.match(line))
                self.assertGreaterEqual(entries, min_entries)
                unique = {
                    line.strip()
                    for line in lines
                    if line.strip() and not line.startswith("#") and not line.startswith("|")
                }
                self.assertGreaterEqual(len(unique), min_unique)


if __name__ == "__main__":
    unittest.main()
