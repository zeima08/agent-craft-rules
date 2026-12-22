def apply_discount(price_cents: int, percent: int) -> int:
    return (price_cents * (100 - percent) + 50) // 100
