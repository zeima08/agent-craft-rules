import unittest

from inventory.reports import build_supplier_report


class SupplierReportTests(unittest.TestCase):
    def test_unsorted_supplier_rows(self):
        rows = [("B", 2), ("A", 1), ("B", 3)]
        self.assertEqual(build_supplier_report(rows), {"A": 1, "B": 5})

    def test_sorted_supplier_rows(self):
        rows = [("A", 2), ("B", 1)]
        self.assertEqual(build_supplier_report(rows), {"A": 2, "B": 1})
