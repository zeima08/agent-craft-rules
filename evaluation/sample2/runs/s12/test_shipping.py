import unittest

from shipping import quote_shipping


class QuoteShippingTests(unittest.TestCase):
    def test_standard_shipping_charges_started_blocks(self):
        cases = [
            ((1, 1), 600),
            ((1000, 100), 600),
            ((1001, 100), 900),
            ((2000, 100), 900),
            ((2001, 201), 1400),
            ((500, 101), 700),
        ]
        for (weight_grams, distance_km), expected_cost in cases:
            with self.subTest(weight_grams=weight_grams, distance_km=distance_km):
                self.assertEqual(
                    quote_shipping(weight_grams, distance_km), expected_cost
                )

    def test_express_doubles_the_total(self):
        self.assertEqual(quote_shipping(1, 1, express=True), 1200)
        self.assertEqual(quote_shipping(1500, 101, express=True), 2000)

    def test_non_positive_weight_is_rejected(self):
        for weight_grams in (0, -1):
            with self.subTest(weight_grams=weight_grams):
                with self.assertRaises(ValueError):
                    quote_shipping(weight_grams, 100)

    def test_non_positive_distance_is_rejected(self):
        for distance_km in (0, -1):
            with self.subTest(distance_km=distance_km):
                with self.assertRaises(ValueError):
                    quote_shipping(1000, distance_km)


if __name__ == "__main__":
    unittest.main()
