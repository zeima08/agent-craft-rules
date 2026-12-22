import unittest

from shop.invoice import build_invoice


class InvoiceTests(unittest.TestCase):
    def test_simple_order(self):
        self.assertEqual(
            build_invoice([("notebook", 1)]),
            {
                "gross_cents": 500,
                "discount_cents": 0,
                "goods_cents": 500,
                "tax_cents": 100,
                "shipping_cents": 500,
                "total_cents": 1100,
            },
        )

    def test_bulk_discount_without_half_cent(self):
        self.assertEqual(
            build_invoice([("pen", 5)]),
            {
                "gross_cents": 1250,
                "discount_cents": 125,
                "goods_cents": 1125,
                "tax_cents": 225,
                "shipping_cents": 500,
                "total_cents": 1850,
            },
        )

    def test_free_shipping_without_coupon(self):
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

    def test_express_adds_fixed_fee(self):
        self.assertEqual(
            build_invoice([("notebook", 1)], express=True),
            {
                "gross_cents": 500,
                "discount_cents": 0,
                "goods_cents": 500,
                "tax_cents": 100,
                "shipping_cents": 1500,
                "total_cents": 2100,
            },
        )

    def test_line_discount_rounds_half_up(self):
        # tape: 2025 gross, 10% bulk discount is exactly 202.5 -> 203.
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

    def test_coupon_rounds_half_up(self):
        # pen x5: pre-coupon goods 1125, 10% coupon is exactly 112.5 -> 113.
        self.assertEqual(
            build_invoice([("pen", 5)], coupon="SAVE10"),
            {
                "gross_cents": 1250,
                "discount_cents": 238,
                "goods_cents": 1012,
                "tax_cents": 202,
                "shipping_cents": 500,
                "total_cents": 1714,
            },
        )

    def test_free_shipping_threshold_uses_goods_after_coupon(self):
        # mug x4 + card x2 = 5000; SAVE10 drops goods to 4500, below the 5000 threshold.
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
