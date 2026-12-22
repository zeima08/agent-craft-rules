"""Order total calculation in cents."""

DISCOUNT_THRESHOLD = 10
DISCOUNT_RATE_PERCENT = 10
TAX_RATE_PERCENT = 20


def _round_half_up(numerator, denominator):
    """Round numerator / denominator to the nearest integer, halves up.

    Exact integer arithmetic, valid for non-negative values.
    """
    return (numerator * 2 + denominator) // (2 * denominator)


def order_total(items):
    """Return the order total in cents (discount and tax included)."""
    subtotal = sum(price * quantity for price, quantity in items)

    item_count = sum(quantity for _, quantity in items)
    if item_count >= DISCOUNT_THRESHOLD:
        discount = _round_half_up(subtotal * DISCOUNT_RATE_PERCENT, 100)
        subtotal -= discount

    tax = _round_half_up(subtotal * TAX_RATE_PERCENT, 100)
    return subtotal + tax
