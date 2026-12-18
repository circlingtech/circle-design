import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class FullFlowTests(unittest.TestCase):
    def test_flow_file_exists_and_is_substantial(self):
        flow = ROOT / "references" / "full-flow.md"
        self.assertTrue(flow.exists())
        text = flow.read_text(encoding="utf-8")
        self.assertGreater(len(text.splitlines()), 60, "full flow should document every stage")

    def test_skill_marks_flow_as_mandatory(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("references/full-flow.md", skill)
        self.assertIn("full flow", skill.lower())
        self.assertIn("mandatory", skill.lower())

    def test_flow_wires_catalog_and_deep_dives(self):
        flow = (ROOT / "references" / "full-flow.md").read_text(encoding="utf-8")
        required = [
            "scripts/query_catalog.py",
            "references/deep-index.md",
            "references/domains/",
            "references/stacks/",
            "references/components/",
            "checklists/pre-flight.md",
            "prompts/handoff-prompts.md",
            "templates/design-plan.md",
        ]
        for token in required:
            with self.subTest(token=token):
                self.assertIn(token, flow)

    def test_flow_defines_gates_in_order(self):
        flow = (ROOT / "references" / "full-flow.md").read_text(encoding="utf-8")
        gates = re.findall(r"\| G(\d) \|", flow)
        self.assertEqual(gates, [str(i) for i in range(7)], "G0-G6 must appear in order")
        # Every gate row names an artifact column entry that is not empty.
        rows = [line for line in flow.splitlines() if re.match(r"\| G\d \|", line)]
        for row in rows:
            cells = [cell.strip() for cell in row.strip("|").split("|")]
            self.assertGreaterEqual(len(cells), 4)
            self.assertTrue(cells[3], f"gate row lacks a pass condition: {row}")

    def test_design_plan_forces_catalog_decision(self):
        plan = (ROOT / "templates" / "design-plan.md").read_text(encoding="utf-8")
        for token in ("Catalog query", "Shortlist", "Chosen", "query_catalog.py"):
            with self.subTest(token=token):
                self.assertIn(token, plan)

    def test_no_build_without_plan_gate_documented(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertRegex(skill, r"(?i)no build without|build must not start|before build")


if __name__ == "__main__":
    unittest.main()
