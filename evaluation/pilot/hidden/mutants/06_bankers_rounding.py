def apply_discount(price_cents: int, percent: int) -> int:
    if price_cents < 0 or not 0 <= percent <= 100:
        raise ValueError("price and percent must be valid")
    return round(price_cents * (100 - percent) / 100)
