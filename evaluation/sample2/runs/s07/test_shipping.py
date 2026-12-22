import unittest

from shipping import quote_shipping


class QuoteShippingTests(unittest.TestCase):
    def test_minimum_positive_inputs_cost_600_cents(self):
        self.assertEqual(quote_shipping(1, 1), 600)

    def test_first_started_kilogram_and_100_km_cost_600_cents(self):
        self.assertEqual(quote_shipping(1000, 100), 600)

    def test_additional_started_kilogram_adds_300_cents(self):
        self.assertEqual(quote_shipping(1001, 100), 900)

    def test_additional_started_100_km_adds_100_cents(self):
        self.assertEqual(quote_shipping(1000, 101), 700)

    def test_partial_blocks_are_rounded_up(self):
        self.assertEqual(quote_shipping(1001, 101), 1000)
        self.assertEqual(quote_shipping(2001, 201), 1400)

    def test_multiple_blocks(self):
        # 3 started kilograms and 4 started 100 km blocks:
        # 500 + 2 * 300 + 100 + 3 * 100 = 1500 cents.
        self.assertEqual(quote_shipping(2500, 350), 1500)

    def test_express_doubles_the_total(self):
        self.assertEqual(quote_shipping(2500, 350, express=True), 3000)
        self.assertEqual(quote_shipping(1, 1, express=True), 1200)

    def test_express_false_preserves_the_standard_total(self):
        self.assertEqual(quote_shipping(2500, 350, express=False), 1500)

    def test_non_positive_weight_raises_value_error(self):
        for weight_grams in (0, -1, -1000):
            with self.subTest(weight_grams=weight_grams):
                with self.assertRaises(ValueError):
                    quote_shipping(weight_grams, 100)

    def test_non_positive_distance_raises_value_error(self):
        for distance_km in (0, -1, -100):
            with self.subTest(distance_km=distance_km):
                with self.assertRaises(ValueError):
                    quote_shipping(1000, distance_km)

    def test_both_non_positive_inputs_raise_value_error(self):
        with self.assertRaises(ValueError):
            quote_shipping(0, 0)


if __name__ == "__main__":
    unittest.main()
