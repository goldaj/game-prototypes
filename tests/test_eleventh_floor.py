"""Run Eleventh Floor's original offline suite in its own project context."""
from pathlib import Path
import subprocess
import sys
import unittest

GAME = Path(__file__).resolve().parents[1] / "eleventh-floor"


class EleventhFloorTests(unittest.TestCase):
    def test_isolated_game_suite(self):
        self.assertTrue((GAME / "main.py").is_file())
        completed = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", "test_*.py", "-v"],
            cwd=GAME,
            capture_output=True,
            text=True,
            timeout=120,
        )
        output = completed.stdout + completed.stderr
        self.assertEqual(completed.returncode, 0, output)
        self.assertIn("Ran 13 tests", output, output)


if __name__ == "__main__":
    unittest.main()
