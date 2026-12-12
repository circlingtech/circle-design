import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUERY = ROOT / "scripts" / "query_catalog.py"
CATALOG = ROOT / "assets" / "catalog" / "libraries.jsonl"
MANIFEST = ROOT / "assets" / "catalog" / "catalog-manifest.json"


class CatalogTests(unittest.TestCase):
    def test_has_more_than_1000_unique_entries(self):
        entries = [json.loads(line) for line in CATALOG.read_text(encoding="utf-8").splitlines() if line.strip()]
        self.assertGreaterEqual(len(entries), 1000)
        ids = [entry["id"] for entry in entries]
        self.assertEqual(len(ids), len(set(ids)))
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(len(entries), manifest["entry_count"])

    def test_query_returns_react_date_picker_candidates(self):
        result = subprocess.run(
            [sys.executable, str(QUERY), "--query", "date picker", "--stack", "react", "--limit", "5", "--json"],
            check=True, capture_output=True, text=True,
        )
        rows = json.loads(result.stdout)
        self.assertTrue(rows)
        self.assertLessEqual(len(rows), 5)
        self.assertTrue(all("react" in row["ecosystems"] for row in rows))
        self.assertTrue(any("date" in row["description"].lower() or "date-picker" in row["component_tags"] for row in rows))

    def test_component_facet_queries(self):
        for tag in ("data-table", "command-palette", "color-picker", "virtual-list", "toast"):
            with self.subTest(tag=tag):
                result = subprocess.run(
                    [sys.executable, str(QUERY), "--component", tag, "--limit", "1", "--json"],
                    check=True, capture_output=True, text=True,
                )
                self.assertTrue(json.loads(result.stdout), f"No results for {tag}")

    def test_stats_mentions_entry_count(self):
        result = subprocess.run([sys.executable, str(QUERY), "--stats"], check=True, capture_output=True, text=True)
        expected = json.loads(MANIFEST.read_text(encoding="utf-8"))["entry_count"]
        self.assertIn("Entries:", result.stdout)
        self.assertIn(str(expected), result.stdout)


if __name__ == "__main__":
    unittest.main()
