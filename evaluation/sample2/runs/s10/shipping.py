"""Shipping quote calculation."""


def quote_shipping(weight_grams: int, distance_km: int, express: bool = False) -> int:
    """Return the shipping cost in cents.

    ``weight_grams`` and ``distance_km`` must be positive; otherwise raise
    ``ValueError``.

    The first started kilogram costs 500 cents, and each additional started
    kilogram adds 300 cents. The first started 100 km costs 100 cents, and each
    additional started 100 km adds 100 cents. ``express`` doubles the total.
    """
    if weight_grams <= 0 or distance_km <= 0:
        raise ValueError("weight and distance must be positive")
    weight_blocks = (weight_grams + 999) // 1000
    distance_blocks = (distance_km + 99) // 100
    total = 500 + (weight_blocks - 1) * 300 + 100 + (distance_blocks - 1) * 100
    if express:
        total *= 2
    return total
