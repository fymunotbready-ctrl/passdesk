import unittest
from passes import period_minutes_from_mean_motion, iss_period_min


class PassTests(unittest.TestCase):
    def test_iss_class_period(self):
        # 15.5 rev/day → 92.903 minutes
        self.assertAlmostEqual(period_minutes_from_mean_motion(15.5), 92.903, places=2)

    def test_sample_tle(self):
        p = iss_period_min()
        self.assertTrue(90 < p < 95)


if __name__ == "__main__":
    unittest.main()
