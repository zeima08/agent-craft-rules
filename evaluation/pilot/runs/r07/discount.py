"""Apply percentage discounts to prices in cents."""


def apply_discount(price_cents: int, percent: int) -> int:
    """Return the price after applying a percentage discount.

    The result is rounded to the nearest cent, with half cents rounded up.
    Raise ``ValueError`` when ``price_cents`` is negative or ``percent`` is
    outside the inclusive range 0..100.
    """
    if price_cents < 0 or not 0 <= percent <= 100:
        raise ValueError("price and percent must be valid")
    return (price_cents * (100 - percent) + 50) // 100
