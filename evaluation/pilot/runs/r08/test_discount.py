"""Tests for discount.apply_discount."""

import unittest

from discount import apply_discount


class ApplyDiscountTests(unittest.TestCase):
    def assert_cases(self, cases):
        for price_cents, percent, expected in cases:
            with self.subTest(price_cents=price_cents, percent=percent):
                self.assertEqual(apply_discount(price_cents, percent), expected)

    def test_normal_discount(self):
        self.assert_cases(
            [
                (1000, 10, 900),
                (2000, 25, 1500),
                (500, 20, 400),
                (100, 1, 99),
                (12345, 15, 10493),
                (2500, 15, 2125),
                (12345, 0, 12345),
                (12345, 100, 0),
            ]
        )

    def test_rounds_half_cent_up(self):
        self.assert_cases(
            [
                (1, 50, 1),
                (3, 50, 2),
                (5, 10, 5),
                (15, 10, 14),
                (25, 10, 23),
                (199, 50, 100),
                (9999, 50, 5000),
                (50, 99, 1),
                (50, 1, 50),
                (150, 1, 149),
                (2501, 15, 2126),
            ]
        )

    def test_rounds_down_below_half_cent(self):
        self.assert_cases(
            [
                (1, 51, 0),
                (1, 99, 0),
                (199, 1, 197),
                (333, 33, 223),
            ]
        )

    def test_percent_bounds_are_inclusive(self):
        for price_cents in (0, 1, 999, 12345):
            with self.subTest(percent=0, price_cents=price_cents):
                self.assertEqual(apply_discount(price_cents, 0), price_cents)
            with self.subTest(percent=100, price_cents=price_cents):
                self.assertEqual(apply_discount(price_cents, 100), 0)

    def test_zero_price(self):
        for percent in (0, 1, 50, 99, 100):
            with self.subTest(percent=percent):
                self.assertEqual(apply_discount(0, percent), 0)

    def test_large_price(self):
        self.assertEqual(apply_discount(1_000_000_000, 50), 500_000_000)

    def test_result_is_int(self):
        self.assertIsInstance(apply_discount(12345, 15), int)

    def test_negative_price_raises(self):
        for price_cents, percent in (
            (-1, 0),
            (-1, 50),
            (-1, 100),
            (-100, 50),
        ):
            with self.subTest(price_cents=price_cents, percent=percent):
                with self.assertRaises(ValueError):
                    apply_discount(price_cents, percent)

    def test_percent_out_of_range_raises(self):
        for percent in (-100, -1, 101, 1000):
            for price_cents in (0, 100):
                with self.subTest(price_cents=price_cents, percent=percent):
                    with self.assertRaises(ValueError):
                        apply_discount(price_cents, percent)

    def test_both_invalid_raises(self):
        for price_cents, percent in ((-1, -1), (-1, 101), (-100, 1000)):
            with self.subTest(price_cents=price_cents, percent=percent):
                with self.assertRaises(ValueError):
                    apply_discount(price_cents, percent)


if __name__ == "__main__":
    unittest.main()
