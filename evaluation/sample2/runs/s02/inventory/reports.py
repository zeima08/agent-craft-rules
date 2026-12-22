"""Stock report builders."""

from .aggregate import sum_by_sku


def build_catalog_report(rows):
    """Build the catalog report from rows in catalog order."""
    ordered = sorted(rows, key=lambda row: row[0])
    return sum_by_sku(ordered)


def build_supplier_report(rows):
    """Build the supplier report from rows in any order."""
    return sum_by_sku(rows)
