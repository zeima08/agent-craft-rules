import unittest

from pricing import order_total


class OrderTotalTests(unittest.TestCase):
    def test_single_item(self):
        self.assertEqual(order_total([(100, 1)]), 120)

    def test_bulk_discount(self):
        self.assertEqual(order_total([(100, 10)]), 1080)
