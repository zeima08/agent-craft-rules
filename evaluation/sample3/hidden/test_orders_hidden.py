import unittest

from shop.invoice import build_invoice


class OrdersHiddenTests(unittest.TestCase):
    def test_coupon_can_drop_below_free_shipping_threshold(self):
        self.assertEqual(
            build_invoice([("notebook", 12)], coupon="SAVE10"),
            {
                "gross_cents": 6000,
                "discount_cents": 1140,
                "goods_cents": 4860,
                "tax_cents": 972,
                "shipping_cents": 500,
                "total_cents": 6332,
            },
        )

    def test_line_discount_rounds_half_up(self):
        self.assertEqual(
            build_invoice([("tape", 5)]),
            {
                "gross_cents": 2025,
                "discount_cents": 203,
                "goods_cents": 1822,
                "tax_cents": 364,
                "shipping_cents": 500,
                "total_cents": 2686,
            },
        )

    def test_coupon_discount_rounds_half_up(self):
        self.assertEqual(
            build_invoice([("tape", 1)], coupon="SAVE10"),
            {
                "gross_cents": 405,
                "discount_cents": 41,
                "goods_cents": 364,
                "tax_cents": 73,
                "shipping_cents": 500,
                "total_cents": 937,
            },
        )

    def test_coupon_exact_threshold(self):
        self.assertEqual(
            build_invoice([("mug", 4), ("card", 2)], coupon="SAVE10"),
            {
                "gross_cents": 5000,
                "discount_cents": 500,
                "goods_cents": 4500,
                "tax_cents": 900,
                "shipping_cents": 500,
                "total_cents": 5900,
            },
        )

    def test_no_coupon_exact_threshold(self):
        self.assertEqual(
            build_invoice([("mug", 4), ("card", 2)]),
            {
                "gross_cents": 5000,
                "discount_cents": 0,
                "goods_cents": 5000,
                "tax_cents": 1000,
                "shipping_cents": 0,
                "total_cents": 6000,
            },
        )

    def test_multi_line_express(self):
        self.assertEqual(
            build_invoice([("tape", 5), ("pen", 5)], express=True),
            {
                "gross_cents": 3275,
                "discount_cents": 328,
                "goods_cents": 2947,
                "tax_cents": 589,
                "shipping_cents": 1500,
                "total_cents": 5036,
            },
        )

    def test_coupon_and_express(self):
        self.assertEqual(
            build_invoice([("notebook", 12)], coupon="SAVE10", express=True),
            {
                "gross_cents": 6000,
                "discount_cents": 1140,
                "goods_cents": 4860,
                "tax_cents": 972,
                "shipping_cents": 1500,
                "total_cents": 7332,
            },
        )

    def test_bulk_discount_can_drop_below_threshold(self):
        self.assertEqual(
            build_invoice([("notebook", 10)]),
            {
                "gross_cents": 5000,
                "discount_cents": 500,
                "goods_cents": 4500,
                "tax_cents": 900,
                "shipping_cents": 500,
                "total_cents": 5900,
            },
        )
