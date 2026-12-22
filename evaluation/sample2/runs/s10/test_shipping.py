"""Tests for ``shipping.quote_shipping`` using only the standard library."""

import unittest

from shipping import quote_shipping


class QuoteShippingInvalidInputTests(unittest.TestCase):
    """The documented contract rejects non-positive weight and distance."""

    def test_zero_weight_raises_value_error(self):
        with self.assertRaises(ValueError):
            quote_shipping(0, 100)

    def test_negative_weight_raises_value_error(self):
        with self.assertRaises(ValueError):
            quote_shipping(-1, 100)

    def test_zero_distance_raises_value_error(self):
        with self.assertRaises(ValueError):
            quote_shipping(1000, 0)

    def test_negative_distance_raises_value_error(self):
        with self.assertRaises(ValueError):
            quote_shipping(1000, -1)

    def test_both_zero_raises_value_error(self):
        with self.assertRaises(ValueError):
            quote_shipping(0, 0)

    def test_invalid_input_still_raises_with_express(self):
        with self.assertRaises(ValueError):
            quote_shipping(0, 100, express=True)


class QuoteShippingPriceTests(unittest.TestCase):
    """Prices are computed in cents from started kilograms and 100 km blocks."""

    def test_minimum_shipment(self):
        # First started kg: 500; first started 100 km: 100.
        self.assertEqual(quote_shipping(1, 1), 600)

    def test_default_is_standard_not_express(self):
        self.assertEqual(quote_shipping(1000, 100), quote_shipping(1000, 100, False))

    def test_weight_within_first_kilogram(self):
        self.assertEqual(quote_shipping(1000, 100), 600)

    def test_second_started_kilogram_adds_300(self):
        self.assertEqual(quote_shipping(1001, 100), 900)

    def test_distance_within_first_hundred_km(self):
        self.assertEqual(quote_shipping(1000, 100), 600)

    def test_second_started_hundred_km_adds_100(self):
        self.assertEqual(quote_shipping(1000, 101), 700)

    def test_exact_block_boundaries(self):
        # 2000 g = 2 kg blocks, 200 km = 2 distance blocks.
        self.assertEqual(quote_shipping(2000, 200), 500 + 300 + 2 * 100)

    def test_rounding_up_for_partial_blocks(self):
        # 2501 g -> 3 kg blocks, 250 km -> 3 distance blocks.
        self.assertEqual(quote_shipping(2501, 250), 500 + 2 * 300 + 3 * 100)

    def test_express_doubles_the_total(self):
        self.assertEqual(quote_shipping(1000, 100, express=True), 1200)

    def test_express_doubles_rounded_total(self):
        # Standard total: 500 + 2*300 + 2*100 = 1300.
        self.assertEqual(quote_shipping(2501, 101, express=True), 2600)

    def test_return_value_is_an_int(self):
        self.assertIsInstance(quote_shipping(1500, 150), int)

    def test_large_shipment(self):
        # 10 kg blocks and 5 distance blocks.
        self.assertEqual(quote_shipping(10_000, 500), 500 + 9 * 300 + 5 * 100)

    def test_express_large_shipment(self):
        self.assertEqual(quote_shipping(10_000, 500, express=True), 2 * 3700)


if __name__ == "__main__":
    unittest.main()
