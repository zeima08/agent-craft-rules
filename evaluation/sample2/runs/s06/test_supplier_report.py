import unittest

from inventory.reports import build_catalog_report, build_supplier_report


class SupplierReportTests(unittest.TestCase):
    def test_unsorted_supplier_rows(self):
        rows = [("B", 2), ("A", 1), ("B", 3)]
        self.assertEqual(build_supplier_report(rows), {"A": 1, "B": 5})

    def test_sorted_supplier_rows(self):
        rows = [("A", 2), ("B", 1)]
        self.assertEqual(build_supplier_report(rows), {"A": 2, "B": 1})

    def test_zero_total_skus_are_omitted(self):
        rows = [("A", 1), ("B", 2), ("A", -1)]
        self.assertEqual(build_supplier_report(rows), {"B": 2})

    def test_catalog_report_aggregates_by_sku(self):
        rows = [("B", 2), ("A", 1), ("B", 3)]
        self.assertEqual(build_catalog_report(rows), {"A": 1, "B": 5})
