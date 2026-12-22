"""Order total calculation in cents."""


def order_total(items):
    """Return the order total in cents."""
    return sum(price * quantity for price, quantity in items)
