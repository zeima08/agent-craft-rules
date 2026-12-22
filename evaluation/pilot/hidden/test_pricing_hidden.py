import unittest

from pricing import order_total


class OrderTotalHiddenTests(unittest.TestCase):
    def test_empty_order(self):
        self.assertEqual(order_total([]), 0)

    def test_tax_rounds_half_up(self):
        self.assertEqual(order_total([(333, 1)]), 400)

    def test_just_below_bulk_threshold(self):
        self.assertEqual(order_total([(100, 9)]), 1080)

    def test_at_bulk_threshold(self):
        self.assertEqual(order_total([(100, 10)]), 1080)

    def test_above_bulk_threshold(self):
        self.assertEqual(order_total([(100, 11)]), 1188)

    def test_discount_rounds_half_up(self):
        self.assertEqual(order_total([(5, 11)]), 59)

    def test_bulk_threshold_across_items(self):
        self.assertEqual(order_total([(50, 4), (100, 6)]), 864)

    def test_mixed_items(self):
        self.assertEqual(order_total([(199, 4), (250, 7)]), 2749)
