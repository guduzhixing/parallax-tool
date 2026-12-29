"""Tests for the deterministic numeral-traceability gates.

Run with no dependencies:  python -m unittest discover -s tests -v
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from parallax_tool.verify import numerals_in, verify  # noqa: E402


class TestNumeralsIn(unittest.TestCase):
    def test_extracts_units(self):
        self.assertEqual(
            numerals_in("从 41% 升到 63%，共 12 个任务"),
            {"41%", "63%", "12个"},
        )


class TestVerify(unittest.TestCase):
    def test_traceable_numerals_pass(self):
        pack = "成功率从 41% 升到 63%，共 12 个任务。"
        script = "成功率从 41% 升到 63%，覆盖 12 个任务。"
        self.assertEqual(verify(script, pack), [])

    def test_inflated_figure_is_blocked(self):
        # The production incident this gate exists for: 250亿 -> 2500亿.
        pack = "该轮融资 250亿 美元。"
        script = "该轮融资高达 2500亿 美元。"
        issues = verify(script, pack)
        self.assertEqual(len(issues), 1)
        self.assertIn("2500亿", issues[0])

    def test_internal_id_is_blocked(self):
        issues = verify("据 T-123 记录，增长 41%。", "增长 41%。")
        self.assertTrue(any("T-123" in i for i in issues))

    def test_dates_and_section_numbers_are_exempt(self):
        self.assertEqual(verify("2026-12-28 第 3 节", ""), [])


if __name__ == "__main__":
    unittest.main()
