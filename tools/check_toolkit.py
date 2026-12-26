"""Cross-check the nine Python entrypoints and Idle Clicker without running a game."""
from dataclasses import asdict
import importlib.util
import tempfile
from types import ModuleType
from unittest.mock import patch

from tools import validate_source as native

import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

PIN = "523e0e49f1f8b31658f267d4bbf9733318e4a02c"
ROOT = Path(__file__).resolve().parents[1]
TOOLKIT = os.environ.get("AGENT_TOOLKIT_DIR")


def blob(path):
    return subprocess.check_output(
        ["git", "--no-replace-objects", "-C", TOOLKIT, "cat-file", "blob", PIN + ":" + path],
        env={**os.environ, "GIT_ALLOW_PROTOCOL": "", "GIT_NO_LAZY_FETCH": "1"},
    )


def entry(capability, path):
    catalog = json.loads(blob("catalog/capabilities.json"))
    if not any(item["id"] == capability and item["status"] == "available"
               and path in item["entrypoints"] for item in catalog["capabilities"]):
        raise ValueError(f"Missing pinned entry: {capability}")
    return blob(path)


def module(capability, path):
    result = ModuleType("pinned_" + Path(path).stem)
    with patch.dict(sys.modules, {result.__name__: result}):
        exec(compile(entry(capability, path), path, "exec"), result.__dict__)
    return result


@unittest.skipUnless(TOOLKIT, "local toolkit needed")
class PrototypeParity(unittest.TestCase):
    def test_syntax(self):
        checker = module("python-game-source-qa", "tools/game-development/source-qa/validate_source.py")
        self.assertEqual(native.validate(), [])
        self.assertEqual(checker.validate(ROOT, list(native.ENTRYPOINTS)), [])
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "broken.py").write_text("if :", encoding="utf-8")
            files = ["absent.py", "broken.py"]
            with patch.multiple(native, ROOT=root, ENTRYPOINTS=files):
                expected = native.validate()
            self.assertEqual(len(expected), 2)
            self.assertEqual(checker.validate(root, files), expected)

    def test_idle_economy(self):
        shared = module("game-balance-tooling", "tools/game-development/balancing/idle_economy.py")
        spec = importlib.util.spec_from_file_location("idle_local", ROOT / "idle-clicker/idle_economy.py")
        local = importlib.util.module_from_spec(spec)
        with patch.dict(sys.modules, {spec.name: local}):
            spec.loader.exec_module(local)
        for args in [(10, 1.15, 0), (10, 1.15, 2), (3, 1, 7), (10, .9, 1), (10, 2, -1)]:
            self.assertEqual(local.cost_of_next(*args), shared.cost_of_next(*args))
        for gold, cps in [(0, 0), (20, 2), (100, 4), (1, 0)]:
            args = ([("one", 10, 1.15, 1), ("two", 50, 1.2, 6)], {"one": 1}, gold, cps)
            old, new = local.recommend_purchase(*args), shared.recommend_purchase(*args)
            self.assertEqual(asdict(old), asdict(new))
            self.assertEqual(local.describe_advice(old), shared.describe_advice(new))
        for args in [(10, 1.15, 0, 100, 100), (1, 1, 0, 100, 3),
                     (10, 1.2, 3, 0, 10), (10, 1.15, 2, 200, 100)]:
            self.assertEqual(asdict(local.plan_bulk_purchase(*args)), asdict(shared.plan_bulk_purchase(*args)))


if __name__ == "__main__":
    if not TOOLKIT:
        sys.exit("Set AGENT_TOOLKIT_DIR to a trusted local clone")
    unittest.main(verbosity=2)
