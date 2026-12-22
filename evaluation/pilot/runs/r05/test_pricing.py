import unittest

from pricing import order_total


class OrderTotalTests(unittest.TestCase):
    def test_single_item(self):
        self.assertEqual(order_total([(100, 1)]), 120)

    def test_bulk_discount(self):
        self.assertEqual(order_total([(100, 10)]), 1080)

    def test_empty_order(self):
        self.assertEqual(order_total([]), 0)

    def test_no_discount_below_threshold(self):
        self.assertEqual(order_total([(100, 9)]), 1080)

    def test_discount_rounds_half_up(self):
        # 5 * 21 = 105; discount 10.5 rounds up to 11; net 94; tax 18.8 -> 19.
        self.assertEqual(order_total([(5, 21)]), 113)

    def test_tax_rounds_to_nearest_cent(self):
        # Tax on 103 cents is 20.6 -> 21.
        self.assertEqual(order_total([(103, 1)]), 124)

    def test_total_item_count_spans_lines(self):
        self.assertEqual(order_total([(100, 5), (100, 5)]), 1080)


if __name__ == "__main__":
    unittest.main()
