"""Tests for the shipping quote calculation."""

import unittest

from shipping import quote_shipping


class QuoteShippingTests(unittest.TestCase):
    def test_first_started_kilogram_and_hundred_kilometres(self):
        self.assertEqual(quote_shipping(1, 1), 600)
        self.assertEqual(quote_shipping(1000, 100), 600)

    def test_each_additional_started_weight_block_adds_300_cents(self):
        self.assertEqual(quote_shipping(1001, 100), 900)
        self.assertEqual(quote_shipping(2000, 100), 900)
        self.assertEqual(quote_shipping(2500, 100), 1200)

    def test_each_additional_started_distance_block_adds_100_cents(self):
        self.assertEqual(quote_shipping(1000, 101), 700)
        self.assertEqual(quote_shipping(1000, 200), 700)
        self.assertEqual(quote_shipping(1000, 250), 800)

    def test_weight_and_distance_blocks_are_combined(self):
        self.assertEqual(quote_shipping(2500, 250), 1400)

    def test_express_doubles_the_total(self):
        self.assertEqual(quote_shipping(1, 1, express=True), 1200)
        self.assertEqual(quote_shipping(2500, 250, express=True), 2800)

    def test_non_positive_weight_raises_value_error(self):
        with self.assertRaises(ValueError):
            quote_shipping(0, 1)
        with self.assertRaises(ValueError):
            quote_shipping(-1, 1)

    def test_non_positive_distance_raises_value_error(self):
        with self.assertRaises(ValueError):
            quote_shipping(1, 0)
        with self.assertRaises(ValueError):
            quote_shipping(1, -1)


if __name__ == "__main__":
    unittest.main()
