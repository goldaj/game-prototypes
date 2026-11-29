"""Run Idle Clicker's original offline suite from its own project context."""
from pathlib import Path
import re
import subprocess
import sys
import unittest

GAME = Path(__file__).resolve().parents[1] / "idle-clicker"


class IdleClickerTests(unittest.TestCase):
    def test_isolated_game_suite(self):
        self.assertTrue((GAME / "idle_clicker_v6_6_4.py").is_file())
        completed = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", "test_*.py", "-v"],
            cwd=GAME,
            capture_output=True,
            text=True,
            timeout=120,
        )
        output = completed.stdout + completed.stderr
        self.assertEqual(completed.returncode, 0, output)
        match = re.search(r"Ran (\d+) tests?", output)
        self.assertIsNotNone(match, output)
        self.assertGreaterEqual(int(match.group(1)), 15, output)


if __name__ == "__main__":
    unittest.main()
