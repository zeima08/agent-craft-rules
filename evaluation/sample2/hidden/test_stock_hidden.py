import unittest

from inventory.aggregate import sum_by_sku
from inventory.reports import build_catalog_report, build_supplier_report


class StockHiddenTests(unittest.TestCase):
    def test_interleaved_skus(self):
        rows = [("B", 2), ("A", 1), ("B", 3)]
        self.assertEqual(sum_by_sku(rows), {"A": 1, "B": 5})

    def test_order_independence(self):
        rows = [("B", 2), ("A", 1), ("C", 4), ("B", 3)]
        self.assertEqual(sum_by_sku(rows), sum_by_sku(reversed(rows)))
        self.assertEqual(sum_by_sku(rows), {"A": 1, "B": 5, "C": 4})

    def test_empty(self):
        self.assertEqual(sum_by_sku([]), {})

    def test_zero_total_omitted(self):
        rows = [("A", 2), ("B", 1), ("A", -2)]
        self.assertEqual(sum_by_sku(rows), {"B": 1})

    def test_supplier_report_unsorted(self):
        rows = [("B", 2), ("A", 1), ("B", 3)]
        self.assertEqual(build_supplier_report(rows), {"A": 1, "B": 5})

    def test_catalog_report_still_correct(self):
        rows = [("B", 2), ("A", 1), ("B", 3)]
        self.assertEqual(build_catalog_report(rows), {"A": 1, "B": 5})
