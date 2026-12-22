import unittest

from shipping import quote_shipping


class QuoteShippingTest(unittest.TestCase):
    def test_smallest_parcel_costs_base_price(self):
        self.assertEqual(quote_shipping(1, 1), 600)

    def test_weight_is_charged_by_started_kilogram(self):
        self.assertEqual(quote_shipping(1000, 1), 600)
        self.assertEqual(quote_shipping(1001, 1), 900)
        self.assertEqual(quote_shipping(2000, 1), 900)

    def test_distance_is_charged_by_started_hundred_kilometres(self):
        self.assertEqual(quote_shipping(1, 100), 600)
        self.assertEqual(quote_shipping(1, 101), 700)
        self.assertEqual(quote_shipping(1, 200), 700)

    def test_weight_and_distance_blocks_combine(self):
        self.assertEqual(quote_shipping(1500, 250), 1100)

    def test_express_doubles_the_total(self):
        self.assertEqual(quote_shipping(1500, 250, express=True), 2200)

    def test_non_positive_weight_is_rejected(self):
        for weight_grams in (0, -1):
            with self.subTest(weight_grams=weight_grams):
                with self.assertRaises(ValueError):
                    quote_shipping(weight_grams, 1)

    def test_non_positive_distance_is_rejected(self):
        for distance_km in (0, -1):
            with self.subTest(distance_km=distance_km):
                with self.assertRaises(ValueError):
                    quote_shipping(1, distance_km)


if __name__ == "__main__":
    unittest.main()
