"""Unit tests for engagement_rate_calculator."""

import subprocess
import sys
import unittest
from pathlib import Path

from engagement_rate_calculator import (
    engagement_rate,
    rating_for_rate,
    total_engagements,
)


class TestTotalEngagements(unittest.TestCase):
    def test_sums_all_counts(self):
        self.assertEqual(
            total_engagements(likes=350, comments=42, shares=18, saves=65), 475
        )

    def test_defaults_are_zero(self):
        self.assertEqual(total_engagements(), 0)

    def test_negative_count_rejected(self):
        with self.assertRaises(ValueError):
            total_engagements(likes=-1)


class TestEngagementRate(unittest.TestCase):
    def test_rate_by_followers(self):
        self.assertAlmostEqual(engagement_rate(475, 10000), 4.75)

    def test_rate_by_reach(self):
        self.assertAlmostEqual(engagement_rate(475, 8200), 5.792682926829268)

    def test_zero_engagements_is_zero_percent(self):
        self.assertEqual(engagement_rate(0, 10000), 0.0)

    def test_non_positive_base_rejected(self):
        with self.assertRaises(ValueError):
            engagement_rate(10, 0)
        with self.assertRaises(ValueError):
            engagement_rate(10, -100)

    def test_negative_engagements_rejected(self):
        with self.assertRaises(ValueError):
            engagement_rate(-1, 10000)


class TestRatingForRate(unittest.TestCase):
    def test_low_band(self):
        self.assertEqual(rating_for_rate(0.5), "low")

    def test_average_band_boundaries(self):
        self.assertEqual(rating_for_rate(1), "average")
        self.assertEqual(rating_for_rate(2.99), "average")

    def test_good_band_boundaries(self):
        self.assertEqual(rating_for_rate(3), "good")
        self.assertEqual(rating_for_rate(6), "good")

    def test_excellent_band(self):
        self.assertEqual(rating_for_rate(6.01), "excellent")

    def test_negative_rate_rejected(self):
        with self.assertRaises(ValueError):
            rating_for_rate(-0.1)


class TestCli(unittest.TestCase):
    def run_cli(self, *args):
        script = Path(__file__).with_name("engagement_rate_calculator.py")
        return subprocess.run(
            [sys.executable, str(script), *args],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_cli_example_output(self):
        result = self.run_cli(
            "--followers", "10000",
            "--likes", "350",
            "--comments", "42",
            "--shares", "18",
            "--saves", "65",
            "--reach", "8200",
            "--platform", "Instagram",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Total engagements: 475", result.stdout)
        self.assertIn("Engagement rate by followers: 4.75%", result.stdout)
        self.assertIn("Engagement rate by reach: 5.79%", result.stdout)
        self.assertIn("Rating (by followers): good", result.stdout)

    def test_cli_rejects_zero_followers(self):
        result = self.run_cli("--followers", "0", "--likes", "10")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--followers must be a positive integer", result.stderr)


if __name__ == "__main__":
    unittest.main()
