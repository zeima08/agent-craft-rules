"""Tests for the percentage discount calculation."""

import unittest

from discount import apply_discount


class ApplyDiscountTests(unittest.TestCase):
    def test_returns_price_unchanged_without_discount(self):
        self.assertEqual(apply_discount(1234, 0), 1234)

    def test_returns_zero_when_discount_is_total(self):
        self.assertEqual(apply_discount(1234, 100), 0)

    def test_zero_price_stays_zero_for_any_percentage(self):
        for percent in (0, 25, 50, 100):
            with self.subTest(percent=percent):
                self.assertEqual(apply_discount(0, percent), 0)

    def test_applies_common_percentages(self):
        cases = [
            (1000, 10, 900),
            (1000, 25, 750),
            (2000, 50, 1000),
            (999, 10, 899),
        ]
        for price_cents, percent, expected in cases:
            with self.subTest(price_cents=price_cents, percent=percent):
                self.assertEqual(apply_discount(price_cents, percent), expected)

    def test_rounds_fractions_below_half_cent_down(self):
        self.assertEqual(apply_discount(1, 75), 0)

    def test_rounds_exact_half_cent_up(self):
        cases = [
            (1, 50, 1),
            (3, 50, 2),
            (99, 50, 50),
            (101, 50, 51),
        ]
        for price_cents, percent, expected in cases:
            with self.subTest(price_cents=price_cents, percent=percent):
                self.assertEqual(apply_discount(price_cents, percent), expected)

    def test_rounds_fractions_above_half_cent_up(self):
        cases = [
            (3, 75, 1),
            (999, 15, 849),
            (101, 49, 52),
        ]
        for price_cents, percent, expected in cases:
            with self.subTest(price_cents=price_cents, percent=percent):
                self.assertEqual(apply_discount(price_cents, percent), expected)

    def test_rejects_negative_price(self):
        for price_cents in (-1, -100):
            with self.subTest(price_cents=price_cents):
                with self.assertRaises(ValueError):
                    apply_discount(price_cents, 50)

    def test_rejects_percentage_outside_valid_range(self):
        for percent in (-1, -100, 101, 200):
            with self.subTest(percent=percent):
                with self.assertRaises(ValueError):
                    apply_discount(1000, percent)

    def test_accepts_boundary_percentages(self):
        self.assertEqual(apply_discount(1, 0), 1)
        self.assertEqual(apply_discount(1, 100), 0)


if __name__ == "__main__":
    unittest.main()
