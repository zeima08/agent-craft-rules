"""Tests for quote_shipping."""

import unittest

from shipping import quote_shipping


class QuoteShippingTests(unittest.TestCase):
    def test_base_case_costs_six_hundred_cents(self):
        self.assertEqual(quote_shipping(1000, 100), 600)

    def test_weight_rounds_up_to_next_started_kilogram(self):
        self.assertEqual(quote_shipping(1001, 100), 900)

    def test_distance_rounds_up_to_next_started_hundred_kilometers(self):
        self.assertEqual(quote_shipping(1000, 101), 700)

    def test_multiple_blocks_are_charged_per_block(self):
        # 3 kg blocks: 500 + 2 * 300; 5 distance blocks: 100 + 4 * 100.
        self.assertEqual(quote_shipping(3000, 500), 1600)

    def test_lightest_and_shortest_shipment_costs_first_blocks_only(self):
        self.assertEqual(quote_shipping(1, 1), 600)

    def test_express_doubles_the_total(self):
        self.assertEqual(quote_shipping(1000, 100, express=True), 1200)
        self.assertEqual(quote_shipping(3000, 500, express=True), 3200)

    def test_express_defaults_to_false(self):
        self.assertEqual(quote_shipping(1000, 100), quote_shipping(1000, 100, express=False))

    def test_invalid_inputs_raise_value_error(self):
        for weight_grams, distance_km in [
            (0, 100),
            (-1, 100),
            (1000, 0),
            (1000, -1),
            (0, 0),
        ]:
            with self.subTest(weight_grams=weight_grams, distance_km=distance_km):
                with self.assertRaises(ValueError):
                    quote_shipping(weight_grams, distance_km)

    def test_invalid_input_raises_value_error_even_when_express(self):
        with self.assertRaises(ValueError):
            quote_shipping(1000, 0, express=True)


if __name__ == "__main__":
    unittest.main()
