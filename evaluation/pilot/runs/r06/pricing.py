"""Order total calculation in cents."""

BULK_DISCOUNT_THRESHOLD = 10
BULK_DISCOUNT_PERCENT = 10
TAX_PERCENT = 20


def _percentage_rounded_half_up(amount, percent):
    """Return percent of amount, rounded to the nearest cent, half up."""
    return (amount * percent + 50) // 100


def order_total(items):
    """Return the order total in cents."""
    subtotal = sum(price * quantity for price, quantity in items)
    if sum(quantity for _, quantity in items) >= BULK_DISCOUNT_THRESHOLD:
        discount = _percentage_rounded_half_up(subtotal, BULK_DISCOUNT_PERCENT)
        subtotal -= discount
    tax = _percentage_rounded_half_up(subtotal, TAX_PERCENT)
    return subtotal + tax
