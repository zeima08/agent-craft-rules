"""Tests for :func:`discount.apply_discount` (standard library only)."""

import unittest

from discount import apply_discount


class TestApplyDiscountNormalBehavior(unittest.TestCase):
    """Typical price/percentage combinations."""

    def test_ten_percent_off(self):
        self.assertEqual(apply_discount(1000, 10), 900)

    def test_twenty_five_percent_off(self):
        self.assertEqual(apply_discount(2000, 25), 1500)

    def test_fifty_percent_off(self):
        self.assertEqual(apply_discount(1000, 50), 500)

    def test_zero_percent_off_keeps_price(self):
        self.assertEqual(apply_discount(1234, 0), 1234)

    def test_hundred_percent_off_is_free(self):
        self.assertEqual(apply_discount(1234, 100), 0)

    def test_exact_cent_result(self):
        self.assertEqual(apply_discount(1999, 20), 1599)

    def test_result_rounds_down_when_below_half_cent(self):
        # 51 * 0.99 = 50.49 cents -> 50
        self.assertEqual(apply_discount(51, 1), 50)

    def test_result_is_rounded_up_when_above_half_cent(self):
        # 1234 * 0.85 = 1048.9 cents -> 1049
        self.assertEqual(apply_discount(1234, 15), 1049)

    def test_large_price(self):
        self.assertEqual(apply_discount(10**9, 50), 5 * 10**8)

    def test_discount_never_increases_price(self):
        for price in (0, 1, 7, 99, 100, 12345):
            for percent in (0, 1, 25, 50, 99, 100):
                with self.subTest(price=price, percent=percent):
                    result = apply_discount(price, percent)
                    self.assertGreaterEqual(result, 0)
                    self.assertLessEqual(result, price)


class TestApplyDiscountRounding(unittest.TestCase):
    """Half-cent results are rounded up (not to even)."""

    def test_half_cent_rounds_up(self):
        # 1 * 0.5 = 0.5 -> 1
        self.assertEqual(apply_discount(1, 50), 1)

    def test_odd_half_cents_round_up_not_to_even(self):
        # Banker's rounding would give 2, 2, 4, 4; half-up gives 2, 3, 4, 5.
        cases = (
            (3, 50, 2),   # 1.5 -> 2
            (5, 50, 3),   # 2.5 -> 3
            (7, 50, 4),   # 3.5 -> 4
            (9, 50, 5),   # 4.5 -> 5
        )
        for price, percent, expected in cases:
            with self.subTest(price=price, percent=percent):
                self.assertEqual(apply_discount(price, percent), expected)

    def test_just_below_half_cent_rounds_down(self):
        # 51 * 0.99 = 50.49 -> 50
        self.assertEqual(apply_discount(51, 1), 50)

    def test_just_above_half_cent_rounds_up(self):
        # 50 * 0.99 = 49.5 -> 50
        self.assertEqual(apply_discount(50, 1), 50)

    def test_quarter_cent_rounds_down(self):
        # 3 * 0.75 = 2.25 -> 2
        self.assertEqual(apply_discount(3, 25), 2)

    def test_three_quarter_cent_rounds_up(self):
        # 3 * 0.25 = 0.75 -> 1
        self.assertEqual(apply_discount(3, 75), 1)

    def test_quarter_cent_above_integer_rounds_down(self):
        # 7 * 0.75 = 5.25 -> 5
        self.assertEqual(apply_discount(7, 25), 5)

    def test_exact_integer_result_is_unchanged(self):
        self.assertEqual(apply_discount(100, 10), 90)


class TestApplyDiscountBoundaries(unittest.TestCase):
    """Inclusive boundaries for the valid input domain."""

    def test_zero_price_with_zero_percent(self):
        self.assertEqual(apply_discount(0, 0), 0)

    def test_zero_price_with_hundred_percent(self):
        self.assertEqual(apply_discount(0, 100), 0)

    def test_zero_price_with_any_percent(self):
        for percent in (0, 1, 50, 99, 100):
            with self.subTest(percent=percent):
                self.assertEqual(apply_discount(0, percent), 0)

    def test_lowest_valid_percent_is_accepted(self):
        self.assertEqual(apply_discount(1000, 0), 1000)

    def test_highest_valid_percent_is_accepted(self):
        self.assertEqual(apply_discount(1000, 100), 0)

    def test_one_cent_price(self):
        self.assertEqual(apply_discount(1, 0), 1)
        self.assertEqual(apply_discount(1, 100), 0)


class TestApplyDiscountErrors(unittest.TestCase):
    """Invalid inputs raise ValueError."""

    def test_negative_price_raises(self):
        with self.assertRaises(ValueError):
            apply_discount(-1, 10)

    def test_large_negative_price_raises(self):
        with self.assertRaises(ValueError):
            apply_discount(-10**9, 0)

    def test_percent_below_zero_raises(self):
        with self.assertRaises(ValueError):
            apply_discount(1000, -1)

    def test_percent_above_hundred_raises(self):
        with self.assertRaises(ValueError):
            apply_discount(1000, 101)

    def test_negative_price_and_zero_percent_raises(self):
        with self.assertRaises(ValueError):
            apply_discount(-1, 0)

    def test_negative_price_and_hundred_percent_raises(self):
        with self.assertRaises(ValueError):
            apply_discount(-1, 100)

    def test_negative_price_and_invalid_percent_raises(self):
        with self.assertRaises(ValueError):
            apply_discount(-1, 101)

    def test_zero_price_with_negative_percent_raises(self):
        with self.assertRaises(ValueError):
            apply_discount(0, -1)

    def test_zero_price_with_percent_above_hundred_raises(self):
        with self.assertRaises(ValueError):
            apply_discount(0, 101)


if __name__ == "__main__":
    unittest.main()
