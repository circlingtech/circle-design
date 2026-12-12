import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VALIDATOR = ROOT / "scripts" / "validate_skill.py"


class ValidatorTests(unittest.TestCase):
    def test_validator_passes(self):
        result = subprocess.run([sys.executable, str(VALIDATOR)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Validation passed", result.stdout)

    def test_contrast_math_is_conservative(self):
        namespace = {"__file__": str(VALIDATOR), "__name__": "validator_module"}
        code = compile(VALIDATOR.read_text(encoding="utf-8"), str(VALIDATOR), "exec")
        exec(code, namespace)
        ratio = namespace["contrast_ratio"]("oklch(0.98 0.005 250)", "oklch(0.52 0.18 250)")
        self.assertGreaterEqual(ratio, 4.5)


if __name__ == "__main__":
    unittest.main()
