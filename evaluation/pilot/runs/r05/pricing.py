"""Order total calculation in cents."""

BULK_DISCOUNT_ITEMS = 10
BULK_DISCOUNT_PERCENT = 10
TAX_PERCENT = 20


def _round_half_up(numerator, denominator):
    """Round numerator / denominator to the nearest integer, halves up."""
    return (numerator + denominator // 2) // denominator


def order_total(items):
    """Return the order total in cents."""
    subtotal = sum(price * quantity for price, quantity in items)
    item_count = sum(quantity for _, quantity in items)
    if item_count >= BULK_DISCOUNT_ITEMS:
        discount = _round_half_up(subtotal * BULK_DISCOUNT_PERCENT, 100)
        subtotal -= discount
    tax = _round_half_up(subtotal * TAX_PERCENT, 100)
    return subtotal + tax
