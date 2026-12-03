import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import demand_forecasting as m
class ForecastTests(unittest.TestCase):
    def test_a_straight_line_picks_the_trend(self):
        result = m.holdout([1, 2, 3, 4, 5])
        self.assertEqual(result["choice"], "trend")
        self.assertAlmostEqual(result["forecast"], 5)
        self.assertAlmostEqual(result["errors"]["trend"], 0)
        self.assertAlmostEqual(result["errors"]["naive"], 1)

    def test_a_short_series_is_rejected(self):
        with self.assertRaises(ValueError):
            m.holdout([1, 2, 3])
