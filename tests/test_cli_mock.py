"""Smoke test: the offline mock episode runs with no key and no config."""
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from parallax_tool.cli import main  # noqa: E402
from parallax_tool.config import ConfigError, load_config  # noqa: E402


class TestMockRun(unittest.TestCase):
    def test_mock_writes_episode(self):
        cwd = os.getcwd()
        with tempfile.TemporaryDirectory() as tmp:
            os.chdir(tmp)
            try:
                self.assertEqual(main(["run", "--mock", "--date", "2026-12-28"]), 0)
                out = Path(tmp) / "output" / "2026-12-28"
                for name in ("script.md", "index.html", "plan.json", "review.md"):
                    self.assertTrue((out / name).exists(), name)
            finally:
                os.chdir(cwd)

    def test_missing_config_path_is_an_error(self):
        with self.assertRaises(ConfigError):
            load_config("/nonexistent/parallax.json")


if __name__ == "__main__":
    unittest.main()
