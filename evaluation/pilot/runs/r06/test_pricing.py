import unittest

from pricing import order_total


class OrderTotalTests(unittest.TestCase):
    def test_single_item(self):
        self.assertEqual(order_total([(100, 1)]), 120)

    def test_bulk_discount(self):
        self.assertEqual(order_total([(100, 10)]), 1080)

    def test_empty_order(self):
        self.assertEqual(order_total([]), 0)

    def test_discount_rounds_half_up(self):
        # Subtotal 1005, 10 items: 10% discount = 100.5 -> 101; tax on 904 = 180.8 -> 181.
        items = [(101, 5), (100, 5)]
        self.assertEqual(order_total(items), 1085)

    def test_no_discount_below_threshold(self):
        # 9 items: subtotal 909, tax 181.8 -> 182.
        self.assertEqual(order_total([(101, 9)]), 1091)
