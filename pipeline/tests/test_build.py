import importlib.util
import sys
import unittest
from pathlib import Path

HAS_DEPS = all(importlib.util.find_spec(m) for m in ("pandas", "requests"))
if HAS_DEPS:  # The provincial workflow runs these tests without pip install; skip there.
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import build


@unittest.skipUnless(HAS_DEPS, "needs pipeline/requirements.txt")
class TwelveMonthChange(unittest.TestCase):
    def test_latest_month_against_a_year_earlier(self):
        change, month = build.twelve_month_change({"2025-09": 100.0, "2025-10": 100.0, "2026-09": 110.0, "2026-10": 120.0})
        self.assertEqual(month, "2026-10")
        self.assertAlmostEqual(change, 0.2)

    def test_a_skipped_month_falls_back_to_the_latest_one_that_has_a_year_earlier(self):
        # BLS published no October 2025 (federal shutdown), so October 2026 has nothing to compare with.
        prices = {"2025-08": 169.3, "2025-09": 168.6, "2025-11": 169.1, "2026-08": 193.3, "2026-09": 195.8, "2026-10": 198.9}
        change, month = build.twelve_month_change(prices)
        self.assertEqual(month, "2026-09")
        self.assertAlmostEqual(change, 195.8 / 168.6 - 1)

    def test_no_year_earlier_at_all_is_an_error(self):
        with self.assertRaises(RuntimeError):
            build.twelve_month_change({"2026-09": 1.0, "2026-10": 1.0})


if __name__ == "__main__":
    unittest.main()
