"""Tests for the pancakes entry in ~/workspace/make-fun-convert/pancakes/."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import main


class PancakesEntryTest(unittest.TestCase):
    def test_entry_shape(self):
        self.assertLessEqual(len(main.ENTRY), 200)
        self.assertNotIn("\n", main.ENTRY)
        self.assertTrue(main.ENTRY.endswith("."))
        self.assertEqual(main.validate(main.ENTRY), main.ENTRY)

    def test_recipe_details_present(self):
        for token in ("2 cups flour", "buttermilk", "rest 10 min", "bubbles pop"):
            self.assertIn(token, main.ENTRY)

    def test_program_writes_entry_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            result = subprocess.run(
                [sys.executable, str(Path(__file__).parent / "main.py")],
                capture_output=True, text=True, env=env, check=True,
            )
            self.assertEqual(result.stdout.strip(), main.ENTRY)
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written, main.ENTRY + "\n")


if __name__ == "__main__":
    unittest.main()
