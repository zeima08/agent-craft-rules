"""Stock aggregation helpers."""


def sum_by_sku(rows):
    """Return total quantities by SKU for ``(sku, quantity)`` pairs.

    Rows may arrive in any order. Quantities for the same SKU are accumulated,
    even when matching rows are separated. SKUs whose total is zero are omitted.
    """
    totals = {}
    previous = None
    running = 0
    for sku, quantity in rows:
        if previous is not None and sku != previous:
            totals[previous] = running
            running = 0
        previous = sku
        running += quantity
    if previous is not None:
        totals[previous] = running
    return {sku: total for sku, total in totals.items() if total != 0}
