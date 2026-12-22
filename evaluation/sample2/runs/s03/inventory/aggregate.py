"""Stock aggregation helpers."""


def sum_by_sku(rows):
    """Return total quantities by SKU for ``(sku, quantity)`` pairs.

    Rows may arrive in any order. Quantities for the same SKU are accumulated,
    even when matching rows are separated. SKUs whose total is zero are omitted.
    """
    totals = {}
    for sku, quantity in rows:
        totals[sku] = totals.get(sku, 0) + quantity
    return {sku: total for sku, total in totals.items() if total != 0}
